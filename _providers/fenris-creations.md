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
  href: https://artifacts.apis.io/fenris-creations/hosts/fenris-creations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fenris-creations-hosts.yml
- group: other
  href: https://artifacts.apis.io/fenris-creations/vendors/fenris-creations-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fenris-creations-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fenris-creations/security/fenris-creations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fenris-creations-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fenris.com/
- group: other
  title: ''
  type: CompanyPage
  url: https://fenris.com/company
- group: other
  title: ''
  type: ProductsPage
  url: https://fenris.com/products
- group: other
  title: ''
  type: CarbonPage
  url: https://fenris.com/carbon
- group: company
  title: ''
  type: CareersPage
  url: https://fenris.com/careers
- group: other
  title: ''
  type: CulturePage
  url: https://fenris.com/culture
- group: company
  title: ''
  type: NewsPage
  url: https://fenris.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fenris.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://fenris.com/cookie-policy
- group: operate
  title: ''
  type: FAQ
  url: https://fenris.com/faq
- group: other
  href: https://artifacts.apis.io/fenris-creations/privacy/fenris-creations-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fenris-creations-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://fenris.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Fenris Creations builds immersive virtual worlds and experiences, offering a platform for creators to design, share, and monetize digital environments. Their technology focuses on high-fidelity graphics, real-time interaction, and cross‑platform accessibility, aiming to make virtual experiences as meaningful and engaging as real life. The company emphasizes community-driven content, robust developer tools, and sustainable carbon‑offset initiatives across its product suite.
image: https://images.ctfassets.net/6fdt5dl491o1/6mOJL7dnf13Ks6iiNrNx4L/a5541c1d6049ef8adccfde98d7f6283f/ccpgames_meta.png
layout: provider
modified: '2026-10-26'
name: Fenris Creations
nav: Providers
network: true
overview: 'Fenris Creations is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Worlds, Immersive Tech, Gaming, and Platform.


  Fenris Creations'' developer surface includes FAQ and 13 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fenris-creations/fenris-creations-2026-11-03T131934.png
security:
- kind: domain-security
  name: Fenris Creations Domain Security
  slug: fenris-creations-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fenris-creations
tags:
- Company
- Virtual Worlds
- Immersive Tech
- Gaming
- Platform
website: https://fenris.com/
---
