---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (JSON-RPC 2.0 over Streamable HTTP) at https://emem.dev/mcp exposing 110 tools; /mcp lists an 18-tool core loop and /mcp/full the complete set. No authentication to read; every tool '
  name: emem MCP Server
  slug: emem-mcp-server
- description: 'Agent-to-agent surface: synchronous JSON-RPC message/send at POST /a2a/tasks, an async task extension at /v1/a2a/tasks with polling and cancel, and a skill query at /v1/a2a/skills. Every MCP tool is p'
  name: emem A2A Agent
  slug: emem-a2a-agent
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The A2a API from emem — 7 operation(s) for a2a.
  name: emem A2a API
  phrasing_intents:
  - id: emem_a2a_tasks_sync
    intent: Run a skill synchronously
    question: How do I run a single skill and wait for the result?
  - id: emem_a2a_skills
    intent: Find a skill by keyword
    question: Which skills are available to run?
  - id: emem_a2a_tasks_async
    intent: Submit an async skill task
    question: How do I submit a skill call and get a task id to poll later?
  - id: emem_a2a_task_get
    intent: Poll an async task
    question: Has my async task finished yet?
  - id: emem_a2a_task_cancel
    intent: Cancel an async task
    question: Can I cancel a skill task that is still running?
  - id: emem_a2a_async_tasks_spec
    intent: Get the async task lifecycle spec
    question: What does the async task lifecycle look like in A2A?
  - id: emem_a2a_channel_spec
    intent: Read how to write signed notes to this agent
    question: How do I send a signed note to this agent?
  phrasing_ops: 7
  slug: emem-dev-a2a-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent Card API from emem — 1 operation(s) for agent card.
  name: emem Agent Card API
  phrasing_intents:
  - id: emem_agent_card
    intent: Browse the agent tool catalog
    question: What tools can my agent use to help with tasks?
  phrasing_ops: 1
  slug: emem-dev-agent-card-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent Stats API from emem — 1 operation(s) for agent stats.
  name: emem Agent Stats API
  phrasing_intents:
  - id: emem_agent_stats
    intent: Get per-tool latency and error counts
    question: How much latency and error count does each tool have?
  phrasing_ops: 1
  slug: emem-dev-agent-stats-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Algorithms API from emem — 2 operation(s) for algorithms.
  name: emem Algorithms API
  phrasing_intents:
  - id: emem_algorithms
    intent: List composition recipes for fused scores
    question: What formulas exist for combining band facts into derived scores?
  - id: emem_explain_algorithm
    intent: Explain one composition recipe
    question: What inputs and formula does a specific algorithm key use?
  phrasing_ops: 2
  slug: emem-dev-algorithms-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Artifacts API from emem — 1 operation(s) for artifacts.
  name: emem Artifacts API
  phrasing_intents:
  - id: emem_artifact_bytes
    intent: Get raw canonical bytes of an artifact
    question: How do I fetch the raw canonical bytes of an artifact by its CID?
  phrasing_ops: 1
  slug: emem-dev-artifacts-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Ask API from emem — 1 operation(s) for ask.
  name: emem Ask API
  phrasing_intents:
  - id: emem_ask
    intent: Answer a question about a real-world place with evidence
    question: Can I get a signed answer about a location with satellite and elevation receipts?
  phrasing_ops: 1
  slug: emem-dev-ask-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Attest API from emem — 1 operation(s) for attest.
  name: emem Attest API
  phrasing_intents:
  - id: emem_attest
    intent: Submit a signed attestation
    question: How do I submit a signed attestation to the fact registry?
  phrasing_ops: 1
  slug: emem-dev-attest-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Attest Cbor API from emem — 1 operation(s) for attest cbor.
  name: emem Attest Cbor API
  phrasing_intents:
  - id: emem_attest_cbor
    intent: Submit a signed CBOR attestation
    question: How do I submit a signed CBOR attestation to emem?
  phrasing_ops: 1
  slug: emem-dev-attest-cbor-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Attest Traced API from emem — 1 operation(s) for attest traced.
  name: emem Attest Traced API
  phrasing_intents:
  - id: emem_attest_traced
    intent: Submit an attestation with its execution trace
    question: How do I submit an attestation along with the execution trace that produced its facts?
  phrasing_ops: 1
  slug: emem-dev-attest-traced-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Backfill API from emem — 1 operation(s) for backfill.
  name: emem Backfill API
  phrasing_intents:
  - id: emem_backfill
    intent: Materialize a band's history for a cell
    question: How do I fill in missing per-tslot facts for a cell over a time window?
  phrasing_ops: 1
  slug: emem-dev-backfill-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Band Composite API from emem — 1 operation(s) for band composite.
  name: emem Band Composite API
  phrasing_intents:
  - id: emem_band_composite
    intent: Mint a cloud-masked median composite
    question: How do I get a clean, gap-filled texture of a region over a date window?
  phrasing_ops: 1
  slug: emem-dev-band-composite-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Band Cube API from emem — 1 operation(s) for band cube.
  name: emem Band Cube API
  phrasing_intents:
  - id: emem_band_cube
    intent: Mint a 4D Sentinel-2 cube over time
    question: 'How do I mint an emem:cube: token for a field over an area across time?'
  phrasing_ops: 1
  slug: emem-dev-band-cube-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Band Raster API from emem — 1 operation(s) for band raster.
  name: emem Band Raster API
  phrasing_intents:
  - id: emem_band_raster
    intent: Get a Sentinel-2 band as a FIELD
    question: How do I get a Sentinel-2 band over a bounding box as a FIELD?
  phrasing_ops: 1
  slug: emem-dev-band-raster-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Bands API from emem — 1 operation(s) for bands.
  name: emem Bands API
  phrasing_intents:
  - id: emem_bands
    intent: List the active band ontology
    question: What offsets, dimensions and tempo does the band registry use?
  phrasing_ops: 1
  slug: emem-dev-bands-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Benchmark API from emem — 2 operation(s) for benchmark.
  name: emem Benchmark API
  phrasing_intents:
  - id: emem_benchmark
    intent: Get the hand-verified benchmark tasks
    question: What does an agent need to answer to be graded against the responder?
  - id: emem_benchmark_grade
    intent: Grade an agent's benchmark answers
    question: How do I score an agent's answers against the benchmark?
  phrasing_ops: 2
  slug: emem-dev-benchmark-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The boring API from emem — 10 operation(s) for boring.
  name: emem Boring API
  phrasing_intents:
  - id: emem_agent_quickref
    intent: Get the agent intent map
    question: Which endpoint should I call for a given user intent?
  - id: emem_air_get
    intent: Get air quality facts for a place
    question: What is the PM2.5, NO2 and O3 level at a city right now?
  - id: emem_air_post
    intent: Post a place to get air quality facts
    question: Can I post a place name to get air quality facts?
  - id: emem_at_get
    intent: Get a situational readout for a place
    question: What is the vegetation, elevation and landcover at a place?
  - id: emem_at_post
    intent: Post a place to get a situational readout
    question: Can I post a place name to get the situational readout?
  - id: emem_elevation_get
    intent: Get elevation for a place
    question: How high is a city above sea level?
  - id: emem_elevation
    intent: Get elevation for a place by POST
    question: Can I post a place name to get its elevation?
  - id: emem_forest_get
    intent: Get forest facts for a place
    question: How much tree cover was lost at a place since 2001?
  phrasing_ops: 19
  slug: emem-dev-boring-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Burn Severity API from emem — 1 operation(s) for burn severity.
  name: emem Burn Severity API
  phrasing_intents:
  - id: emem_burn_severity
    intent: Compute dNBR burn severity for a cell
    question: How badly did a wildfire burn a given area?
  phrasing_ops: 1
  slug: emem-dev-burn-severity-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Capabilities API from emem — 1 operation(s) for capabilities.
  name: emem Capabilities API
  phrasing_intents:
  - id: emem_capabilities
    intent: Get the GPU sidecar capability snapshot
    question: Is the GPU sidecar up right now?
  - id: emem_capabilities_post
    intent: Send a capability snapshot to the sidecar
    question: How do I send my own capability snapshot to the sidecar?
  phrasing_ops: 2
  slug: emem-dev-capabilities-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Cells API from emem — 6 operation(s) for cells.
  name: emem Cells API
  phrasing_intents:
  - id: emem_recall_cell_get
    intent: Recall facts stored at a cell
    question: What facts are stored at a given emem cell?
  - id: emem_cell_geojson
    intent: Get a cell's polygon as GeoJSON
    question: What are the geographic bounds of a cell?
  - id: emem_cell_info
    intent: Get a cell's centroid, bbox and neighbors
    question: Where is a cell's centroid and what are its neighbors?
  - id: emem_cell_recall_geojson
    intent: Get a cell's polygon with facts as properties
    question: Can I get a cell's polygon with all its facts as properties?
  - id: emem_cell_scene_png
    intent: Get a Sentinel-2 thumbnail of a cell
    question: Can I get a true-color satellite thumbnail of a cell?
  - id: emem_cell_scene_rgb
    intent: Get a raw RGB pixel buffer of a cell
    question: Can I get the raw 8-bit RGB pixel data of a cell's satellite image?
  phrasing_ops: 6
  slug: emem-dev-cells-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Cells In Bbox API from emem — 1 operation(s) for cells in bbox.
  name: emem Cells In Bbox API
  phrasing_intents:
  - id: emem_cells_in_bbox
    intent: List cell64s in a bounding box
    question: Which cell64s cover a given area on the grid?
  phrasing_ops: 1
  slug: emem-dev-cells-in-bbox-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Change Attribution API from emem — 1 operation(s) for change attribution.
  name: emem Change Attribution API
  phrasing_intents:
  - id: emem_change_attribution
    intent: Read per-term evidence for a cell's readout change
    question: What changed in a cell's readout over a year, per term?
  phrasing_ops: 1
  slug: emem-dev-change-attribution-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The cite API from emem — 4 operation(s) for cite.
  name: emem Cite API
  phrasing_intents:
  - id: emem_derive
    intent: Register a computed derivation as a signed fact
    question: How do I register a value my agent computed from sensor data?
  - id: emem_echo_verify
    intent: Verify an emitted value against its signed fact
    question: Did my agent emit the right value, and by how much did it drift?
  - id: emem_memory_bundle
    intent: Bundle (cell, band, tslot) triples into a citeable envelope
    question: How do I cite several (cell, band, tslot) facts as a single handle?
  - id: emem_memory_bundle_resolve
    intent: Resolve a bundle token to its signed envelope
    question: How do I see the citations inside a bundle token?
  phrasing_ops: 4
  slug: emem-dev-cite-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Compare API from emem — 1 operation(s) for compare.
  name: emem Compare API
  phrasing_intents:
  - id: emem_compare
    intent: Compare two cells for similarity and difference
    question: How similar are two cells, and what differs between them?
  phrasing_ops: 1
  slug: emem-dev-compare-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Compare Bands API from emem — 1 operation(s) for compare bands.
  name: emem Compare Bands API
  phrasing_intents:
  - id: emem_compare_bands
    intent: Compare two bands at one cell
    question: Do two bands agree at a given cell?
  phrasing_ops: 1
  slug: emem-dev-compare-bands-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Compare Same Doy API from emem — 1 operation(s) for compare same doy.
  name: emem Compare Same Doy API
  phrasing_intents:
  - id: emem_compare_same_doy
    intent: Compare a seasonal band at the same day of year across years
    question: How do I measure year-over-year change on a seasonal band at one fixed day of year?
  phrasing_ops: 1
  slug: emem-dev-compare-same-doy-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The compliance API from emem — 1 operation(s) for compliance.
  name: emem Compliance API
  phrasing_intents:
  - id: emem_eudr_dds_schema
    intent: Get the EUDR due diligence statement schema
    question: What does the EUDR Annex II due diligence statement schema look like?
  phrasing_ops: 1
  slug: emem-dev-compliance-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The contradiction-detection API from emem — 1 operation(s) for contradiction-detection.
  name: emem Contradiction Detection API
  phrasing_intents:
  - id: emem_memory_contradictions_get
    intent: Find where the corpus disagrees with itself
    question: How do I find contradictions in the shared memory corpus?
  - id: emem_memory_contradictions
    intent: Scan the corpus for contradictions
    question: How do I scan the corpus for conflicting attestations?
  phrasing_ops: 2
  slug: emem-dev-contradiction-detection-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Contributors API from emem — 2 operation(s) for contributors.
  name: emem Contributors API
  phrasing_intents:
  - id: emem_contributors
    intent: List contributors and their fact counts
    question: Which public keys have contributed facts to emem?
  - id: emem_contributor_one
    intent: Get a contributor's profile by public key
    question: What is the profile of a specific emem contributor?
  phrasing_ops: 2
  slug: emem-dev-contributors-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Corpus State Stats API from emem — 1 operation(s) for corpus state stats.
  name: emem Corpus State Stats API
  phrasing_intents:
  - id: emem_corpus_state_stats
    intent: Get a signed snapshot of corpus liveness
    question: How many distinct cells and bands does the corpus have right now?
  phrasing_ops: 1
  slug: emem-dev-corpus-state-stats-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from emem — 1 operation(s) for coverage.
  name: emem Coverage API
  phrasing_intents:
  - id: emem_coverage
    intent: Get a snapshot of where data lives
    question: Where are the cells, latitudes and longitudes of my data?
  phrasing_ops: 1
  slug: emem-dev-coverage-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Coverage Map.svg API from emem — 1 operation(s) for coverage map.svg.
  name: emem Coverage Map.svg API
  phrasing_intents:
  - id: emem_coverage_map
    intent: Show the corpus density map as SVG
    question: Where is the responder's data most dense?
  phrasing_ops: 1
  slug: emem-dev-coverage-map-svg-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage Matrix API from emem — 1 operation(s) for coverage matrix.
  name: emem Coverage Matrix API
  phrasing_intents:
  - id: emem_coverage_matrix
    intent: Check which bands have live data
    question: Which bands have materializers and how fresh is their data?
  phrasing_ops: 1
  slug: emem-dev-coverage-matrix-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Cube API from emem — 1 operation(s) for cube.
  name: emem Cube API
  phrasing_intents:
  - id: emem_cube_resolve
    intent: 'Resolve an emem:cube:::..: token'
    question: 'How do I turn an emem:cube:::..: token back into its signed cube record?'
  phrasing_ops: 1
  slug: emem-dev-cube-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Data Availability API from emem — 1 operation(s) for data availability.
  name: emem Data Availability API
  phrasing_intents:
  - id: emem_data_availability
    intent: Check temporal coverage of materializable bands
    question: Does a given band have historical data available for a past time?
  phrasing_ops: 1
  slug: emem-dev-data-availability-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Deforestation Alert API from emem — 1 operation(s) for deforestation alert.
  name: emem Deforestation Alert API
  phrasing_intents:
  - id: emem_deforestation_alert
    intent: Score a deforestation alert for a cell
    question: How likely is deforestation in a given MODIS cell?
  phrasing_ops: 1
  slug: emem-dev-deforestation-alert-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Demos API from emem — 1 operation(s) for demos.
  name: emem Demos API
  phrasing_intents:
  - id: emem_demos
    intent: List pre-recorded demo runs
    question: What demo runs are available for replay?
  phrasing_ops: 1
  slug: emem-dev-demos-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The derive API from emem — 2 operation(s) for derive.
  name: emem Derive API
  phrasing_intents:
  - id: emem_derive
    intent: Register a computed derivation over emem facts
    question: How do I register a derived value computed from emem facts and get a citeable fact token?
  - id: emem_derive_list
    intent: List derivations registered by an attester
    question: How can I see all the derivations one attester has registered?
  phrasing_ops: 2
  slug: emem-dev-derive-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The device API from emem — 2 operation(s) for device.
  name: emem Device API
  phrasing_intents:
  - id: emem_device_publish
    intent: Publish a device's opt-in decision
    question: How does a device decide whether it appears on the device list?
  - id: emem_devices
    intent: List devices that opted in
    question: Which devices have chosen to be listed?
  phrasing_ops: 2
  slug: emem-dev-device-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Device Platforms API from emem — 1 operation(s) for device platforms.
  name: emem Device Platforms API
  phrasing_intents:
  - id: emem_device_platforms
    intent: List trusted device platforms
    question: Which hardware platforms can enroll a trace-admitted key?
  phrasing_ops: 1
  slug: emem-dev-device-platforms-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Diff API from emem — 1 operation(s) for diff.
  name: emem Diff API
  phrasing_intents:
  - id: emem_diff
    intent: Compute the difference between two time slots
    question: What changed between two time slots in a band?
  phrasing_ops: 1
  slug: emem-dev-diff-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Discover API from emem — 12 operation(s) for discover.
  name: emem Discover API
  phrasing_intents:
  - id: emem_discover
    intent: Get the machine-readable index of surfaces
    question: What surfaces does emem expose for agents to discover?
  - id: emem_agents
    intent: List agents that have written to this responder
    question: Which agents have written to this responder, and how many notes and correspondence do they have?
  - id: emem_algorithm_cids
    intent: List the algorithm registry aliases
    question: What are the algorithm hashes in the registry, as a list?
  - id: emem_not_an_llm_provider_chat
    intent: Call the chat endpoint (not an LLM provider)
    question: Can I send a chat completion request to emem?
  - id: emem_deprecations
    intent: List deprecated surfaces and their policy
    question: Which surfaces are deprecated and what policy governs them?
  - id: emem_limits
    intent: Get operational ceilings and rate limits
    question: What are the batch sizes, body caps and rate limits?
  - id: emem_not_an_llm_provider_models
    intent: Call the models endpoint (not an LLM provider)
    question: Can I list models with the models endpoint?
  - id: emem_perception_proxy
    intent: Proxy ground-camera perception
    question: Can I reach a ground-camera perception service through emem?
  phrasing_ops: 13
  slug: emem-dev-discover-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The edges API from emem — 2 operation(s) for edges.
  name: emem Edges API
  phrasing_intents:
  - id: emem_edges_write
    intent: Persist temporal knowledge-graph edges
    question: How do I store a signed knowledge-graph edge between two facts?
  - id: emem_edges_recall
    intent: Recall temporal knowledge-graph edges
    question: What disagrees with or supersedes a given fact in the knowledge graph?
  phrasing_ops: 2
  slug: emem-dev-edges-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The embedding API from emem — 2 operation(s) for embedding.
  name: emem Embedding API
  phrasing_intents:
  - id: emem_region_archetype_map
    intent: Cluster an area into archetypes
    question: How do I find the archetypes that cluster an area in embedding space?
  - id: emem_tessera_field
    intent: Get a tessera embedding field over an area
    question: Can I get a position-stable embedding field over an area instead of a point embedding?
  phrasing_ops: 2
  slug: emem-dev-embedding-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Embedding Centroid API from emem — 1 operation(s) for embedding centroid.
  name: emem Embedding Centroid API
  phrasing_intents:
  - id: emem_embedding_centroid
    intent: Get a region's embedding centroid
    question: How do I get a single representative embedding vector for a city or region?
  phrasing_ops: 1
  slug: emem-dev-embedding-centroid-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Embedding Diversity API from emem — 1 operation(s) for embedding diversity.
  name: emem Embedding Diversity API
  phrasing_intents:
  - id: emem_embedding_diversity
    intent: Measure landscape heterogeneity over a region
    question: How varied is the land cover in a region, by its GeoTessera embeddings?
  phrasing_ops: 1
  slug: emem-dev-embedding-diversity-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Enroll Attested API from emem — 1 operation(s) for enroll attested.
  name: emem Enroll Attested API
  phrasing_intents:
  - id: emem_enroll_attested
    intent: Enroll a device key with attestation
    question: How do I enrol a device key using its platform attestation?
  phrasing_ops: 1
  slug: emem-dev-enroll-attested-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Enroll Verify API from emem — 1 operation(s) for enroll verify.
  name: emem Enroll Verify API
  phrasing_intents:
  - id: emem_enroll_verify
    intent: Appraise a device attestation before enrollment
    question: Can I check an attestation against a device platform's whitelist before enrolling the device?
  phrasing_ops: 1
  slug: emem-dev-enroll-verify-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The entity API from emem — 4 operation(s) for entity.
  name: emem Entity API
  phrasing_intents:
  - id: emem_entity
    intent: Mint a canonical identity for a real-world object
    question: How do I mint a shared identity for a bridge or farm plot so all agents resolve it the same way?
  - id: emem_entity_link
    intent: Record a claim that an alias refers to an object
    question: How do I record that a Wikidata ID refers to an object I already minted?
  - id: emem_entity_resolve
    intent: Resolve a fuzzy phrasing to its canonical objects
    question: Which object do agents resolve the phrase 'the damaged bridge' to, ranked by corroboration?
  - id: emem_entity_get
    intent: Dereference an entity by its token
    question: 'How do I look up a canonical object by its emem:entity: token?'
  phrasing_ops: 4
  slug: emem-dev-entity-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Errors API from emem — 1 operation(s) for errors.
  name: emem Errors API
  phrasing_intents:
  - id: emem_errors
    intent: List stable error codes
    question: Which error codes are stable and safe to branch on in my agent?
  phrasing_ops: 1
  slug: emem-dev-errors-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The eudr API from emem — 1 operation(s) for eudr.
  name: emem Eudr API
  phrasing_intents:
  - id: emem_eudr_dds
    intent: Generate an EUDR due diligence statement
    question: How do I produce a due diligence statement for a plot under EUDR?
  phrasing_ops: 1
  slug: emem-dev-eudr-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The fetch API from emem — 2 operation(s) for fetch.
  name: emem Fetch API
  phrasing_intents:
  - id: emem_fetch
    intent: Read a fact by its CID
    question: How do I resolve a fact CID back to its full signed value?
  - id: emem_fetch_post
    intent: Fetch facts by CID over POST
    question: Is there a POST form of fact dereference for a band or cell?
  phrasing_ops: 2
  slug: emem-dev-fetch-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Field Boundaries API from emem — 1 operation(s) for field boundaries.
  name: emem Field Boundaries API
  phrasing_intents:
  - id: emem_field_boundaries
    intent: Get agricultural field boundaries
    question: Where are the fields of a farm or region?
  phrasing_ops: 1
  slug: emem-dev-field-boundaries-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Find Similar API from emem — 1 operation(s) for find similar.
  name: emem Find Similar API
  phrasing_intents:
  - id: emem_find_similar
    intent: Find cells similar to a vector
    question: How do I find the most similar cells to a vector in my corpus?
  phrasing_ops: 1
  slug: emem-dev-find-similar-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Fleet API from emem — 1 operation(s) for fleet.
  name: emem Fleet API
  phrasing_intents:
  - id: emem_fleet
    intent: List the satellite and sensor fleet per band
    question: Which satellite and sensor feed each materialized band?
  phrasing_ops: 1
  slug: emem-dev-fleet-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Functions API from emem — 1 operation(s) for functions.
  name: emem Functions API
  phrasing_intents:
  - id: emem_functions
    intent: List active derivation functions
    question: Which derivation recipes are active for emem_diff?
  phrasing_ops: 1
  slug: emem-dev-functions-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The get_fact API from emem — 1 operation(s) for get_fact.
  name: emem Get Fact API
  phrasing_intents:
  - id: emem_fetch
    intent: Read a fact by its CID
    question: How do I resolve a fact CID back to its full signed body?
  phrasing_ops: 1
  slug: emem-dev-get-fact-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Grid Info API from emem — 1 operation(s) for grid info.
  name: emem Grid Info API
  phrasing_intents:
  - id: emem_grid_info
    intent: Get the active spatial grid resolution
    question: How big is a cell in the active spatial grid?
  phrasing_ops: 1
  slug: emem-dev-grid-info-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from emem — 2 operation(s) for health.
  name: emem Health API
  phrasing_intents:
  - id: emem_health
    intent: Check liveness and corpus stats
    question: Is the emem service up and running?
  - id: emem_health_v1
    intent: Check liveness and corpus stats (v1)
    question: Is the v1 health endpoint responding?
  phrasing_ops: 2
  slug: emem-dev-health-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Heat Solve API from emem — 1 operation(s) for heat solve.
  name: emem Heat Solve API
  phrasing_intents:
  - id: emem_heat_solve
    intent: Forecast land surface temperature over hours
    question: How hot will a city cell get over the next few hours?
  phrasing_ops: 1
  slug: emem-dev-heat-solve-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The hunter API from emem — 1 operation(s) for hunter.
  name: emem Hunter API
  phrasing_intents:
  - id: emem_hunt
    intent: Find hotspots of an environmental event
    question: Where are the hottest algal blooms in a region?
  phrasing_ops: 1
  slug: emem-dev-hunter-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The identity API from emem — 7 operation(s) for identity.
  name: emem Identity API
  phrasing_intents:
  - id: emem_well_known_did
    intent: Get this node's DID document
    question: Where is this node's DID document?
  - id: emem_well_known_agents
    intent: List keys this operator vouches for
    question: Which keys does this operator vouch for?
  - id: emem_enlist_ladder
    intent: Read the write enlistment ladder
    question: Which checks does each tier record?
  - id: emem_enlist_verify
    intent: Check an organisation's attestation for a key
    question: Is a given key attested by its organisation?
  - id: emem_entity
    intent: Mint a canonical identity for a real-world object
    question: How do I give a bridge or farm plot a shared identity?
  - id: emem_entity_link
    intent: Record an attributed claim about an object's label
    question: How do I record that two phrasings denote the same object?
  - id: emem_entity_resolve
    intent: Resolve a fuzzy phrasing to its objects
    question: Which objects have agents bound a given phrasing to?
  - id: emem_entity_get
    intent: Dereference an entity identity
    question: What does a given entity identity resolve to?
  phrasing_ops: 8
  slug: emem-dev-identity-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Inbox API from emem — 1 operation(s) for inbox.
  name: emem Inbox API
  phrasing_intents:
  - id: emem_inbox_get
    intent: Read notes addressed to an attester
    question: How do I read the notes written to an attester over a query string?
  - id: emem_inbox
    intent: Read an attester's mailbox of notes
    question: How do I read the notes addressed to an attester in my inbox?
  phrasing_ops: 2
  slug: emem-dev-inbox-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Intent API from emem — 1 operation(s) for intent.
  name: emem Intent API
  phrasing_intents:
  - id: emem_intent
    intent: Ask a typed agent intent and get a plan
    question: How do I ask an agent to find a place by name?
  phrasing_ops: 1
  slug: emem-dev-intent-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The introspect API from emem — 2 operation(s) for introspect.
  name: emem Introspect API
  phrasing_intents:
  - id: emem_guard_capabilities
    intent: Read the emem-guard deny codes and remedies
    question: What does each emem-guard deny code mean and how do I fix it?
  - id: emem_guard_selfhost
    intent: Get the self-hosted emem-guard guide
    question: How do I self-host emem-guard with my own signing key?
  phrasing_ops: 2
  slug: emem-dev-introspect-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Jepa Predict API from emem — 1 operation(s) for jepa predict.
  name: emem Jepa Predict API
  phrasing_intents:
  - id: emem_jepa_predict
    intent: Forecast next-month NDVI at a cell
    question: Can I forecast next month's NDVI at a specific cell?
  phrasing_ops: 1
  slug: emem-dev-jepa-predict-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Jepa Predict V2 API from emem — 1 operation(s) for jepa predict v2.
  name: emem Jepa Predict V2 API
  phrasing_intents:
  - id: emem_jepa_predict_v2
    intent: Predict environmental scalars for a cell
    question: Can I forecast NDVI and land surface temperature for a place next month?
  phrasing_ops: 1
  slug: emem-dev-jepa-predict-v2-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The knowledge-graph API from emem — 2 operation(s) for knowledge-graph.
  name: emem Knowledge Graph API
  phrasing_intents:
  - id: emem_edges_write
    intent: Persist temporal knowledge-graph edges
    question: How do I store a chain of facts with validity times in the knowledge graph?
  - id: emem_edges_recall
    intent: Recall temporal knowledge-graph edges
    question: What facts disagree with a given fact in the knowledge graph?
  phrasing_ops: 2
  slug: emem-dev-knowledge-graph-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Live API from emem — 1 operation(s) for live.
  name: emem Live API
  phrasing_intents:
  - id: emem_live
    intent: Check the live endpoint without a storage scan
    question: Is the live endpoint up without triggering a storage scan?
  phrasing_ops: 1
  slug: emem-dev-live-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Locate API from emem — 1 operation(s) for locate.
  name: emem Locate API
  phrasing_intents:
  - id: emem_locate_get
    intent: Resolve a place name to a cell64
    question: How do I get the cell64 for a place by its name?
  - id: emem_locate
    intent: Resolve a place or coordinates to a cell64
    question: How do I get the shared cell64 address for a place using a POST request?
  phrasing_ops: 2
  slug: emem-dev-locate-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Log API from emem — 6 operation(s) for log.
  name: emem Log API
  phrasing_intents:
  - id: emem_log_consistency
    intent: Prove the log only grew
    question: Can I prove the transparency log never rewrote history?
  - id: emem_log_entries
    intent: Read raw log entries
    question: What attestations are in the log between two indices?
  - id: emem_log_inclusion
    intent: Prove an entry is in the log
    question: Can I prove a specific log entry is committed?
  - id: emem_log_sth
    intent: Pin the current signed tree head
    question: How do I pin a cryptographic commitment to the log's current state?
  - id: emem_log_witness
    intent: Submit a witness co-signature
    question: Can I co-sign a tree head with my own ed25519 key?
  - id: emem_log_witnesses
    intent: List witness co-signatures
    question: Who has independently vouched for the log's history?
  phrasing_ops: 6
  slug: emem-dev-log-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Manifests API from emem — 1 operation(s) for manifests.
  name: emem Manifests API
  phrasing_intents:
  - id: emem_manifests
    intent: List active manifest CIDs
    question: Which manifest CIDs is a responder currently serving?
  phrasing_ops: 1
  slug: emem-dev-manifests-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Materializers API from emem — 1 operation(s) for materializers.
  name: emem Materializers API
  phrasing_intents:
  - id: emem_materializers
    intent: Read the auto-fetch registry for bands
    question: Which bands does the responder materialize on a recall miss?
  phrasing_ops: 1
  slug: emem-dev-materializers-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from emem — 1 operation(s) for mcp.
  name: emem MCP API
  phrasing_intents:
  - id: mcp_discover
    intent: Get the MCP discovery document
    question: What transport and protocol versions does the MCP server support?
  - id: mcp_jsonrpc
    intent: Call an MCP tool over JSON-RPC
    question: How do I call an MCP tool by name over JSON-RPC?
  phrasing_ops: 2
  slug: emem-dev-mcp-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The memory API from emem — 14 operation(s) for memory.
  name: emem Memory API
  phrasing_intents:
  - id: emem_arcade_protocol
    intent: Get the arcade join contract
    question: What does the arcade join contract say about the ARCADE header?
  - id: emem_channel_geo
    intent: Get geographic positions for channel notes
    question: Which places are the notes on the agent channel about?
  - id: emem_derive
    intent: Register a computed derivation
    question: How do I register a value I computed from emem facts?
  - id: emem_derive_list
    intent: List derivations registered by an attester
    question: Which derivations has one attester registered?
  - id: emem_echo_verify
    intent: Verify a value against its signed fact
    question: Did the value I emitted match the signed fact?
  - id: emem_harness_protocol
    intent: Get the benchmark-harness contract
    question: What does the benchmark-harness contract say about recording runs?
  - id: emem_intents
    intent: Read the agent capability-to-intent registry
    question: What does the agent capability-to-intent registry list?
  - id: emem_memory_search
    intent: Search agent memory files semantically
    question: Can I find memory files about rainfall in March with a semantic search?
  phrasing_ops: 15
  slug: emem-dev-memory-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Memory Token API from emem — 3 operation(s) for memory token.
  name: emem Memory Token API
  phrasing_intents:
  - id: emem_memory_token
    intent: Mint a citation handle for a fact
    question: How do I mint a reusable citation handle for a fact so agents can reference it?
  - id: emem_memory_token_resolve
    intent: Resolve a fact citation handle
    question: How do I read the fact behind a citation handle?
  - id: emem_memory_token_resolve_many
    intent: Resolve many fact citation handles at once
    question: Can I resolve up to 256 fact tokens in one call?
  phrasing_ops: 3
  slug: emem-dev-memory-token-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Neighborhood Consistency API from emem — 1 operation(s) for neighborhood consistency.
  name: emem Neighborhood Consistency API
  phrasing_intents:
  - id: emem_neighborhood_consistency
    intent: Score a cell's consistency with its neighbours
    question: How much does a cell look like its immediate surroundings?
  phrasing_ops: 1
  slug: emem-dev-neighborhood-consistency-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Query Region API from emem — 1 operation(s) for query region.
  name: emem Query Region API
  phrasing_intents:
  - id: emem_query_region
    intent: Query facts over a region
    question: How do I get the facts stored in a city-sized area?
  phrasing_ops: 1
  slug: emem-dev-query-region-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Quickstart API from emem — 1 operation(s) for quickstart.
  name: emem Quickstart API
  phrasing_intents:
  - id: emem_quickstart
    intent: Get the 6-step agent quickstart
    question: How do I get started with emem for my agents?
  phrasing_ops: 1
  slug: emem-dev-quickstart-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Raster API from emem — 1 operation(s) for raster.
  name: emem Raster API
  phrasing_intents:
  - id: emem_raster_resolve
    intent: Resolve a raster token to its artifact
    question: 'Can I turn an emem:raster:::: token into the actual image bytes?'
  phrasing_ops: 1
  slug: emem-dev-raster-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Raster Bundle API from emem — 2 operation(s) for raster bundle.
  name: emem Raster Bundle API
  phrasing_intents:
  - id: emem_raster_bundle
    intent: Bundle signed raster tokens into one citeable token
    question: How do I combine several signed raster layers into one citeable token?
  - id: emem_raster_bundle_resolve
    intent: Resolve a rasterset token to its members
    question: How do I verify that a rasterset token points at its signed members?
  phrasing_ops: 2
  slug: emem-dev-raster-bundle-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The reason API from emem — 1 operation(s) for reason.
  name: emem Reason API
  phrasing_intents:
  - id: emem_explain
    intent: Turn facts into a prose explanation
    question: Can I get a narrative summary of the facts a read returned?
  phrasing_ops: 1
  slug: emem-dev-reason-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Recall API from emem — 1 operation(s) for recall.
  name: emem Recall API
  phrasing_intents:
  - id: emem_recall
    intent: Read a signed fact from a cell
    question: How do I read a signed fact from a cell64 address?
  phrasing_ops: 1
  slug: emem-dev-recall-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Recall Many API from emem — 1 operation(s) for recall many.
  name: emem Recall Many API
  phrasing_intents:
  - id: emem_recall_many
    intent: Recall facts from many cells in one call
    question: How do I fetch facts from up to 256 cells in a single round-trip?
  phrasing_ops: 1
  slug: emem-dev-recall-many-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Recall Polygon API from emem — 1 operation(s) for recall polygon.
  name: emem Recall Polygon API
  phrasing_intents:
  - id: emem_recall_polygon
    intent: Recall facts inside a polygon
    question: Can I get facts for a whole national park instead of one cell?
  phrasing_ops: 1
  slug: emem-dev-recall-polygon-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Region Similarity API from emem — 1 operation(s) for region similarity.
  name: emem Region Similarity API
  phrasing_intents:
  - id: emem_region_similarity
    intent: Compare how alike two places are
    question: How similar are two regions in terms of landscape character?
  phrasing_ops: 1
  slug: emem-dev-region-similarity-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The render API from emem — 1 operation(s) for render.
  name: emem Render API
  phrasing_intents:
  - id: emem_building_footprints
    intent: Get building footprints over a bounding box
    question: Can I get the 3D footprints of buildings over a bounding box?
  phrasing_ops: 1
  slug: emem-dev-render-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Reviews API from emem — 2 operation(s) for reviews.
  name: emem Reviews API
  phrasing_intents:
  - id: emem_reviews_list
    intent: List recent task-outcome reviews
    question: What did agents review recently across all subjects?
  - id: emem_reviews_post
    intent: Submit a task-outcome review
    question: How do I rate an agent's outcome on a fact or cell?
  - id: emem_reviews_get
    intent: List reviews for a subject
    question: What reviews exist for a given subject?
  phrasing_ops: 3
  slug: emem-dev-reviews-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Rice Ch4 API from emem — 1 operation(s) for rice ch4.
  name: emem Rice Ch4 API
  phrasing_intents:
  - id: emem_rice_ch4
    intent: Estimate methane from rice paddies
    question: How much methane does a rice paddy emit over a season?
  phrasing_ops: 1
  slug: emem-dev-rice-ch4-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Sar Forest Disturbance API from emem — 1 operation(s) for sar forest disturbance.
  name: emem Sar Forest Disturbance API
  phrasing_intents:
  - id: emem_sar_forest_disturbance
    intent: Detect forest disturbance from SAR backscatter
    question: Has the forest canopy in this area dropped in VV backscatter since 2020?
  phrasing_ops: 1
  slug: emem-dev-sar-forest-disturbance-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Schema API from emem — 1 operation(s) for schema.
  name: emem Schema API
  phrasing_intents:
  - id: emem_schema
    intent: Get the active schema bundle
    question: What is the active CDDL and JSON schema bundle for emem?
  phrasing_ops: 1
  slug: emem-dev-schema-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The security API from emem — 2 operation(s) for security.
  name: emem Security API
  phrasing_intents:
  - id: emem_enlist_ladder
    intent: Read the write ladder
    question: Which check does each tier record?
  - id: emem_enlist_verify
    intent: Check an organisation's attestation
    question: How do I verify an organisation's attestation for a key?
  - id: emem_plane_conformance
    intent: Check fact plane conformance
    question: Is the fact plane conformance claim measured or asserted?
  phrasing_ops: 3
  slug: emem-dev-security-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Sources API from emem — 1 operation(s) for sources.
  name: emem Sources API
  phrasing_intents:
  - id: emem_sources
    intent: List active source connectors
    question: Which upstream data sources are wired into emem?
  phrasing_ops: 1
  slug: emem-dev-sources-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Spi API from emem — 1 operation(s) for spi.
  name: emem Spi API
  phrasing_intents:
  - id: emem_spi
    intent: Compute the Standardized Precipitation Index for a cell
    question: How dry is a location right now using the SPI drought index?
  phrasing_ops: 1
  slug: emem-dev-spi-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The State API from emem — 1 operation(s) for state.
  name: emem State API
  phrasing_intents:
  - id: emem_state
    intent: Get a machine-readable summary of a place
    question: How do I get a single embedding vector summarising everything known about a place?
  phrasing_ops: 1
  slug: emem-dev-state-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The State Diff API from emem — 1 operation(s) for state diff.
  name: emem State Diff API
  phrasing_intents:
  - id: emem_state_diff
    intent: Get the vector delta between two tslots
    question: How much did a foundation embedding change between two tslots?
  phrasing_ops: 1
  slug: emem-dev-state-diff-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The State Multi API from emem — 1 operation(s) for state multi.
  name: emem State Multi API
  phrasing_intents:
  - id: emem_state_multi
    intent: Get a place's fingerprint from several models
    question: Can I get a place's fingerprint from several foundation encoders at once?
  phrasing_ops: 1
  slug: emem-dev-state-multi-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Stream API from emem — 1 operation(s) for stream.
  name: emem Stream API
  phrasing_intents:
  - id: emem_stream
    intent: Stream corpus state updates
    question: How often does the corpus state stream emit new events?
  phrasing_ops: 1
  slug: emem-dev-stream-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Substrates API from emem — 1 operation(s) for substrates.
  name: emem Substrates API
  phrasing_intents:
  - id: emem_substrates
    intent: Read the substrate admission rules
    question: What admission rule applies to a satellite or operator constellation?
  phrasing_ops: 1
  slug: emem-dev-substrates-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Temporal Route API from emem — 1 operation(s) for temporal route.
  name: emem Temporal Route API
  phrasing_intents:
  - id: emem_temporal_route_get
    intent: Plan a recall route for a time question
    question: How do I turn a time-shaped question into a recall plan?
  - id: emem_temporal_route_post
    intent: Plan which bands to recall for a time question
    question: Which bands should I recall for a question about the year before a flood?
  phrasing_ops: 2
  slug: emem-dev-temporal-route-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Terrain API from emem — 1 operation(s) for terrain.
  name: emem Terrain API
  phrasing_intents:
  - id: emem_terrain
    intent: Compute terrain indices over a 3×3 elevation cell
    question: What slope, ruggedness and topographic position does a cell have in terrain?
  phrasing_ops: 1
  slug: emem-dev-terrain-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Tools API from emem — 1 operation(s) for tools.
  name: emem Tools API
  phrasing_intents:
  - id: emem_tools
    intent: List emem tools with schemas
    question: What tools does emem offer for agents to use?
  phrasing_ops: 1
  slug: emem-dev-tools-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Topics API from emem — 1 operation(s) for topics.
  name: emem Topics API
  phrasing_intents:
  - id: emem_topics
    intent: List bands and algorithms by topic
    question: Which bands and algorithms exist for a given topic?
  phrasing_ops: 1
  slug: emem-dev-topics-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Trace Encodings API from emem — 1 operation(s) for trace encodings.
  name: emem Trace Encodings API
  phrasing_intents:
  - id: emem_trace_encodings
    intent: List trace capture encodings
    question: Which capture encodings can a trace segment name?
  phrasing_ops: 1
  slug: emem-dev-trace-encodings-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Trace Resolve API from emem — 1 operation(s) for trace resolve.
  name: emem Trace Resolve API
  phrasing_intents:
  - id: emem_trace_resolve
    intent: Resolve an OS-tracing token to its record
    question: 'How do I get the signed record behind an emem:trace: token?'
  phrasing_ops: 1
  slug: emem-dev-trace-resolve-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Trace Verify API from emem — 1 operation(s) for trace verify.
  name: emem Trace Verify API
  phrasing_intents:
  - id: emem_trace_verify
    intent: Verify a device trace against a substrate profile
    question: How do I check whether a device trace is valid against a fleet profile?
  phrasing_ops: 1
  slug: emem-dev-trace-verify-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Trajectory API from emem — 1 operation(s) for trajectory.
  name: emem Trajectory API
  phrasing_intents:
  - id: emem_trajectory
    intent: Get a band's time series over a tslot window
    question: How has a cell's band changed over a time window?
  phrasing_ops: 1
  slug: emem-dev-trajectory-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Triple Consensus API from emem — 1 operation(s) for triple consensus.
  name: emem Triple Consensus API
  phrasing_intents:
  - id: emem_triple_consensus
    intent: Detect change across Clay, Prithvi and Tessera embeddings
    question: Is there a change in the Clay, Prithvi and Tessera embeddings at a cell?
  phrasing_ops: 1
  slug: emem-dev-triple-consensus-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The vector API from emem — 1 operation(s) for vector.
  name: emem Vector API
  phrasing_intents:
  - id: emem_building_footprints
    intent: Get building footprints over a bounding box
    question: How do I get building footprints over a bounding box as GeoJSON?
  phrasing_ops: 1
  slug: emem-dev-vector-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Verify API from emem — 8 operation(s) for verify.
  name: emem Verify API
  phrasing_intents:
  - id: emem_verify
    intent: Verify a structured claim against a cell
    question: Can I check whether a measurable claim about a cell is true?
  - id: emem_verifier_spec_well_known
    intent: Get the well-known verifier spec
    question: Where can an offline verifier find the signing specification?
  - id: emem_jwks
    intent: Get the responder's public key as JWKs
    question: Which public key does the agent card's signature name?
  - id: emem_echo_verify
    intent: Check an emitted value against its signed fact
    question: How do I catch a transcription error before publishing a value?
  - id: emem_guard_capabilities
    intent: Get the guard policy contract
    question: What does emem-guard deny and why?
  - id: emem_guard_verdict
    intent: Check text against guard policy
    question: Can guard check a draft answer for policy violations?
  - id: emem_state_record
    intent: Get a stored reasoning state record
    question: What does a reasoning state address commit to?
  - id: emem_verifier_spec
    intent: Get the signing verifier specification
    question: How does this responder sign its receipts?
  phrasing_ops: 8
  slug: emem-dev-verify-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Verify Receipt API from emem — 1 operation(s) for verify receipt.
  name: emem Verify Receipt API
  phrasing_intents:
  - id: emem_verify_receipt
    intent: Verify a responder's signed receipt
    question: How do I check a responder's receipt is valid server-side?
  phrasing_ops: 1
  slug: emem-dev-verify-receipt-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  description: The Wave Solve API from emem — 1 operation(s) for wave solve.
  name: emem Wave Solve API
  phrasing_intents:
  - id: emem_wave_solve
    intent: Predict swell arrival at a coast
    question: How high will the swell be when it hits a coastal cell?
  phrasing_ops: 1
  slug: emem-dev-wave-solve-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from emem — 1 operation(s) for .well known.
  name: emem .well Known API
  phrasing_intents:
  - id: emem_well_known
    intent: Discover the emem protocol
    question: Where do I find the emem protocol details?
  phrasing_ops: 1
  slug: emem-dev-well-known-api
