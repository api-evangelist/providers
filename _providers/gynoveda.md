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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Gynoveda shop platform
  name: Gynoveda Shop API
  slug: gynoveda-shop-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gynoveda/llms/gynoveda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gynoveda-llms.txt
- group: agent
  href: https://artifacts.apis.io/gynoveda/well-known/gynoveda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gynoveda-well-known.yml
- group: other
  href: https://artifacts.apis.io/gynoveda/hosts/gynoveda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gynoveda-hosts.yml
- group: other
  href: https://artifacts.apis.io/gynoveda/vendors/gynoveda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gynoveda-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gynoveda.com/pages/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://gynoveda.com/blogs/news/stop-spending-on-expensive-tests-take-gynoveda-period-test/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gynoveda.com/
- group: auth
  href: https://artifacts.apis.io/gynoveda/security/gynoveda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gynoveda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gynoveda.com
coverage:
  checked: '2026-12-03'
  detail: No machine‑readable API contract found; GraphQL endpoint returns Shopify schema unrelated to Gynoveda.
  evidence:
  - status: 200
    url: https://shop.gynoveda.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gynoveda is an Ayurveda‑based healthtech company founded in 2019 in Mumbai, India. It offers Ayurvedic solutions for women’s health, focusing on fertility, PCOS, menstrual health and menopause. The company runs a network of clinics, an e‑commerce store for Ayurvedic products, and a digital platform providing tests, resources and community support to help couples conceive and manage reproductive health.
image: https://gynoveda.com/_next/static/media/heroMobile.b6d7cf37.webp
layout: provider
modified: '2026-12-02'
name: Gynoveda
nav: Providers
network: true
overview: 'Gynoveda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ayurveda, Fertility, PCOS, Menstrual Health, and Pregnancy Support.


  Gynoveda''s developer surface includes documentation and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 12.1
      score: 3.0
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gynoveda/gynoveda-2026-12-08T213653.png
security:
- kind: domain-security
  name: Gynoveda Domain Security
  slug: gynoveda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gynoveda
tags:
- Ayurveda
- Fertility
- PCOS
- Menstrual Health
- Pregnancy Support
website: https://gynoveda.com
---
