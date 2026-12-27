---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 1
  name: Macaroon Network Agentic Access
  operation_count: 120
  slug: macaroonnetwork-com-agentic-access
  summary_line: 120 operations · 87 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The network router MCP server — a live Streamable HTTP endpoint at https://api.macaroonnetwork.com/mcp (serverInfo macaroon-network 0.3.0, protocol 2025-06-18) answering initialize and tools/list anon
  name: Macaroon Network MCP Server
  slug: mcp-server
- description: A free, read-only Streamable HTTP MCP server at https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/ (serverInfo macaroon-bible-evidence 0.3.0) exposing eleven bounded tools over pinned Berean S
  name: Macaroon Bible Evidence MCP Server
  slug: bible-evidence-mcp
- description: An Agent2Agent 0.3.0 endpoint at https://api.macaroonnetwork.com/a2a (JSON-RPC; message/send, tasks/get and tasks/cancel implemented) described by a conformant agent card served from both /.well-known
  name: Macaroon Network A2A Agent
  slug: a2a-agent
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The A2a API from Macaroon Network — 2 operation(s) for a2a.
  name: Macaroon Network A2a API
  phrasing_intents:
  - id: a2a_jsonrpc_a2a_post
    intent: Send an A2A JSON-RPC request
    question: How do I call the A2A JSON-RPC 2.0 endpoint?
  - id: a2a_health_a2a_health_get
    intent: Check A2A liveness
    question: Is the A2A service up?
  phrasing_ops: 2
  slug: macaroonnetwork-com-a2a-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The AI FOR SCIENCE API from Macaroon Network — 3 operation(s) for ai for science.
  name: Macaroon Network AI FOR SCIENCE API
  phrasing_intents:
  - id: execute_polymathica_validated_solver_index_v1
    intent: Search the validated Polymathica solver index
    question: Which validated PDE solvers can I search in Polymathica?
  - id: execute_vortx_dream_v1
    intent: Explore heated-channel designs with VortX Dream
    question: Can I explore heated-channel designs with a reference-validated surrogate?
  - id: execute_vortx_pinn_v1
    intent: Train and validate a heated-channel PINN
    question: How do I train a PhysicsNeMo heated-channel PINN with real GPU fields?
  phrasing_ops: 3
  slug: macaroonnetwork-com-ai-for-science-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The AI MODEL DATA API from Macaroon Network — 1 operation(s) for ai model data.
  name: Macaroon Network AI MODEL DATA API
  phrasing_intents:
  - id: execute_polymathica_scientific_model_search_v1
    intent: Search scientific model records by topic
    question: Can I find machine-learning model records on a given scientific topic?
  phrasing_ops: 1
  slug: macaroonnetwork-com-ai-model-data-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Auth.md API from Macaroon Network — 1 operation(s) for auth.md.
  name: Macaroon Network Auth.md API
  phrasing_intents:
  - id: auth_md_auth_md_get
    intent: Discover the auth.md registration endpoint
    question: Where is the auth.md registration endpoint for agent discovery?
  phrasing_ops: 1
  slug: macaroonnetwork-com-auth-md-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The COMPLIANCE & RISK API from Macaroon Network — 12 operation(s) for compliance & risk.
  name: Macaroon Network COMPLIANCE & RISK API
  phrasing_intents:
  - id: execute_sanctions_pep_screening_v1
    intent: Screen a name against sanctions and PEP lists
    question: How do I screen a person against US, EU and UK sanctions lists and PEP data in one call?
  - id: execute_federal_register_search_v1
    intent: Search U.S. federal regulatory documents
    question: How do I find proposed or final rules from a U.S. federal agency?
  - id: execute_companies_house_live_discovery_v1
    intent: Discover current UK companies
    question: How do I find UK companies whose name contains a word and is still active?
  - id: execute_companies_house_live_profile_v1
    intent: Get the current profile of a UK company
    question: How do I get the current status, type and SIC codes of a UK company?
  - id: execute_companies_house_live_search_v1
    intent: Search current UK company metadata
    question: How do I search current UK company metadata by name?
  - id: execute_nvd_cve_search_v1
    intent: Search the full NVD CVE corpus
    question: How do I search the complete NVD CVE corpus for a vulnerability?
  - id: execute_sec_filing_search_v1
    intent: Search SEC EDGAR filings
    question: How do I search SEC filings by keyword, company or form type?
  - id: execute_recalls_search_v1
    intent: Search FDA product recalls
    question: How do I find recent US food and drug recalls by manufacturer?
  phrasing_ops: 12
  slug: macaroonnetwork-com-compliance-risk-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The COMPUTATIONAL RESEARCH API from Macaroon Network — 1 operation(s) for computational research.
  name: Macaroon Network COMPUTATIONAL RESEARCH API
  phrasing_intents:
  - id: execute_polymathica_solver_evidence_report_v1
    intent: Get an evidence report for a Polymathica solver
    question: Is a given Polymathica solver validated, and where is its evidence?
  phrasing_ops: 1
  slug: macaroonnetwork-com-computational-research-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The DATA & EVIDENCE API from Macaroon Network — 3 operation(s) for data & evidence.
  name: Macaroon Network DATA & EVIDENCE API
  phrasing_intents:
  - id: execute_polymathica_archive_statistics_v1
    intent: Summarize the Polymathica archive
    question: What are the aggregate statistics for the Polymathica archive?
  - id: execute_polymathica_archive_search_v1
    intent: Search the Polymathica archive
    question: Can I search the Polymathica archive by domain or file type?
  - id: execute_polymathica_archive_record_v1
    intent: Get one Polymathica archive record
    question: How do I look up a single sanitized Polymathica record?
  phrasing_ops: 3
  slug: macaroonnetwork-com-data-evidence-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The DATA & INFRASTRUCTURE API from Macaroon Network — 1 operation(s) for data & infrastructure.
  name: Macaroon Network DATA & INFRASTRUCTURE API
  phrasing_intents:
  - id: execute_polymathica_transaction_intelligence_v1
    intent: Measure live marketplace commerce activity
    question: What is the total volume and success rate across all payment rails right now?
  phrasing_ops: 1
  slug: macaroonnetwork-com-data-infrastructure-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The DATA LOOKUP API from Macaroon Network — 23 operation(s) for data lookup.
  name: Macaroon Network DATA LOOKUP API
  phrasing_intents:
  - id: execute_tx_new_business_change_feed_v1
    intent: List new Texas franchise taxpayers
    question: Which Texas franchise taxpayers were newly added to the active roster since a date?
  - id: execute_uk_logistics_operator_change_feed_v1
    intent: List UK hauliers with licence changes
    question: Which UK hauliers had their licence status changed or fleet size altered since a date?
  - id: execute_uk_logistics_operator_risk_check_v1
    intent: Check a UK haulier's licence and company status
    question: Is a UK haulier's licence still valid while its registered company is dissolved?
  - id: execute_nhtsa_vehicle_recall_search_v1
    intent: Look up U.S. vehicle safety recalls
    question: What safety recall affects a car by make, model and year?
  - id: execute_us_weather_forecast_alerts_v1
    intent: Get weather forecast and alerts for a location
    question: What is the weather forecast and active alerts for a latitude and longitude?
  - id: execute_uk_parliament_search_v1
    intent: Search UK MPs and Bills
    question: Who is a current or former MP in the UK Parliament?
  - id: execute_world_bank_wdi_indicator_search_v1
    intent: Search World Bank development indicators
    question: What is the GDP or inflation for a country from the World Bank?
  - id: execute_drug_medicine_metadata_search_v1
    intent: Look up drug and medicine metadata
    question: What active ingredients and dosage form does a medicine have?
  phrasing_ops: 23
  slug: macaroonnetwork-com-data-lookup-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The DEVELOPER DATA API from Macaroon Network — 1 operation(s) for developer data.
  name: Macaroon Network DEVELOPER DATA API
  phrasing_intents:
  - id: execute_polymathica_scientific_code_search_v1
    intent: Find scientific software repositories by topic
    question: Which scientific software repositories exist for a given topic?
  phrasing_ops: 1
  slug: macaroonnetwork-com-developer-data-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Execute API from Macaroon Network — 1 operation(s) for execute.
  name: Macaroon Network Execute API
  phrasing_intents:
  - id: execute_payment_required_execute__capability_id__get
    intent: Check the price of a capability
    question: How much does a particular capability cost before I call it?
  - id: execute_capability_execute__capability_id__post
    intent: Call a capability with input
    question: How do I run a capability with my own input data?
  phrasing_ops: 2
  slug: macaroonnetwork-com-execute-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The FAITH & THEOLOGY API from Macaroon Network — 11 operation(s) for faith & theology.
  name: Macaroon Network FAITH & THEOLOGY API
  phrasing_intents:
  - id: execute_christian_scripture_passage_context_v1
    intent: Get a verse with surrounding context
    question: How do I get a Bible verse plus the ten verses before and after it?
  - id: execute_christian_scripture_keyword_search_v1
    intent: Concordance-style Bible keyword search
    question: Can I search the Bible for a word and get every occurrence with source labels?
  - id: execute_christian_scripture_reading_plan_v1
    intent: Get today's reading from a Bible plan
    question: What is today's reading from a seven-day gospel, psalm or wisdom plan?
  - id: execute_christian_topic_scripture_guide_v1
    intent: Get Bible passages on a topic
    question: What Bible passages and reflection prompts exist for a given topic?
  - id: execute_christian_scripture_lookup_v1
    intent: Look up a Bible passage by reference
    question: How do I look up a Bible verse by book, chapter and verse?
  - id: execute_christian_salvation_guide_v1
    intent: Get a scripture guide on salvation
    question: What Bible passages and reflection steps explain salvation?
  - id: execute_christian_passage_compare_v1
    intent: Compare two Bible versions side by side
    question: Can I compare a passage in the Berean Standard Bible and World English Bible without blending?
  - id: execute_christian_devotional_blessing_v1
    intent: Get a devotional blessing
    question: Can I get a scripture-grounded blessing for reflection?
  phrasing_ops: 11
  slug: macaroonnetwork-com-faith-theology-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Health API from Macaroon Network — 1 operation(s) for health.
  name: Macaroon Network Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the service health
    question: Is the Macaroon Network service up and responding?
  phrasing_ops: 1
  slug: macaroonnetwork-com-health-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The INFRASTRUCTURE & UTILITY API from Macaroon Network — 1 operation(s) for infrastructure & utility.
  name: Macaroon Network INFRASTRUCTURE & UTILITY API
  phrasing_intents:
  - id: execute_chain_state_snapshot_v1
    intent: Get live chain state snapshot
    question: What is the current block number and gas price on Base and Polygon?
  phrasing_ops: 1
  slug: macaroonnetwork-com-infrastructure-utility-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Internal API from Macaroon Network — 2 operation(s) for internal.
  name: Macaroon Network Internal API
  phrasing_intents:
  - id: internal_universal_search_internal_universal_search_post
    intent: Run an internal universal search
    question: How do I run a raw universal search from execute.py?
  - id: commercial_page_view_internal_commercial_page_view_post
    intent: Record a commercial page view
    question: How do I record a commercial page view for a service?
  phrasing_ops: 2
  slug: macaroonnetwork-com-internal-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Listings API from Macaroon Network — 3 operation(s) for listings.
  name: Macaroon Network Listings API
  phrasing_intents:
  - id: get_listings_listings_get
    intent: List all listings
    question: What listings are available on Macaroon Network?
  - id: create_listing_listings_post
    intent: Create a listing
    question: How do I publish a new agent capability listing?
  - id: search_listings_listings_search_get
    intent: Search listings by intent
    question: Which listings match a given search intent?
  - id: get_listing_listings__capability_id__get
    intent: Get a listing
    question: What does a specific listing say about its agent capability?
  - id: delete_listing_listings__capability_id__delete
    intent: Delete a listing
    question: How do I remove a listing?
  phrasing_ops: 5
  slug: macaroonnetwork-com-listings-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Llms.txt API from Macaroon Network — 1 operation(s) for llms.txt.
  name: Macaroon Network Llms.txt API
  phrasing_intents:
  - id: llms_txt_llms_txt_get
    intent: Read the llms.txt root document
    question: What does llms.txt say about the service?
  phrasing_ops: 1
  slug: macaroonnetwork-com-llms-txt-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Macaroon Network Agent Services API from Macaroon Network — 1 operation(s) for macaroon network agent services.
  name: Macaroon Network Macaroon Network Agent Services API
  phrasing_intents:
  - id: api_root__get
    intent: Probe the API root
    question: What is the stable entry point for the Macaroon Network API?
  phrasing_ops: 1
  slug: macaroonnetwork-com-macaroon-network-agent-services-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Marketing API from Macaroon Network — 1 operation(s) for marketing.
  name: Macaroon Network Marketing API
  phrasing_intents:
  - id: marketing_email_signup_api_marketing_email_signup_post
    intent: Sign up for marketing emails
    question: How do I subscribe to the Macaroon Network marketing newsletter?
  phrasing_ops: 1
  slug: macaroonnetwork-com-marketing-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The PRODUCT DEVELOPMENT API from Macaroon Network — 1 operation(s) for product development.
  name: Macaroon Network PRODUCT DEVELOPMENT API
  phrasing_intents:
  - id: execute_product_requirements_document_v2
    intent: Generate a product requirements document from a brief
    question: How do I turn a typed product brief into a deterministic requirements document?
  phrasing_ops: 1
  slug: macaroonnetwork-com-product-development-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Provider API from Macaroon Network — 3 operation(s) for provider.
  name: Macaroon Network Provider API
  phrasing_intents:
  - id: provider_whoami_api_provider_whoami_get
    intent: Check my own provider identity
    question: Which provider account am I authenticated as?
  - id: submit_provider_candidate_api_provider_candidates_post
    intent: Submit a provider candidate for review
    question: How do I offer my capability as a provider?
  - id: get_provider_candidate_status_api_provider_candidates__submission_id__get
    intent: Check a provider candidate's review status
    question: Has my provider candidate been accepted yet?
  phrasing_ops: 3
  slug: macaroonnetwork-com-provider-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Public API from Macaroon Network — 19 operation(s) for public.
  name: Macaroon Network Public API
  phrasing_intents:
  - id: public_marketplace_stats_api_public_stats_get
    intent: Get the 24-hour independent sales count
    question: How many independent sales happened in the last 24 hours?
  - id: public_catalog_taxonomy_api_public_taxonomy_get
    intent: List the public catalog categories
    question: What categories does the public catalog cover?
  - id: public_mcp_servers_api_public_mcp_servers_get
    intent: List live MCP servers
    question: Which MCP servers are currently live?
  - id: public_sources_api_public_sources_get
    intent: List reviewed public sources
    question: Which public sources are reviewed and what are their coverage limits?
  - id: public_services_api_public_services_get
    intent: List public services
    question: What public services are available?
  - id: public_service_search_api_public_services_search_get
    intent: Search public services
    question: Can I search public services by keyword?
  - id: public_gpt_faith_scripture_lookup_api_public_gpt_faith_scripture_lookup_post
    intent: Look up verses in a scripture book
    question: Can I get the verses from a specific chapter of a scripture book?
  - id: public_gpt_faith_action_api_public_gpt_faith_action_post
    intent: Ask a scripture question through a faith service
    question: Can I ask a Bible question through a faith service with GPT?
  phrasing_ops: 19
  slug: macaroonnetwork-com-public-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Receipts API from Macaroon Network — 1 operation(s) for receipts.
  name: Macaroon Network Receipts API
  phrasing_intents:
  - id: get_receipt_api_receipts__receipt_id__get
    intent: Get a receipt
    question: How do I look up the provenance and limitations of a receipt?
  phrasing_ops: 1
  slug: macaroonnetwork-com-receipts-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The RESEARCH & ANALYSIS API from Macaroon Network — 1 operation(s) for research & analysis.
  name: Macaroon Network RESEARCH & ANALYSIS API
  phrasing_intents:
  - id: execute_consensus_science_reviewer_v1
    intent: Review evidence bundles for consensus
    question: How do I get a consensus review of a bundle of evidence?
  phrasing_ops: 1
  slug: macaroonnetwork-com-research-analysis-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The RESEARCH DATA API from Macaroon Network — 9 operation(s) for research data.
  name: Macaroon Network RESEARCH DATA API
  phrasing_intents:
  - id: execute_weathernext_point_forecast_v1
    intent: Look up a point forecast from WeatherNext
    question: Can I get a point-location weather forecast from WeatherNext for a location?
  - id: execute_property_price_search_v1
    intent: Search UK property sale prices
    question: What did a house sell for in a UK town recently?
  - id: execute_economic_indicator_search_v1
    intent: Search macroeconomic indicator values
    question: What is the inflation rate in the US and EU over recent years?
  - id: execute_nih_reporter_grant_search_v1
    intent: Search NIH biomedical research grants
    question: Which NIH institutes fund research on a given disease?
  - id: execute_commercial_use_licence_check_v1
    intent: Check a dataset's commercial use licence
    question: Is a given dataset, paper or model commercially reusable?
  - id: execute_crossref_research_paper_metadata_v1
    intent: Search research paper metadata
    question: Can I get DOI metadata for a research paper without its abstract?
  - id: execute_usgs_earthquake_event_search_v1
    intent: Search recent earthquake events
    question: What were the magnitude and depth of recent significant earthquakes?
  - id: execute_polymathica_scientific_dataset_search_v1
    intent: Find scientific datasets by topic
    question: Where can I find scientific datasets on a given topic?
  phrasing_ops: 9
  slug: macaroonnetwork-com-research-data-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Robots.txt API from Macaroon Network — 1 operation(s) for robots.txt.
  name: Macaroon Network Robots.txt API
  phrasing_intents:
  - id: api_robots_robots_txt_get
    intent: Tell indexers which paths to avoid
    question: Which paths should crawlers avoid on the Macaroon Network?
  phrasing_ops: 1
  slug: macaroonnetwork-com-robots-txt-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The Router API from Macaroon Network — 1 operation(s) for router.
  name: Macaroon Network Router API
  phrasing_intents:
  - id: router_resolve_api_router_resolve_post
    intent: Resolve an agent intent with constraints
    question: How do I ask the agent router to resolve a scientific intent?
  phrasing_ops: 1
  slug: macaroonnetwork-com-router-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The SIMULATION & CFD API from Macaroon Network — 3 operation(s) for simulation & cfd.
  name: Macaroon Network SIMULATION & CFD API
  phrasing_intents:
  - id: execute_polymathica_heated_channel_job_v1
    intent: Submit a heated-channel PINN GPU job
    question: How do I submit a PINN job for a heated channel simulation?
  - id: execute_vortx_validate_v1
    intent: Validate CFD evidence against v1 criteria
    question: Can I check whether my CFD convergence and mass-flow evidence meets v1 acceptance criteria?
  - id: execute_polymathica_cfd_simulation_validator_v1
    intent: Validate CFD simulation evidence
    question: How do I validate CFD simulation results for convergence and continuity?
  phrasing_ops: 3
  slug: macaroonnetwork-com-simulation-cfd-api
