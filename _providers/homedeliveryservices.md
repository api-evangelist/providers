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
  href: https://artifacts.apis.io/homedeliveryservices/hosts/homedeliveryservices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homedeliveryservices-hosts.yml
- group: other
  href: https://artifacts.apis.io/homedeliveryservices/vendors/homedeliveryservices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homedeliveryservices-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://intelcom.ca/en/media/
- group: auth
  href: https://artifacts.apis.io/homedeliveryservices/security/homedeliveryservices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homedeliveryservices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intelcom.ca/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intelcom.ca/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intelcom.ca/en/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://intelcom.ca/en/about/blog
- group: operate
  title: ''
  type: Support
  url: https://intelcom.ca/en/support
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented developer portal.
  evidence:
  - status: 404
    url: https://developers.intelcomexpress.com/openapi.json
  - status: 404
    url: https://developers.intelcomexpress.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Intelcom is a last‑kilometre logistics company delivering packages across Canada, Australia and the Netherlands. Founded in 1986, it operates a technology platform that optimizes routes for independent delivery partners, serving retailers and 3PLs. Intelcom employs over 3,600 staff, runs 110 stations in Canada and reaches 98% of Canadian addresses, offering fast, reliable e‑commerce deliveries.
image: https://intelcom.ca/uploads/2_Illustrations/tracking/desktop/06_OnTheWay_16x9_Intelcom_2024.png
layout: provider
modified: '2026-12-03'
name: Intelcom
nav: Providers
network: true
overview: 'Intelcom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, Logistics, Last Mile Delivery, E-Commerce, and Shipping Services.


  Intelcom''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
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
screenshot: https://apis.io/screenshots/homedeliveryservices/homedeliveryservices-2026-12-08T214900.png
security:
- kind: domain-security
  name: Intelcom Domain Security
  slug: homedeliveryservices-domain-security
  summary_line: TLSv1.3 · DMARC
slug: homedeliveryservices
tags:
- Delivery
- Logistics
- Last Mile Delivery
- E-Commerce
- Shipping Services
- 3PL
- Returns
- Technology Platform
website: https://intelcom.ca/en/
---
