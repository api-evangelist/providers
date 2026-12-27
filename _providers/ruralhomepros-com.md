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
    consent_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal providing API documentation for well drilling and septic services.
  name: Rural Home Pros API
  slug: rural-home-pros-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ruralhomepros-com/llms/ruralhomepros-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruralhomepros-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ruralhomepros-com/hosts/ruralhomepros-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ruralhomepros-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ruralhomepros-com/vendors/ruralhomepros-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ruralhomepros-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ruralhomepros.com/
- group: auth
  href: https://artifacts.apis.io/ruralhomepros-com/security/ruralhomepros-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruralhomepros-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruralhomepros.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruralhomepros.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://ruralhomepros.com/imprint
coverage:
  checked: '2026-11-24'
  detail: Developer portal at https://dev.ruralhomepros.com/ provides documentation but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://dev.ruralhomepros.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Rural Home Pros connects homeowners with professional well drilling and septic contracting services across the United States. The platform offers a searchable directory of vetted contractors, 24/7 emergency assistance, free estimates, financing options, and ensures members are NGWA certified. It serves both residential and commercial clients seeking reliable water and waste management solutions.
image: https://ruralhomepros.com/assets/wells-us/og.png?v=c0ff943cd160
layout: provider
modified: '2026-11-24'
name: Rural Home Pros
nav: Providers
network: true
overview: 'Rural Home Pros is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Water, Septic, Well Drilling, Home Improvement, and Services.


  Rural Home Pros'' developer surface includes documentation and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rural Home Pros Domain Security
  slug: ruralhomepros-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ruralhomepros-com
tags:
- Water
- Septic
- Well Drilling
- Home Improvement
- Services
website: https://ruralhomepros.com/
---