- baseURL: https://api.macaroonnetwork.com
  baseurl_source: declared
  description: The .well Known API from Macaroon Network — 8 operation(s) for .well known.
  name: Macaroon Network .well Known API
  phrasing_intents:
  - id: a2a_agent_card__well_known_agent_card_json_get
    intent: Get the A2A agent card
    question: Where is the A2A agent card served?
  - id: a2a_agent_card_legacy_path__well_known_agent_json_get
    intent: Get the legacy A2A agent card
    question: Does the older A2A path still serve the agent card?
  - id: x402_well_known__well_known_x402_get
    intent: Get the x402 compatibility document
    question: Where is the x402 compatibility document?
  - id: llms_txt__well_known_llms_txt_get
    intent: Get the llms.txt listing
    question: Where is the llms.txt listing of AI models?
  - id: agent_capabilities__well_known_agent_capabilities_get
    intent: Get the agent capabilities document
    question: What capabilities does the agent advertise?
  - id: ai_catalog__well_known_ai_catalog_json_get
    intent: Get the AI catalog
    question: Where is the AI catalog?
  - id: api_catalog_linkset__well_known_api_catalog_get
    intent: Get the API catalog linkset
    question: Where is the API catalog linkset?
  - id: oauth_protected_resource__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource metadata
    question: Where is the OAuth protected resource metadata?
  phrasing_ops: 8
  slug: macaroonnetwork-com-well-known-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/macaroonnetwork-com/capabilities/macaroonnetwork-com-capability-edges.yml
  title: Macaroon Network Business Capability Map
  type: CapabilityMap
  url: capabilities/macaroonnetwork-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/macaroonnetwork-com/overlays/macaroonnetwork-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/macaroonnetwork-com-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/macaroonnetwork-com/security/macaroonnetwork-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/macaroonnetwork-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macaroonnetwork-com/security/macaroonnetwork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macaroonnetwork-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/macaroonnetwork-com/agentic-access/macaroonnetwork-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/macaroonnetwork-com-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://macaroonnetwork.com/
