---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/shootempire-com/plans/shootempire-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shootempire-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/shootempire-com/security/shootempire-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shootempire-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/shootempire-com/llms/shootempire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shootempire-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shootempire-com/hosts/shootempire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shootempire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shootempire-com/vendors/shootempire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shootempire-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shootempire.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shootempire.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shootempire.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.shootempire.com/blog
- group: auth
  href: https://artifacts.apis.io/shootempire-com/security/shootempire-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shootempire-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shootempire-com/security/shootempire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shootempire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shootempire.com/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://shootempire.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShootEmpire is a Dubai‑based platform that connects clients with vetted professional photographers and videographers across the United Arab Emirates. The service offers transparent pricing, fast booking, and a range of shoot types, from corporate events to personal portraits. Clients can browse portfolios, compare rates, and schedule sessions online, ensuring high‑quality visual content for marketing, media, and personal use.
image: https://www.shootempire.com/img/shootempire.png
layout: provider
modified: '2026-11-24'
name: ShootEmpire
nav: Providers
network: true
overview: 'ShootEmpire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Photography, Marketplace, United Arab Emirates, Booking, and Visual Content.


  ShootEmpire''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: ShootEmpire Plans Pricing
  plan_count: 61
  slug: shootempire-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShootEmpire Domain Security
  slug: shootempire-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: ShootEmpire Vulnerability Disclosure
  slug: shootempire-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: shootempire-com
tags:
- Photography
- Marketplace
- United Arab Emirates
- Booking
- Visual Content
website: https://shootempire.com/
---