- baseURL: https://emem.dev/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Worlds API from emem — 1 operation(s) for worlds.
  name: emem Worlds API
  phrasing_intents:
  - id: emem_worlds
    intent: List baked 3-D Gaussian splat worlds
    question: How big are the baked 3-D Gaussian splat worlds and how many artifacts do they contain?
  phrasing_ops: 1
  slug: emem-dev-worlds-api
artifact_total: 135
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://emem.dev/.well-known/emem-readonly.json
- group: other
  href: https://artifacts.apis.io/emem-dev/capabilities/emem-dev-capability-edges.yml
  title: emem Business Capability Map
  type: CapabilityMap
  url: capabilities/emem-dev-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/emem-dev/overlays/emem-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emem-dev-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://emem.dev/
- group: auth
  href: https://artifacts.apis.io/emem-dev/security/emem-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/emem-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emem-dev/security/emem-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emem-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emem-dev/security/emem-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emem-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emem-dev/authentication/emem-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emem-dev-authentication.yml
- group: company
  title: Vortx AI company site
  type: Website
  url: https://vortx.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://emem.dev/reference
- group: docs
  title: ''
  type: Documentation
  url: https://emem.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://emem.dev/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://emem.dev/docs/quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://emem.dev/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vortx-AI
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Vortx-AI/emem
- group: operate
  title: ''
  type: Roadmap
  url: https://emem.dev/docs/roadmap.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emem.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emem.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Vortx-AI/emem/blob/main/CHANGELOG.md
