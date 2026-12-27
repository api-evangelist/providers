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
  href: https://artifacts.apis.io/mobilna-faktura-pl/hosts/mobilna-faktura-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mobilna-faktura-pl-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://mobilna-faktura.pl/panel/login
- group: auth
  href: https://artifacts.apis.io/mobilna-faktura-pl/security/mobilna-faktura-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobilna-faktura-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobilna-faktura.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://mobilna-faktura.pl/api
- group: docs
  title: ''
  type: APIReference
  url: https://mobilna-faktura.pl/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mobilna-faktura.pl/pomoc/webapi-rest/
- group: operate
  title: ''
  type: Support
  url: https://mobilna-faktura.pl/pomoc/
- group: company
  title: ''
  type: Blog
  url: https://mobilna-faktura.pl/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mobilna-faktura.pl/regulamin/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mobilna-faktura.pl/polityka-prywatnosci/
- group: commercial
  title: ''
  type: Pricing
  url: https://mobilna-faktura.pl/cennik
coverage:
  checked: '2026-11-18'
  detail: API reference page redirects to a HTML page with no machine‑readable spec.
  evidence:
  - status: 301
    url: https://mobilna-faktura.pl/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Mobilna Faktura is a modern online invoicing application integrated with the Polish KSeF (National e-Invoicing System). It offers free invoicing for up to three invoices per month, with paid plans for businesses and accounting firms. Features include multi‑client management, tax calculations, payroll, inventory, CRM, and API access for developers. The service targets freelancers, small businesses, and accounting offices seeking cloud‑based billing and compliance with KSeF regulations.
image: https://mobilna-faktura.pl/screenshots/01-dashboard.png
layout: provider
modified: '2026-11-18'
name: Mobilna Faktura
nav: Providers
network: true
overview: 'Mobilna Faktura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, KSeF, Accounting, Software-as-a-Service, and Poland.


  Mobilna Faktura''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 6 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mobilna Faktura Domain Security
  slug: mobilna-faktura-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mobilna-faktura-pl
tags:
- Invoicing
- KSeF
- Accounting
- Software-as-a-Service
- Poland
website: https://mobilna-faktura.pl/
---
