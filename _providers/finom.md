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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://finom.co
- group: commercial
  title: ''
  type: Pricing
  url: https://finom.co/de-de/pricing
- group: company
  title: ''
  type: Blog
  url: https://finom.co/de-de/blog
- group: operate
  title: ''
  type: Support
  url: https://help.finom.co/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.finom.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finom.co/
- group: design
  href: https://artifacts.apis.io/finom/lifecycle/finom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finom-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/finom/llms/finom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finom-llms.txt
- group: agent
  href: https://artifacts.apis.io/finom/well-known/finom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/finom/well-known/finom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finom-security.txt
- group: auth
  title: ''
  type: Security
  url: https://finom.co/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/finom/security/finom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finom/security/finom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finom-domain-security.yml
created: '2026-07-17'
description: Finom is a European fintech headquartered in Amsterdam that provides business banking, invoicing, and financial management for entrepreneurs, freelancers, and SMEs. Operating as a licensed Electronic Money Institution (EMI) supervised by De Nederlandsche Bank (DNB), Finom offers multi-currency business accounts, 24/7 SEPA Instant and SWIFT payments, direct debits, Visa Business physical and virtual cards with up to 3% cashback, compliant e-invoicing (ZUGFeRD, XRechnung), and integrations with accounting platforms such as DATEV, Lexware, sevDesk, Xero, and QuickBooks. It serves Germany, France, Italy, Spain, and the Netherlands with region-specific tooling. Finom does not currently publish a public developer API program; this profile captures its public discovery, security, and operational surface (llms.txt, security.txt / Intigriti VDP, domain security, status page).
image: https://finom.co/preview/index_en.png
layout: provider
modified: '2026-07-19'
name: Finom
nav: Providers
network: true
overview: 'Finom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Business Banking, Payments, and Invoicing.


  Finom''s developer surface includes pricing, engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finom/finom-2026-07-25T214540.png
security:
- kind: domain-security
  name: Finom Domain Security
  slug: finom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Finom Vulnerability Disclosure
  slug: finom-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: finom
tags:
- Company
- Fintech
- Business Banking
- Payments
- Invoicing
- Accounting
- SEPA
- Small Business
- Europe
- Financial Management
website: https://finom.co
---
