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
- description: DeliveryCircle provides a cloud‑based platform for on‑demand last‑mile logistics, connecting independent drivers with businesses. The public website offers information but no machine‑readable API spec
  name: DeliveryCircle API
  slug: deliverycircle-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/deliverycircle/hosts/deliverycircle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deliverycircle-hosts.yml
- group: other
  href: https://artifacts.apis.io/deliverycircle/vendors/deliverycircle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deliverycircle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deliverycircle.com/terms-and-conditions-client/
- group: start
  title: ''
  type: SignUp
  url: https://www.deliverycircle.com/sign-up/business/?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deliverycircle.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.deliverycircle.com/team/tom-judge
- group: company
  title: ''
  type: Blog
  url: https://blog.deliverycircle.com/our-blog
- group: auth
  href: https://artifacts.apis.io/deliverycircle/security/deliverycircle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deliverycircle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deliverycircle.com/
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL or other contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.deliverycircle.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DeliveryCircle provides a cloud‑based platform for on‑demand last‑mile logistics, connecting independent drivers with businesses that need local delivery, LTL, automotive parts, refrigerated freight and e‑commerce fulfillment. The service offers route optimization, real‑time tracking, driver apps for iOS and Android, and a broker‑licensed transportation network (USDOT 2873393, MC‑963805). DeliveryCircle serves major U.S. metros including Los Angeles, Chicago, Dallas and Miami, delivering to over 300 million residents.
image: https://www.deliverycircle.com/hubfs/tires.webp
layout: provider
modified: '2026-11-30'
name: DeliveryCircle
nav: Providers
network: true
overview: 'DeliveryCircle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Delivery, Software-as-a-Service, and Transportation.


  DeliveryCircle''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DeliveryCircle Domain Security
  slug: deliverycircle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deliverycircle
tags:
- Company
- Logistics
- Delivery
- Software-as-a-Service
- Transportation
website: https://www.deliverycircle.com/
---