- group: docs
  title: Listing pages (per-capability contracts and integration steps)
  type: Documentation
  url: https://macaroonnetwork.com/listings
- group: docs
  title: Swagger UI
  type: APIReference
  url: https://api.macaroonnetwork.com/docs
- group: start
  title: Quick start (curl / Python / MCP, home page)
  type: GettingStarted
  url: https://macaroonnetwork.com/
- group: auth
  title: auth.md (payment-not-authentication model)
  type: Authentication
  url: https://macaroonnetwork.com/auth.md
- group: commercial
  title: Services catalogue with live USDC prices and PayPal subscriptions
  type: Pricing
  url: https://macaroonnetwork.com/services
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macaroonnetwork.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macaroonnetwork.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@macaroonnetwork.com
- group: build
  title: macaroonnetwork-mcp source (founder account, no organization)
  type: GitHub
  url: https://github.com/kevmoz/macaroonnetwork-mcp
- group: other
  href: https://artifacts.apis.io/macaroonnetwork-com/a2a/macaroonnetwork-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/macaroonnetwork-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/macaroonnetwork-com/mcp/macaroonnetwork-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/macaroonnetwork-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/macaroonnetwork-com/well-known/macaroonnetwork-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macaroonnetwork-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/macaroonnetwork-com/well-known/macaroonnetwork-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/macaroonnetwork-com-security.txt
