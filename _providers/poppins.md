---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: auth
  href: https://artifacts.apis.io/poppins/security/poppins-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poppins-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poppins.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://poppins.io/offres
- group: company
  title: ''
  type: Blog
  url: https://poppins.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poppins.io/nos-cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poppins.io/politique-confidentialite
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/poppins-faq/fr
- group: agent
  href: https://artifacts.apis.io/poppins/llms/poppins-llms.txt
  title: Poppins agent/LLM brief (published as /llm.txt)
  type: LLMsTxt
  url: llms/poppins-llms.txt
- group: commercial
  href: https://artifacts.apis.io/poppins/plans/poppins-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poppins-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.app.poppins.io/inscription/
- group: start
  title: ''
  type: Login
  url: https://www.app.poppins.io/login
- group: operate
  title: Le Club Poppins
  type: Community
  url: https://club.poppins.io/
- group: commercial
  href: https://artifacts.apis.io/poppins/terms/poppins-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poppins-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poppins/privacy/poppins-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poppins-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poppins/eligibility/poppins-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poppins-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/poppins/data-license/poppins-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/poppins-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Poppins ships a CE-marked consumer/clinical mobile app and nothing developer-facing — the sitemap's ~200 URLs contain no /developers, /api or /docs path, no api./developer./docs. poppins.io subdomain resolves, and the customer app's own backend is an undocumented private AWS API Gateway stage (le2svivnk3.execute-api.eu-west-3.amazonaws.com/public-paid/*) reached only from the SPA, not a published API.
  evidence:
  - status: 404
    url: https://www.poppins.io/openapi.json
  - status: 404
    url: https://www.poppins.io/llms.txt
  - status: 404
    url: https://www.poppins.io/.well-known/agent-card.json
  - status: 404
    url: https://www.poppins.io/api
  - status: 403
    url: https://mcp.poppins.io/mcp
  - status: 200
    url: https://www.poppins.io/llm.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Poppins is a French digital health company that develops a clinically validated digital therapeutic (DTx) for children aged 7-11 with dyslexia. Classified as a Class I medical device under EU Regulation 2017/745, the mobile application delivers home-based, game-based training sessions of about 20 minutes per day, 3-5 times per week, targeting phonological awareness, reading speed, and visual attention span. Poppins complements in-person speech therapy, supports speech-language pathologists through professional accounts, and partners with insurers. The company was surfaced as a Techstars portfolio company and added to the API Evangelist network. As of this enrichment pass, Poppins publishes a consumer and healthcare-professional web/mobile product but no public developer API, developer portal, or machine-readable API surface. It does publish an agent-facing brief at https://www.poppins.io/llm.txt and a robots.txt that explicitly allow-lists AI crawlers, so the company is deliberately
  addressing agents on the content side while shipping no callable contract on the API side.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/poppins.png
layout: provider
modified: '2026-08-17'
name: Poppins
nav: Providers
network: true
overview: 'Poppins is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Digital Therapeutics, and Medical Devices.


  Poppins'' developer surface includes pricing, engineering blog, support, signup flow, and 12 more developer resources.'
plans:
- name: Poppins Plans Pricing
  plan_count: 3
  slug: poppins-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poppins/poppins-2026-09-02T151742.png
security:
- kind: domain-security
  name: Poppins Domain Security
  slug: poppins-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: poppins
tags:
- Company
- Health
- Digital Health
- Digital Therapeutics
- Medical Devices
- Education
- Dyslexia
- Children
- France
website: https://poppins.io/
---
