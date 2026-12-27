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
  href: https://artifacts.apis.io/good-meat/security/good-meat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-meat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodmeat.co/
- group: company
  title: ''
  type: About
  url: https://www.goodmeat.co/about
- group: operate
  title: ''
  type: Contact
  url: https://www.goodmeat.co/contact
- group: company
  title: ''
  type: Careers
  url: https://www.goodmeat.co/careers
- group: company
  title: ''
  type: Blog
  url: https://www.goodmeat.co/stories
- group: company
  title: ''
  type: Newsroom
  url: https://www.goodmeat.co/newsroom
- group: operate
  title: ''
  type: FAQ
  url: https://www.goodmeat.co/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodmeat.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodmeat.co/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EatJust
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/goodmeat/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.ju.st/
- group: commercial
  href: https://artifacts.apis.io/good-meat/terms/good-meat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/good-meat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/good-meat/privacy/good-meat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/good-meat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/good-meat/eligibility/good-meat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/good-meat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/good-meat/ai-preferences/good-meat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/good-meat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/good-meat/data-license/good-meat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/good-meat-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: GOOD Meat sells cultivated chicken as a physical food product through restaurants and grocers; its entire published surface — enumerated from its own sitemap-us-en.xml.gz — is marketing, stories, news, careers and legal pages, with no developer, docs or API path anywhere, and parent Eat Just's GitHub organization (github.com/EatJust) has zero public repositories.
  evidence:
  - status: 200
    url: https://www.goodmeat.co/
  - status: 404
    url: https://www.goodmeat.co/openapi.json
  - status: 404
    url: https://www.goodmeat.co/graphql
  - status: 404
    url: https://www.goodmeat.co/llms.txt
  - status: 404
    url: https://www.goodmeat.co/.well-known/agent-card.json
  - status: 404
    url: https://www.goodmeat.co/developers
  - status: 404
    url: https://www.ju.st/openapi.json
  - status: 200
    url: https://api.github.com/orgs/eatjust
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'GOOD Meat is the cultivated-meat division of Eat Just, Inc., a San Francisco food technology company. It grows real chicken from animal cells in production bioreactors rather than by raising and slaughtering birds, and it was the first company in the world cleared to sell cultivated meat to consumers — approved in Singapore in December 2020, then cleared by the U.S. FDA in March 2023 and granted USDA label approval and grant of inspection in June 2023. Its products have been served at 1880 and Huber''s Butchery in Singapore and at José Andrés'' China Chilcano in Washington, D.C., and in May 2024 it became the first cultivated meat sold at retail. GOOD Meat is a consumer packaged-food and foodservice brand: it sells meat, not software. It operates no developer program, publishes no API, SDK, webhook or machine-readable specification, and its parent''s GitHub organization carries no public repositories.'
image: https://assets.goodmeat.co/cdn/f/168369/1920x1080/ce40305d2e/gm_logo4.png
layout: provider
modified: '2026-08-22'
name: GOOD Meat
nav: Providers
network: true
overview: 'GOOD Meat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Cultivated Meat, AgTech, and Consumer Packaged Goods.


  GOOD Meat''s developer surface includes engineering blog, FAQ, and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/good-meat/good-meat-2026-09-02T145620.png
security:
- kind: domain-security
  name: GOOD Meat Domain Security
  slug: good-meat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: good-meat
tags:
- Company
- Food and Beverage
- Cultivated Meat
- AgTech
- Consumer Packaged Goods
- Biotechnology
- Food Technology
- Sustainability
website: https://www.goodmeat.co/
---
