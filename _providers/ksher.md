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
api_count: 1
apis:
- description: Payment API offering QR, POS, online, and cross‑border transactions as described on the developer portal.
  name: Ksher Payment API
  slug: ksher-payment-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ksher/llms/ksher-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ksher-llms.txt
- group: agent
  href: https://artifacts.apis.io/ksher/well-known/ksher-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ksher-well-known.yml
- group: other
  href: https://artifacts.apis.io/ksher/hosts/ksher-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ksher-hosts.yml
- group: other
  href: https://artifacts.apis.io/ksher/vendors/ksher-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ksher-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ksherthailand.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ksherthailand.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ksherthailand.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.ksherthailand.com/blog
- group: auth
  href: https://artifacts.apis.io/ksher/security/ksher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ksher-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ksherthailand.com
coverage:
  checked: '2026-12-05'
  detail: Developer portal lists API documentation but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.ksherthailand.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Ksher is a leading payment system provider based in Thailand, offering merchants a wide range of payment solutions including credit card, PromptPay, e‑wallets, and cross‑border fund transfers. Their platform supports online, QR, POS, and automated machine payments, catering to local businesses and international trade. Ksher provides developer resources, APIs, and comprehensive documentation to integrate payment services into e‑commerce sites and mobile apps.
image: https://static.wixstatic.com/media/9fa129_94ae7c3900aa46159ba2f364b48349c3%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/9fa129_94ae7c3900aa46159ba2f364b48349c3%7Emv2.jpg
layout: provider
modified: '2026-12-05'
name: Ksher
nav: Providers
network: true
overview: 'Ksher is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Thailand, and E-Commerce.


  Ksher''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ksher/ksher-2026-12-08T223534.png
security:
- kind: domain-security
  name: Ksher Domain Security
  slug: ksher-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ksher
tags:
- Payments
- Fintech
- Thailand
- E-Commerce
website: https://www.ksherthailand.com
---