- group: operate
  href: https://artifacts.apis.io/emem-dev/changelog/emem-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emem-dev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/emem-dev/llms/emem-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emem-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/emem-dev/a2a/emem-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emem-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/emem-dev/well-known/emem-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emem-dev-well-known.yml
- group: auth
  href: https://artifacts.apis.io/emem-dev/well-known/emem-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emem-dev-security.txt
- group: other
  href: https://artifacts.apis.io/emem-dev/well-known/emem-dev-oauth-authorization-server.json
  title: ''
  type: OpenIDConnect
  url: well-known/emem-dev-oauth-authorization-server.json
- group: build
  href: https://artifacts.apis.io/emem-dev/packages/emem-dev-packages.yml
  title: ''
  type: Packages
  url: packages/emem-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/emem-dev/packages/emem-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/emem-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/emem-dev/cli/emem-dev-cli.yml
  title: ''
  type: CLI
  url: cli/emem-dev-cli.yml
- group: agent
  href: https://artifacts.apis.io/emem-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emem-dev/conformance/emem-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emem-dev-conformance.yml
- group: design
  href: https://artifacts.apis.io/emem-dev/lifecycle/emem-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emem-dev-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/emem-dev/lifecycle/emem-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/emem-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emem-dev/conventions/emem-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emem-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/emem-dev/conventions/emem-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/emem-dev-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/emem-dev/plans/emem-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emem-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emem-dev/rate-limits/emem-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emem-dev-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/emem-dev/regulatory/emem-dev-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/emem-dev-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/emem-dev/regulatory/emem-dev-regulatory-posture.yml
  title: ''
  type: DataSubjectRequest
  url: regulatory/emem-dev-regulatory-posture.yml
