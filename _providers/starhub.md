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
  href: https://artifacts.apis.io/starhub/hosts/starhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/starhub/vendors/starhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/starhub-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starhub.com/personal/promotions/amazon-prime/terms-and-conditions.html
- group: operate
  title: ''
  type: Support
  url: https://www.starhub.com/business/support/article.html?id=rcOE78ZuGl81GAninBFCs9
- group: auth
  href: https://artifacts.apis.io/starhub/security/starhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.starhub.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.starhub.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Starhub is a Singapore‑based telecommunications provider offering mobile, broadband, TV and digital services. It delivers a range of consumer and business plans, including 5G mobile, ultra‑fast fibre broadband, and TV bundles, alongside value‑added services such as eSIM, device trade‑in, and cloud solutions. The company emphasizes network reliability, customer support, and innovative digital experiences across its personal, business, and enterprise segments.
layout: provider
modified: '2026-12-18'
name: Starhub
nav: Providers
network: true
overview: 'Starhub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Singapore, Mobile, and Broadband.


  Starhub''s developer surface includes support and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 7.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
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
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Starhub Domain Security
  slug: starhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starhub
tags:
- Company
- Telecommunications
- Singapore
- Mobile
- Broadband
website: https://www.starhub.com
---
