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
- group: auth
  href: https://artifacts.apis.io/helaina/security/helaina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helaina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myhelaina.com/
- group: company
  title: ''
  type: Blog
  url: https://www.myhelaina.com/blog/list
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myhelaina.com/terms-conditions
- group: operate
  title: ''
  type: ContactUs
  url: https://www.myhelaina.com/partner-up
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helaina/
- group: agent
  href: https://artifacts.apis.io/helaina/llms/helaina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helaina-llms.txt
- group: commercial
  href: https://artifacts.apis.io/helaina/terms/helaina-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helaina-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/helaina/data-license/helaina-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helaina-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Helaina is a precision-fermentation ingredient manufacturer whose product is a physical protein (effera(R) human lactoferrin) sold B2B to supplement formulators, so there is nothing to expose as an API; its entire web presence is an 18-URL Webflow marketing site with no developer, docs, login, or store subdomain resolving in DNS.
  evidence:
  - status: 404
    url: https://www.myhelaina.com/openapi.json
  - status: 404
    url: https://www.myhelaina.com/api
  - status: 404
    url: https://www.myhelaina.com/.well-known/agent-card.json
  - status: 0
    url: https://developer.myhelaina.com/
  - status: 200
    url: https://www.myhelaina.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'Helaina is a New York based biotechnology and nutrition company that uses precision fermentation to produce bio-identical human proteins. Its flagship ingredient, effera(R), is described by the company as the world''s first bio-identical human lactoferrin, designed to match the lactoferrin naturally found in mother''s milk and in the human body rather than being extracted from cow''s milk. Helaina sells effera(R) as a business-to-business ingredient to supplement and nutrition formulators across women''s health, gut health, longevity, hair and skin, active nutrition, and infant and child nutrition, and has announced a partnership with Nestle to advance science-based early-life nutrition. Helaina is an ingredient manufacturer, not a software vendor: it publishes no public API, developer portal, SDK, or machine-readable API specification. The only machine-readable surface it publishes is an llms.txt at its website root, alongside a robots.txt that explicitly allows AI answer
  engines.'
image: https://cdn.prod.website-files.com/68b06b5fe51094ae5260962f/68c880229a68ffee8db183a0_OGD.webp
layout: provider
modified: '2026-08-22'
name: Helaina
nav: Providers
network: true
overview: 'Helaina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Nutrition, Precision Fermentation, and Food Ingredients.


  Helaina''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helaina/helaina-2026-09-02T145714.png
security:
- kind: domain-security
  name: Helaina Domain Security
  slug: helaina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helaina
tags:
- Company
- Biotechnology
- Nutrition
- Precision Fermentation
- Food Ingredients
- Life Sciences
- Consumer Health
website: https://www.myhelaina.com/
---
