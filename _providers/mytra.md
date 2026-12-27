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
  href: https://artifacts.apis.io/mytra/security/mytra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mytra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mytra.ai/
- group: company
  title: ''
  type: About
  url: https://mytra.ai/company
- group: company
  title: ''
  type: News
  url: https://mytra.ai/news
- group: company
  title: ''
  type: Careers
  url: https://mytra.ai/careers
- group: other
  title: ''
  type: Patents
  url: https://mytra.ai/patents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mytra.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mytra.ai/privacy
- group: agent
  href: https://artifacts.apis.io/mytra/llms/mytra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mytra-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mytra/terms/mytra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mytra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mytra/privacy/mytra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mytra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mytra/eligibility/mytra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mytra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mytra/data-license/mytra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mytra-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: mytra.ai is a 24-URL Nuxt marketing site whose only sections are news, company, careers, patents and legal; there is no developer page, and api./docs./developer./ mcp.mytra.ai do not resolve in DNS at all, so the robots (bots, cells, operating system) are sold and integrated as installed infrastructure rather than behind a public API.
  evidence:
  - status: 200
    url: https://mytra.ai/sitemap.xml
  - status: 404
    url: https://mytra.ai/.well-known/agent-card.json
  - status: 404
    url: https://mytra.ai/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: 'Mytra, Inc. is a Brisbane, California robotics company founded in 2022 by former Tesla robotics lead Chris Walti, building what it calls software-defined warehousing: a three-part system of low-profile MytraBots that travel in X, Y and Z through a modular steel "cell" matrix up to 80 feet tall, and an AI-driven operating system that plans routes, resolves conflicts and dynamically reconfigures the matrix to store and retrieve anything from cases to full 3,000 lb pallets. The company raised a $120M Series C led by Avenir Growth in January 2026 (roughly $200M total) and sells the system as installed industrial infrastructure to enterprise distribution and food-and-beverage operators. Mytra publishes no developer program, no public API, and no machine-readable API contract.'
image: https://image-cdn.mytra.ai/images/xg8bw7px/production/ff82fd7bd29f5c4aeedee58b8a8bad63321d0201-1920x1080.png
layout: provider
modified: '2026-08-04'
name: Mytra
nav: Providers
network: true
overview: 'Mytra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Supply Chain, and Logistics.


  Mytra''s developer surface includes product news and 12 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mytra/mytra-2026-08-07T184551.png
security:
- kind: domain-security
  name: Mytra Domain Security
  slug: mytra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mytra
tags:
- Company
- Robotics
- Warehouse Automation
- Supply Chain
- Logistics
- Material Handling
- Industrial Automation
- Artificial Intelligence
website: https://mytra.ai/
---
