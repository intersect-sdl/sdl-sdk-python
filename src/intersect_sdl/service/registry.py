from email.policy import default
from re import S
import requests
from rdflib import Graph, URIRef, Literal
from rdflib.namespace import RDF, RDFS, DCTERMS, DCAT, SOSA, PROV
import uuid
from pathlib import Path
from typing import Optional, Dict, Union


class TransportLayer:
    """
    Abstracts HTTP-based communication with the SDL registry service.

    This base implementation uses the `requests` library to perform POST operations.
    It can be subclassed to support alternative transports (e.g., SPARQL endpoints, MQTT brokers).
    """

    def post_json(
        self, url: str, payload: Dict[str, Union[str, None]]
    ) -> requests.Response:
        """
        Sends a JSON payload to the given URL.

        Args:
            url (str): The endpoint to send the request to.
            payload (dict): The JSON-compatible dictionary to send.

        Returns:
            requests.Response: The response object.
        """
        return requests.post(url, json=payload)

    def post_rdf(
        self, url: str, data: str, content_type: str = "text/turtle"
    ) -> requests.Response:
        """
        Sends RDF data (Turtle by default) to the given URL.

        Args:
            url (str): The endpoint to send the request to.
            data (str): The serialized RDF content.
            content_type (str): The MIME type of the RDF content (default is "text/turtle").

        Returns:
            requests.Response: The response object.
        """
        headers = {"content-type": content_type}
        return requests.post(url, data=data, headers=headers)


