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
  href: https://artifacts.apis.io/quik/hosts/quik-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quik-hosts.yml
- group: other
  href: https://artifacts.apis.io/quik/vendors/quik-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quik-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quik/security/quik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quikpago.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quikpago.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quikpago.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://quikpago.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/quikpago
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/quikpago/
coverage:
  checked: '2026-12-23'
  detail: quikpago.com is an Angular consumer wallet-and-delivery web app whose rendered pages (home, privacy policy, terms, FAQ) and route table carry no developer, API or integration section, and its only backend calls go to private Firebase/Cloud Run services used by its own apps.
  evidence:
  - status: 200
    url: https://quikpago.com
  - status: 200
    url: https://quikpago.com/terminos
  - status: 200
    url: https://quikpago.com/privacy-policy
  - status: 200
    url: https://quikpago.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'QUIK (QUIK PAGO C.A., Maracaibo, Venezuela; privacy policy issued by QUIK GROUP ONE LLC) is a consumer payments and delivery app: a QUIK wallet with top-ups, scan-to-pay at affiliated merchants, ordering from local stores and restaurants with delivery, coupons and referrals, delivered through a web app at quikpago.com and iOS/Android apps. It is backed by Y Combinator. QUIK publishes no public developer program, API documentation or machine-readable API contract; its backend is private to its own apps.'
image: https://quikpago.com/assets/manifest/apple-touch-icon-180x180.png
layout: provider
modified: '2026-12-23'
name: QUIK
nav: Providers
network: true
overview: QUIK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Digital Wallet, Delivery, and Venezuela.
random_paper: 2
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.25
      facet: regulatory
      mean: 19.5
      score: 11.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QUIK Domain Security
  slug: quik-domain-security
  summary_line: TLSv1.3 · HSTS
slug: quik
tags:
- Company
- Payments
- Digital Wallet
- Delivery
- Venezuela
- Consumer
- Mobile App
website: https://quikpago.com
---
