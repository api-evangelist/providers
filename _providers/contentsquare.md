---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Contentsquare Agentic Access
  operation_count: 10
  slug: contentsquare-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: REST API for exporting Contentsquare metrics and raw analytics data. Authentication uses OAuth 2.0 client_credentials flow against https://api.contentsquare.com/v1/oauth/token, which returns a JWT acc
  name: Contentsquare Data Export API
  slug: data-export-api
- description: REST API for sending enrichment data batches into Contentsquare, enabling teams to merge first-party data with captured session data. Uses the same OAuth 2.0 client credentials authentication and dyna
  name: Contentsquare Enrichment API
  slug: enrichment-api
- baseURL: https://api.eu-west-1.production.contentsquare.com
  baseurl_source: declared
  description: The Authentication API from Contentsquare — 1 operation(s) for authentication.
  name: Contentsquare Authentication API
  phrasing_intents:
  - id: postV1OauthToken
    intent: Get an access token for data export
    question: How do I get a bearer token to call the Contentsquare data export API?
  phrasing_ops: 1
  slug: contentsquare-authentication-api
- baseURL: https://api.eu-west-1.production.contentsquare.com
  baseurl_source: declared
  description: The Exports API from Contentsquare — 2 operation(s) for exports.
  name: Contentsquare Exports API
  phrasing_intents:
  - id: getV1Exports
    intent: List export jobs
    question: Which export jobs have I created?
  - id: postV1Exports
    intent: Create an export job
    question: How do I export pageview or session data to a file?
  - id: getV1ExportsByJobId
    intent: Get a single export job
    question: What's the status of one export job?
  phrasing_ops: 3
  slug: contentsquare-exports-api
- baseURL: https://api.eu-west-1.production.contentsquare.com
  baseurl_source: declared
  description: The Fields API from Contentsquare — 3 operation(s) for fields.
  name: Contentsquare Fields API
  phrasing_intents:
  - id: getV1ExportableFields
    intent: List fields available for export
    question: Which fields can I include in a pageview or session export?
  - id: getV1CustomVars
    intent: List custom variables in the project
    question: What custom variables are defined in my project?
  - id: getV1DynamicVarKeys
    intent: List dynamic variable keys captured in a window
    question: Which dynamic variables were captured in a given time window?
  phrasing_ops: 3
  slug: contentsquare-fields-api
- baseURL: https://api.eu-west-1.production.contentsquare.com
  baseurl_source: declared
  description: The Runs API from Contentsquare — 3 operation(s) for runs.
  name: Contentsquare Runs API
  phrasing_intents:
  - id: getV1ExportsSuccessfulRuns
    intent: List successful export job runs
    question: Which export jobs finished successfully across all my jobs?
  - id: getV1ExportsByJobIdRuns
    intent: List runs of one export job
    question: What runs were attempted for a specific export job?
  - id: getV1ExportsByJobIdRunsByRunId
    intent: Get one export job run
    question: Where do I download the files from a specific export run?
  phrasing_ops: 3
  slug: contentsquare-runs-api
artifact_total: 18
collections:
- collection_type: open
  name: Contentsquare Data Export Authentication API
  slug: open-contentsquare-authentication-api
- collection_type: open
  name: Contentsquare Data Export Authentication Exports API
  slug: open-contentsquare-exports-api
- collection_type: open
  name: Contentsquare Data Export Authentication Fields API
  slug: open-contentsquare-fields-api
- collection_type: open
  name: Contentsquare Data Export Authentication Runs API
  slug: open-contentsquare-runs-api
- collection_type: open
  name: Contentsquare Data Export API
  slug: open-contentsquare
common:
- group: company
  title: ''
  type: Blog
  url: https://contentsquare.com/blog/
- group: agent
  href: https://artifacts.apis.io/contentsquare/agentic-access/contentsquare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contentsquare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contentsquare/security/contentsquare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contentsquare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contentsquare/security/contentsquare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contentsquare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contentsquare/security/contentsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentsquare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contentsquare/authentication/contentsquare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contentsquare-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contentsquare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contentsquare
- group: company
  title: ''
  type: Website
  url: https://contentsquare.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.contentsquare.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://contentsquare.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://contentsquare.com/request-demo/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.contentsquare.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contentsquare/agents
created: '2026-05-11'
description: Contentsquare is a digital experience analytics platform that captures every user interaction on web and mobile properties to surface friction points, conversion blockers, and behavioral insights via session replay, heatmaps, journey analysis, and zone-based analytics. The platform helps product, marketing, and UX teams optimize digital experiences with AI-driven recommendations. Contentsquare offers Data Export and Enrichment REST APIs authenticated via OAuth 2.0 client credentials with dynamic regional base URLs returned at authentication time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contentsquare.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.contentsquare.com over HTTP.
  name: Contentsquare MCP Server
  slug: contentsquare
modified: '2026-10-06'
name: Contentsquare
nav: Providers
network: true
overview: 'Contentsquare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Exports API, Fields API, and 3 more. Tagged areas include Digital Experience Analytics, Product Analytics, Session Replay, Heatmaps, and Customer Experience.


  The Contentsquare catalog on APIs.io includes 1 Spectral governance ruleset.


  Contentsquare''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 9 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Contentsquare API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: contentsquare-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 53.0
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contentsquare/contentsquare-2026-06-20T175028.png
security:
- kind: authentication
  name: Contentsquare Authentication
  slug: contentsquare-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Contentsquare Domain Security
  slug: contentsquare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Contentsquare Vulnerability Disclosure
  slug: contentsquare-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Contentsquare Trust Center
  slug: contentsquare-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
slug: contentsquare
tags:
- Digital Experience Analytics
- Product Analytics
- Session Replay
- Heatmaps
- Customer Experience
- Conversion Optimization
- User Behavior
website: https://contentsquare.com
---