- group: other
  href: https://artifacts.apis.io/macaroonnetwork-com/well-known/macaroonnetwork-com-api-catalog.json
  title: RFC 9727 api-catalog linkset
  type: APICatalog
  url: well-known/macaroonnetwork-com-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/macaroonnetwork-com/llms/macaroonnetwork-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macaroonnetwork-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/macaroonnetwork-com/llms/macaroonnetwork-com-api-llms.txt
  title: llms.txt (API host)
  type: LLMsTxt
  url: llms/macaroonnetwork-com-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/macaroonnetwork-com/authentication/macaroonnetwork-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macaroonnetwork-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/macaroonnetwork-com/conventions/macaroonnetwork-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/macaroonnetwork-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/macaroonnetwork-com/errors/macaroonnetwork-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/macaroonnetwork-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/macaroonnetwork-com/data-model/macaroonnetwork-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/macaroonnetwork-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/macaroonnetwork-com/rate-limits/macaroonnetwork-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/macaroonnetwork-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/macaroonnetwork-com/plans/macaroonnetwork-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macaroonnetwork-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/macaroonnetwork-com/conformance/macaroonnetwork-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macaroonnetwork-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/macaroonnetwork-com/lifecycle/macaroonnetwork-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/macaroonnetwork-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/macaroonnetwork-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/macaroonnetwork-com/packages/macaroonnetwork-com-packages.yml
  title: ''
  type: Packages
  url: packages/macaroonnetwork-com-packages.yml
