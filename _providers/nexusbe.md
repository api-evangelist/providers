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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/nexusbe/hosts/nexusbe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexusbe-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexusbe.com/policy/privacy
- group: auth
  href: https://artifacts.apis.io/nexusbe/security/nexusbe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexusbe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexusbe.com
- group: company
  title: ''
  type: About
  url: https://nexusbe.com/company/about
- group: other
  title: ''
  type: Technology
  url: https://nexusbe.com/technology
- group: other
  title: ''
  type: Products
  url: https://nexusbe.com/business
- group: operate
  title: ''
  type: Support
  url: https://nexusbe.com/support
- group: operate
  title: ''
  type: Contact
  url: https://nexusbe.com/support/contact
- group: company
  title: ''
  type: News
  url: https://nexusbe.com/support/news
- group: company
  title: ''
  type: Careers
  url: https://nexusbe.com/careers
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered at the provider's API host.
  evidence:
  - status: 0
    url: https://api.nexusbe.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: NexusBe is a Korean venture‑backed company founded in 2015 that develops advanced Atomic Layer Deposition (ALD) equipment for semiconductor, display and solar‑energy applications. Leveraging proprietary gas‑injector and time‑space‑division technologies, NexusBe offers high‑precision, high‑throughput ALD solutions such as R2R, powder and mixed‑ALD systems, serving customers in automotive, electronics and renewable‑energy sectors.
image: https://nexusbe.com/user/meta_logo.jpg?dummy=1797492184
layout: provider
modified: '2026-12-17'
name: NexusBe
nav: Providers
network: true
overview: 'NexusBe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Equipment, ALD, and Venture.


  NexusBe''s developer surface includes support, product news, and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 7.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NexusBe Domain Security
  slug: nexusbe-domain-security
  summary_line: TLSv1.3
slug: nexusbe
tags:
- Company
- Semiconductors
- Equipment
- ALD
- Venture
website: https://nexusbe.com
---
