---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free random name picker API providing endpoints like /api/v1/shuffle, /api/v1/teams, and /api/v1/numbers. No key required for basic usage, rate limited to 60 requests per minute.
  name: NameWheel API
  slug: namewheel-api
- description: 'NameWheel API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NameWheel API
  slug: namewheel-org-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/namewheel-org/plans/namewheel-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namewheel-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/namewheel-org/rules/namewheel-org-rules.yml
  title: ''
  type: Spectral
  url: rules/namewheel-org-rules.yml
- group: design
  href: https://artifacts.apis.io/namewheel-org/json-ld/namewheel-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namewheel-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/namewheel-org/vocabulary/namewheel-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namewheel-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/namewheel-org/data-model/namewheel-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namewheel-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/namewheel-org/conformance/namewheel-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namewheel-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namewheel-org/llms/namewheel-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namewheel-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/namewheel-org/mcp/namewheel-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/namewheel-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/namewheel-org/well-known/namewheel-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namewheel-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/namewheel-org/hosts/namewheel-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namewheel-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/namewheel-org/vendors/namewheel-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namewheel-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namewheel.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namewheel.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://namewheel.org/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://namewheel.org/developers
- group: company
  title: ''
  type: Blog
  url: https://namewheel.org/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://namewheel.org/streaming
- group: auth
  href: https://artifacts.apis.io/namewheel-org/security/namewheel-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namewheel-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namewheel.org/
created: '2026-11-19'
description: NameWheel provides a free, ad‑free random name picker wheel for teachers, streamers, event hosts and anyone needing quick random selections. Users can paste lists, upload CSVs, or use AI‑generated names, then spin a physics‑based wheel that runs entirely in the browser with cryptographic randomness. No signup is required for core features; a optional PRO plan adds branding, weighted entries, and advanced modes. The service emphasizes privacy, keeping user data on‑device unless a user opts to save to a free account.
image: https://namewheel.org/og-image.png?v=2
json_schemas:
- name: GetApiDrawCodeResponse
  property_count: 5
  slug: namewheel-org-get-api-draw-code-response
- name: GetApiV1PickResponse
  property_count: 6
  slug: namewheel-org-get-api-v1-pick-response
- name: PostApiDrawFinishResponse
  property_count: 2
  slug: namewheel-org-post-api-draw-finish-response
- name: PostApiDrawStartRequest
  property_count: 3
  slug: namewheel-org-post-api-draw-start-request
- name: PostApiFreezeRequest
  property_count: 3
  slug: namewheel-org-post-api-freeze-request
- name: PostApiV1NumbersRequest
  property_count: 4
  slug: namewheel-org-post-api-v1-numbers-request
jsonld:
- class_count: 13
  name: Namewheel Org Context
  property_count: 22
  slug: namewheel-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.namewheel.org.
  name: NameWheel MCP Server
  slug: namewheel-org-mcp-yml
modified: '2026-11-19'
name: NameWheel
nav: Providers
network: true
overview: 'NameWheel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, Education, Free, and Privacy.


  The NameWheel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NameWheel''s developer surface includes pricing, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: NameWheel Plans Pricing
  plan_count: 3
  slug: namewheel-org-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: NameWheel API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: namewheel-org-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 32.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NameWheel Domain Security
  slug: namewheel-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: namewheel-org
tags:
- Company
- Tools
- Education
- Free
- Privacy
website: https://namewheel.org/
---