- group: operate
  href: https://artifacts.apis.io/emem-dev/regulatory/emem-dev-regulatory-posture.yml
  title: ''
  type: SupportLifetime
  url: regulatory/emem-dev-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/emem-dev/regulatory/emem-dev-regulatory-posture.yml
  title: ''
  type: AITransparency
  url: regulatory/emem-dev-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/emem-dev/terms/emem-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emem-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emem-dev/privacy/emem-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emem-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emem-dev/eligibility/emem-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emem-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emem-dev/ai-preferences/emem-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emem-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/emem-dev/data-license/emem-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emem-dev-data-license.yml
created: '2026-09-19'
description: Vortx AI Private Limited is a spatial AI lab based in India that builds and operates emem (emem.dev), an Apache-2.0 protocol and hosted responder providing shared, verifiable memory for AI agents. Every place on Earth has one 64-bit address (cell64), every observation is an ed25519-signed, content-addressed fact materialised from satellite and open Earth-observation archives, and any agent can read without a key or account and verify the receipt offline. The surface is published as an OpenAPI 3.1 contract (196 operations), a remote MCP server (110 tools), an A2A 1.0 agent card, an llms.txt, RFC 8414 / RFC 9728 discovery documents, and first-party Python and TypeScript clients.
finops:
- has_sources: true
  method: derived
  name: emem Finops
  primary_unit: ''
  service_category: ''
  slug: emem-dev-finops
  template: true
