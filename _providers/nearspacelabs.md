---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nearspacelabs Agentic Access
  operation_count: 19
  slug: nearspacelabs-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: Provides access to high‑resolution mosaic tiles and survey metadata for Near Space Labs imagery.
  name: Tile Server API
  slug: tile-server-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/nearspacelabs/agentic-access/nearspacelabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nearspacelabs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nearspacelabs/rules/nearspacelabs-rules.yml
  title: ''
  type: Spectral
  url: rules/nearspacelabs-rules.yml
- group: auth
  href: https://artifacts.apis.io/nearspacelabs/authentication/nearspacelabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nearspacelabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/nearspacelabs/errors/nearspacelabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nearspacelabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nearspacelabs/conformance/nearspacelabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nearspacelabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nearspacelabs/llms/nearspacelabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nearspacelabs-llms.txt
- group: other
  href: https://artifacts.apis.io/nearspacelabs/hosts/nearspacelabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nearspacelabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/nearspacelabs/vendors/nearspacelabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nearspacelabs-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nearspacelabs.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nearspacelabs.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.nearspacelabs.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nearspacelabs.net/tile/openapi/tile-server
- group: auth
  href: https://artifacts.apis.io/nearspacelabs/security/nearspacelabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearspacelabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nearspacelabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nearspacelabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nearspacelabs.com/api/tile-server
- group: operate
  title: ''
  type: Support
  url: https://www.nearspacelabs.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nearspacelabs.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.nearspacelabs.com/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.nearspacelabs.com
  - status: 403
    url: https://equityzen.com/company/nearspacelabs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Near Space Labs provides high‑resolution geospatial imagery and data services captured from stratospheric autonomous vehicles. Their platform delivers 7 cm ortho‑imagery at scale for industries such as insurance, utilities, government, forestry, and roofing. The company offers tile‑server APIs, OAuth authentication, and comprehensive documentation for accessing up‑to‑date earth observation data, supporting risk mitigation, planning, and decision‑making across critical infrastructure and environmental monitoring.
image: https://cdn.prod.website-files.com/699b3c4514bfe203a098fbc3/69cbc83ff6fc3993346828b8_opt_meta-alt.jpg
layout: provider
modified: '2026-12-16'
name: Nearspacelabs
nav: Providers
network: true
overview: 'Nearspacelabs is listed with 1 API on the [APIs.io](https://apis.io/) network: Tile Server API. Tagged areas include Geospatial, Earth Observation, Imaging, and Data Services.


  The Nearspacelabs catalog on APIs.io includes 1 Spectral governance ruleset.


  Nearspacelabs'' developer surface includes authentication, documentation, API reference, support, engineering blog, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Nearspacelabs API Rules
  rule_count: 27
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 3
  slug: nearspacelabs-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 30.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Nearspacelabs Authentication
  slug: nearspacelabs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nearspacelabs Domain Security
  slug: nearspacelabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nearspacelabs
tags:
- Geospatial
- Earth Observation
- Imaging
- Data Services
website: https://www.nearspacelabs.com
---