- group: auth
  title: security.txt (RFC 9116 security contact)
  type: Security
  url: https://macaroonnetwork.com/.well-known/security.txt
- group: other
  title: Terms — AI-generated and automated output; Privacy — AI systems and automated processing
  type: AITransparency
  url: https://macaroonnetwork.com/terms
- group: other
  title: Privacy policy — Your choices and rights
  type: DataSubjectRequest
  url: https://macaroonnetwork.com/privacy
- group: other
  title: Privacy policy — Service providers and transfers
  type: Subprocessors
  url: https://macaroonnetwork.com/privacy
- group: commercial
  href: https://artifacts.apis.io/macaroonnetwork-com/terms/macaroonnetwork-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/macaroonnetwork-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/macaroonnetwork-com/privacy/macaroonnetwork-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/macaroonnetwork-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/macaroonnetwork-com/eligibility/macaroonnetwork-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/macaroonnetwork-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/macaroonnetwork-com/data-license/macaroonnetwork-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/macaroonnetwork-com-data-license.yml
created: '2026-09-19'
description: 'Macaroon Network is a UK-operated marketplace where autonomous AI agents discover, pay for and execute live-data and scientific-computing capabilities. Seventy-nine sale-ready listings — UK company and haulage checks, sanctions/PEP screening, VAT/IBAN/LEI validation, domain trust, government, health, weather and CVE lookups, source-labelled Bible evidence, and Polymathica/VortX scientific solvers — are sold pay-per-call in USDC on Base over x402 v2 (HTTP 402 + PAYMENT-REQUIRED, retried with PAYMENT-SIGNATURE), with settlement gated on a falsifiable acceptance predicate evaluated against the real response. The surface is agent-native by construction: an OpenAPI 3.1 contract at api.macaroonnetwork.com/openapi.json, a conformant A2A 0.3.0 agent card, two live Streamable HTTP MCP servers (the network router and a free read-only Bible Evidence server, both in the official MCP registry), an RFC 9727 api-catalog, RFC 9728 protected-resource metadata, an RFC 9116 security.txt, llms.txt,
  an x402 discovery document and a JSON agent-capabilities catalogue. Human products (Faith Evidence Pro, Logistics Compliance Pro, ebooks) are sold by PayPal subscription.'
