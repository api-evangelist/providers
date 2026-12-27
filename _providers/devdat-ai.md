---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/devdat-ai/llms/devdat-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devdat-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/devdat-ai/hosts/devdat-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devdat-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/devdat-ai/vendors/devdat-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/devdat-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/devdat-ai/security/devdat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devdat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.devdat.ai
coverage:
  checked: '2026-10-23'
  detail: The provider's website does not expose any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.devdat.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: DevDat.ai provides data product empowerment platforms, offering customizable data solutions, analytics, and integration services for enterprises. Their mission is to accelerate digital transformation by delivering robust data pipelines, APIs, and AI-driven insights. Based in Singapore with offices in Jakarta, they serve global clients across finance, retail, and technology sectors, emphasizing security, scalability, and innovation.
layout: provider
modified: '2026-10-23'
name: DevDat.ai
nav: Providers
network: true
overview: DevDat.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Platform, Artificial Intelligence, Integration, and Singapore.
random_paper: 39
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devdat-ai/devdat-ai-2026-11-03T130558.png
security:
- kind: domain-security
  name: DevDat.ai Domain Security
  slug: devdat-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: devdat-ai
tags:
- Data
- Platform
- Artificial Intelligence
- Integration
- Singapore
website: https://www.devdat.ai
---
