
"""Storage abstractions used throughout the SDL code base.

This package exposes high level store implementations as well as the
``StoreManager`` helper used by services to access them.  Each concrete
store implements one or more capability interfaces (see
``intersect_sdl.store.capabilities``) so that callers can remain agnostic of
the underlying technology (SPARQL, SQL, MongoDB, object stores, etc.).
"""
