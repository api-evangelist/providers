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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Viatsy provides a travel booking API documented on its developer portal, but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract was found.
  name: Viatsy API
  slug: viatsy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/viatsy-com/llms/viatsy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viatsy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/viatsy-com/well-known/viatsy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viatsy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/viatsy-com/hosts/viatsy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viatsy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/viatsy-com/vendors/viatsy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viatsy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viatsy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viatsy.com/privacy
- group: start
  title: ''
  type: Login
  url: https://viatsy.com/login
- group: company
  title: ''
  type: Blog
  url: https://viatsy.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.viatsy.com/
- group: auth
  href: https://artifacts.apis.io/viatsy-com/security/viatsy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viatsy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viatsy.com/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract could be located on the provider's documented hosts.
  evidence:
  - status: 200
    url: https://dev.viatsy.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Viatsy Travel offers organized group trips to Japan, China, South Korea, Taiwan and Hong Kong. They provide private itineraries for small groups (up to 14), local guides, and WhatsApp support, focusing on immersive cultural experiences across Asia.
image: https://viatsy.com/cdn-cgi/imagedelivery/Qc79KHUDkHG4NZ3oOUOfFA/68501641-b6bb-4f78-031a-6a84c24c5d00/hero
layout: provider
modified: '2026-11-28'
name: Viatsy Travel
nav: Providers
network: true
overview: 'Viatsy Travel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Tours, Asia, and Group Trips.


  Viatsy Travel''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viatsy Travel Domain Security
  slug: viatsy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: viatsy-com
tags:
- Company
- Travel
- Tours
- Asia
- Group Trips
website: https://viatsy.com/
---