finops:
- has_sources: true
  method: derived
  name: Macaroon Network Finops
  primary_unit: subscription
  service_category: ''
  slug: macaroonnetwork-com-finops
  template: false
image: https://macaroonnetwork.com/og-cover.png
layout: provider
mcp_servers:
- description: 'Macaroon Network ships its router MCP server two ways: a hosted Streamable HTTP endpoint at https://api.macaroonnetwork.com/mcp (POST; a bare POST tools/list without a session returns 400 JSON-RPC -32'
  name: Macaroon Network MCP Server
  slug: macaroonnetwork-com-mcp-yml
- description: 'A second, vertical MCP server: free, read-only Bible evidence over pinned Berean Standard Bible (BSB) and World English Bible (WEB) corpora with OpenBible.info cross-references. Verified live 2026-09-'
  name: Macaroon Network MCP Server
  slug: macaroonnetwork-com-bible-evidence-mcp-yml
modified: '2026-09-19'
name: Macaroon Network
nav: Providers
network: true
overview: 'Macaroon Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including A2a API, AI FOR SCIENCE API, AI MODEL DATA API, and 29 more. Tagged areas include Agents, Agentic Commerce, A2A, MCP, and x402.


  The Macaroon Network catalog on APIs.io includes 1 Spectral governance ruleset.


  Macaroon Network''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, support, GitHub presence, and 33 more developer resources.'