class SDLRegistryClient:

    def __init__(
        self,
        base_url: str,
        namespace_base: str = "https://acl-sdl.ornl.gov",
        data_base: str = "https://acl-sdl.ornl.gov/minio",
        transport: Optional[TransportLayer] = None,
    ) -> None:
        """
        Initialize the SDL registry client.

        Args:
            base_url (str): Base URL of the SDL registration service.
            namespace_base (str): Base URI for generating entity URIs.
            data_base (str): Base URI for referencing data download URLs.
            transport (TransportLayer, optional): Custom transport handler.
        """
        self.base_url: str = base_url.rstrip("/")
        self.entity_endpoint: str = f"{self.base_url}/entity"
        self.namespace_base: str = namespace_base.rstrip("/")
        self.data_base: str = data_base.rstrip("/")
        self.transport: TransportLayer = transport or TransportLayer()

    def _generate_uri(self, store: str, category: str) -> str:
        """
        Generate a URI for an entity based on store and category.

        Args:
            store (str): Logical store/container name.
            category (str): Category of the resource (e.g., "distributions", "observations").

        Returns:
            str: A fully qualified URI.
        """
        return f"{self.namespace_base}/{store}/{category}/{uuid.uuid4()}"

    def register_entity(
        self,
        type: str,
        label: str,
        description: Optional[str] = None,
        store: str = "default",
    ) -> str:
        """
        Register a generic RDF entity.

        Args:
            type (str): URI of the rdf:type (e.g., "sosa:Sensor")
            label (str): Human-readable label for the entity.
            description (str, optional): Description of the entity.
            store (str): Logical store or named graph identifier.

        Returns:
            str: The URI of the registered entity.
        """
        payload: Dict[str, Optional[str]] = {
            "type": type,
            "label": label,
            "description": description,
            "store": store,
        }
        res = self.transport.post_json(self.entity_endpoint, payload)
        res.raise_for_status()
        return res.headers.get("Location", "")

    def register_distribution(
        self,
        file_path: str,
        label: str,
        media_type: str,
        store: str = "default",
        was_generated_by: Optional[str] = None,
    ) -> str:
        """
        Register a dcat:Distribution for a local file and return its URI.

        Args:
            file_path (str): Path to the local file.
            label (str): Label to describe the distribution.
            media_type (str): IANA media type (e.g., "application/json").
            store (str): Logical store/container.
            was_generated_by (str, optional): URI of the prov:Activity that generated this distribution.

        Returns:
            str: The URI of the registered distribution.
        """
        file_name: str = Path(file_path).name
        if store == "default":
            dist_uri: str = self._generate_uri(store, "distributions")
        else:
            # @todo need to check the store
            obs_id: str = str(uuid.uuid4())
            dist_uri = f"{store}/{obs_id}"

        g: Graph = Graph()
        dist_ref: URIRef = URIRef(dist_uri)
        g.add((dist_ref, RDF.type, DCAT.Distribution))
        g.add((dist_ref, DCTERMS.title, Literal(label)))
        g.add((dist_ref, DCAT.mediaType, Literal(media_type)))
        g.add((dist_ref, DCAT.downloadURL, URIRef(f"{self.data_base}/{file_name}")))
        # @todo, this needs some more thought
        # g.add(
        #     (dist_ref, DCTERMS.isPartOf, URIRef(f"{self.namespace_base}/store/{store}"))
        # )

        if was_generated_by:
            g.add((dist_ref, PROV.wasGeneratedBy, URIRef(was_generated_by)))

        turtle: str = g.serialize(format="turtle")
        res = self.transport.post_rdf(self.entity_endpoint, data=turtle)
        res.raise_for_status()
        return res.headers.get("Location", "")

    def register_observation(
        self,
        feature_of_interest_uri: str,
        observed_property: str,
        distribution_uri: str,
        store: str = "default",
        was_generated_by: Optional[str] = None,
    ) -> str:
        """
        Register a sosa:Observation linked to a feature of interest and a data distribution.

        Args:
            feature_of_interest_uri (str): URI of the observed system, platform, or sample.
            observed_property (str): URI of the observable property (e.g., QUDT quantity kind).
            distribution_uri (str): URI of the related dcat:Distribution.
            store (str): Logical store or named graph.
            was_generated_by (str, optional): URI of the prov:Activity associated with the observation.

        Returns:
            str: The URI of the registered observation.
        """
        if store == "default":
            obs_uri: str = self._generate_uri(store, "observations")
        else:
            # @todo need to check the store
            obs_id: str = str(uuid.uuid4())
            obs_uri = f"{store}/{obs_id}"

        g: Graph = Graph()
        obs_ref: URIRef = URIRef(obs_uri)
        g.add((obs_ref, RDF.type, SOSA.Observation))
        g.add((obs_ref, SOSA.hasFeatureOfInterest, URIRef(feature_of_interest_uri)))
        g.add((obs_ref, SOSA.observedProperty, URIRef(observed_property)))
        g.add((obs_ref, DCAT.distribution, URIRef(distribution_uri)))
        # @todo, this needs some more thought
        # g.add(
        #     (obs_ref, DCTERMS.isPartOf, URIRef(f"{self.namespace_base}/store/{store}"))
        # )

        if was_generated_by:
            g.add((obs_ref, PROV.wasGeneratedBy, URIRef(was_generated_by)))

        turtle: str = g.serialize(format="turtle")
        res = self.transport.post_rdf(self.entity_endpoint, data=turtle)
        res.raise_for_status()
        return res.headers.get("Location", "")

    def register_sample(
        self,
        label: str,
        description: Optional[str] = None,
        store: str = "default",
        was_generated_by: Optional[str] = None,
    ) -> str:
        """
        Register a sample (prov:Entity) created during a synthesis or other activity.

        Args:
            label (str): Human-readable label for the sample.
            description (str, optional): Description of the sample.
            store (str): Logical store or container.
            was_generated_by (str, optional): URI of the activity that generated the sample.

        Returns:
            str: The URI of the registered sample.
        """
        sample_uri: str = self._generate_uri(store, "samples")

        g: Graph = Graph()
        sample_ref: URIRef = URIRef(sample_uri)
        g.add((sample_ref, RDF.type, PROV.Entity))
        g.add((sample_ref, RDF.type, SOSA.Sample))
        g.add((sample_ref, RDFS.label, Literal(label)))
        g.add(
            (
                sample_ref,
                DCTERMS.isPartOf,
                URIRef(f"{self.namespace_base}/store/{store}"),
            )
        )

        if description:
            g.add((sample_ref, DCTERMS.description, Literal(description)))
        if was_generated_by:
            g.add((sample_ref, PROV.wasGeneratedBy, URIRef(was_generated_by)))

        turtle: str = g.serialize(format="turtle")
        res = self.transport.post_rdf(self.entity_endpoint, data=turtle)
        res.raise_for_status()
        return res.headers.get("Location", "")
