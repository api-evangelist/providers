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
    agent_skills: partial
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cuponomia.com.br/blog/feed/
- group: auth
  href: https://artifacts.apis.io/cuponomia/security/cuponomia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuponomia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cuponomia.com.br
- group: company
  title: ''
  type: Blog
  url: https://www.cuponomia.com.br/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.cuponomia.com.br/perguntas-frequentes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cuponomia.com.br/privacidade
- group: start
  title: ''
  type: SignUp
  url: https://www.cuponomia.com.br/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cuponomia
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cuponomia.com.br/termos-uso
- group: agent
  href: https://artifacts.apis.io/cuponomia/llms/cuponomia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuponomia-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cuponomia/terms/cuponomia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuponomia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuponomia/privacy/cuponomia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuponomia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuponomia/eligibility/cuponomia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuponomia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cuponomia/data-license/cuponomia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuponomia-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cuponomia.com.br/.well-known/agent-skills/index.json
coverage:
  checked: '2026-08-13'
  detail: Cuponomia's own page sitemap enumerates all 16 static pages on www.cuponomia.com.br and none is a developer portal, API reference or partner-API page; no api./developers./docs./parceiros. subdomain resolves in DNS, and its GitHub org publishes only a coding-dojo repo.
  evidence:
  - status: 404
    url: https://www.cuponomia.com.br/openapi.json
  - status: 404
    url: https://www.cuponomia.com.br/llms.txt
  - status: 404
    url: https://www.cuponomia.com.br/.well-known/agent-card.json
  - status: 200
    url: https://www.cuponomia.com.br/page-sitemappp.xml
  - status: 200
    url: https://github.com/cuponomia
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Cuponomia is a Brazilian coupons and cashback platform that helps consumers save money on online purchases from more than 2,000 partner retailers. A pioneer in popularizing free discount coupons in Brazil, the company expanded into cashback in 2019 and now operates a website, a browser extension, and mobile apps alongside a Prime membership tier. It is backed by 500 Global. Cuponomia does not currently publish a public developer API, SDK, or OpenAPI definition; this profile captures its public web presence and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cuponomia.png
layout: provider
modified: '2026-10-06'
name: Cuponomia
nav: Providers
network: true
overview: 'Cuponomia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coupons, Cashback, Discounts, and E-Commerce.


  Cuponomia''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.4
  provenance: null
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
screenshot: https://apis.io/screenshots/cuponomia/cuponomia-2026-10-11T184036.png
security:
- kind: domain-security
  name: Cuponomia Domain Security
  slug: cuponomia-domain-security
  summary_line: TLSv1.2 · DMARC
slug: cuponomia
tags:
- Company
- Coupons
- Cashback
- Discounts
- E-Commerce
- Affiliate Marketing
- Deals
- Brazil
- Consumer
website: https://cuponomia.com.br
---