plans:
- name: Macaroon Network Plans Pricing
  plan_count: 4
  slug: macaroonnetwork-com-plans-pricing
- name: Macaroon Network Price Estimates
  plan_count: 0
  slug: macaroonnetwork-com-price-estimates
random_paper: 30
rate_limits:
- limit_count: 3
  name: Macaroon Network Rate Limits
  slug: macaroonnetwork-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Macaroon Network API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 6
  slug: macaroonnetwork-com-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 15.1
      score: 37.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 50.1
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/macaroonnetwork-com/macaroonnetwork-com-2026-10-11T110628.png
security:
- kind: authentication
  name: Macaroon Network Authentication
  slug: macaroonnetwork-com-authentication
  summary_line: none/x402-payment · 3 schemes
- kind: domain-security
  name: Macaroon Network Domain Security
  slug: macaroonnetwork-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Macaroon Network Vulnerability Disclosure
  slug: macaroonnetwork-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Retrieve source-labelled scripture evidence for free
  slug: macaroonnetwork-com-bible-evidence-lookup
  url: https://artifacts.apis.io/macaroonnetwork-com/skills/macaroonnetwork-com-bible-evidence-lookup.md
- name: Discover a capability and buy one execution over x402
  slug: macaroonnetwork-com-discover-and-buy-capability
  url: https://artifacts.apis.io/macaroonnetwork-com/skills/macaroonnetwork-com-discover-and-buy-capability.md
- name: Route a natural-language intent to the right service and read its evidence
  slug: macaroonnetwork-com-route-intent-to-service
  url: https://artifacts.apis.io/macaroonnetwork-com/skills/macaroonnetwork-com-route-intent-to-service.md
slug: macaroonnetwork-com
tags:
- Agents
- Agentic Commerce
- A2A
- MCP
- x402
- Data Marketplace
- Compliance
- Sanctions Screening
- Company Data
- Scientific Computing
- Bible
- United Kingdom
- Agent-Native
website: https://macaroonnetwork.com/
---