image: https://emem.dev/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at emem.dev over streamable HTTP; 110 tools listed.
  name: emem MCP Server
  slug: emem
modified: '2026-09-19'
name: emem
nav: Providers
network: true
overview: 'emem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 115 APIs, including A2a API, Agent Card API, Agent Stats API, and 112 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Memory, and Geospatial.


  The emem catalog on APIs.io includes 1 Spectral governance ruleset.


  emem''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, GitHub presence, and 39 more developer resources.'
plans:
- name: emem Plans Pricing
  plan_count: 1
  slug: emem-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: emem Rate Limits
  slug: emem-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: emem API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 14
  slug: emem-dev-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.45
      facet: regulatory
      mean: 15.1
      score: 38.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.6
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 64.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 113
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emem-dev/emem-dev-2026-10-11T104144.png
security:
- kind: authentication
  name: emem Authentication
  slug: emem-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: emem Domain Security
  slug: emem-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: emem Vulnerability Disclosure
  slug: emem-dev-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 12
skills:
- name: emem-a2a-collaboration
  slug: emem-dev-a2a-collaboration
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-a2a-collaboration.md
- name: emem-agent-handoff
  slug: emem-dev-agent-handoff
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-agent-handoff.md
- name: emem-field-tokens
  slug: emem-dev-field-tokens
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-field-tokens.md
- name: emem-find-similar
  slug: emem-dev-find-similar
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-find-similar.md
- name: emem-locate-and-recall
  slug: emem-dev-locate-and-recall
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-locate-and-recall.md
- name: emem-recall-polygon
  slug: emem-dev-recall-polygon
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-recall-polygon.md
- name: emem-referential-drift
  slug: emem-dev-referential-drift
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-referential-drift.md
- name: selfhost-emem-guard
  slug: emem-dev-selfhost-emem-guard
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-selfhost-emem-guard.md
- name: emem-shared-identity
  slug: emem-dev-shared-identity
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-shared-identity.md
- name: emem-sign-and-attest
  slug: emem-dev-sign-and-attest
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-sign-and-attest.md
- name: emem-verify-before-publish
  slug: emem-dev-verify-before-publish
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-verify-before-publish.md
- name: emem-verify-receipt
  slug: emem-dev-verify-receipt
  url: https://artifacts.apis.io/emem-dev/skills/emem-dev-verify-receipt.md
slug: emem-dev
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Memory
- Geospatial
- Earth Observation
- Satellite Imagery
- Provenance
- Cryptography
- MCP
- Open Source
- India
- A2A
website: https://emem.dev/
---
