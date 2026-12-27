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
- group: agent
  href: https://artifacts.apis.io/maisonchape-fr/llms/maisonchape-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maisonchape-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/maisonchape-fr/hosts/maisonchape-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maisonchape-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/maisonchape-fr/vendors/maisonchape-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maisonchape-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maisonchape-fr/security/maisonchape-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maisonchape-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maisonchape.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.maisonchape.fr/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.maisonchape.fr/les-vins
- group: operate
  title: ''
  type: Contact
  url: https://www.maisonchape.fr/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maisonchape.fr/protection-des-donnees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maisonchape.fr/cgv
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.maisonchape.fr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Maison CHAPE is a French wine producer based in Occitanie, creating modern, shareable wines from the South‑West and Languedoc regions. Founded in 2024, the company offers eight wine ranges across ten appellations, emphasizing biodiversity, local terroir, and inclusive, alcohol‑free options. Their mission is to craft simple, gourmand wines that bring people together, with a focus on sustainability and regional heritage.
image: https://www.maisonchape.fr/images/header1.jpg
layout: provider
modified: '2026-11-17'
name: Maison CHAPE
nav: Providers
network: true
overview: 'Maison CHAPE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wine, French, Beverages, Sustainable, and Occitanie.


  Maison CHAPE''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 10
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
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.4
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
screenshot: https://apis.io/screenshots/maisonchape-fr/maisonchape-fr-2026-12-08T225828.png
security:
- kind: domain-security
  name: Maison CHAPE Domain Security
  slug: maisonchape-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maisonchape-fr
tags:
- Wine
- French
- Beverages
- Sustainable
- Occitanie
website: https://www.maisonchape.fr/
---
