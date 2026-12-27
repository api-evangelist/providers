---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
  href: https://artifacts.apis.io/concirrus/security/concirrus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concirrus-domain-security.yml
- group: design
  href: https://artifacts.apis.io/concirrus/conformance/concirrus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/concirrus-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://concirrus.ai/first-insurtech-ai-governance-certification/
- group: agent
  href: https://artifacts.apis.io/concirrus/llms/concirrus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concirrus-llms.txt
- group: company
  title: ''
  type: Website
  url: https://concirrus.ai/
- group: company
  title: ''
  type: About
  url: https://concirrus.ai/about/
- group: company
  title: ''
  type: Blog
  url: https://concirrus.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://concirrus.ai/feed/
- group: company
  title: ''
  type: Partners
  url: https://concirrus.ai/partner-ecosystem/
- group: other
  title: ''
  type: Customers
  url: https://concirrus.ai/clients/
- group: operate
  title: ''
  type: ContactSales
  url: https://concirrus.ai/book-a-demo/
- group: company
  title: ''
  type: Careers
  url: https://concirrus.ai/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://concirrus.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/concirrus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@InspireByConcirrus
- group: other
  title: ''
  type: Media
  url: https://concirrus.ai/media/
- group: other
  title: ''
  type: Events
  url: https://concirrus.ai/events/
- group: other
  title: ''
  type: Resources
  url: https://concirrus.ai/whitepaper-podcasts-webinars-downloads/
- group: other
  href: https://artifacts.apis.io/concirrus/privacy/concirrus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concirrus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concirrus/compliance/concirrus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/concirrus-compliance.yml
created: '2026-07-25'
description: 'Concirrus Ltd is a London-headquartered insurtech founded in 2012 that builds AI-driven underwriting software for the specialty and commercial insurance market — marine (hull, cargo, P&I), aviation, construction, property, and political violence and terrorism. Its platform (Quest, Marine One, the Underwriting Workbench, Exposure Management, Loss Run Intelligence, and an "Enterprise Model" universal submission-ingestion layer) ingests broker submissions, structures the risk data, scores behavioural risk, and returns rating and exposure decisions to carriers, MGAs and brokers — much of it aimed at the Lloyd''s and London subscription market. Concirrus is a vendor to insurers rather than an insurer itself, so it touches quote and rating rather than bind, issue or FNOL. Its API posture is partner-gated: marketing describes "a modular, API first platform" and "seamless integration with London Market platforms", but as of 2026-07-25 there is no public developer portal, no published
  API reference, no downloadable OpenAPI/Swagger, no Postman collection, and no public GraphQL or webhook catalog. Every developer and docs hostname probed (developer./developers./docs./api. on both concirrus.com and concirrus.ai) does not resolve, and every on-site developer path returns 404. Integration is obtained through a commercial engagement or the partner ecosystem programme, not self-serve signup. No ACORD, AL3, NGDS or ACORD XML reference appears anywhere on the public site. Concirrus does publish a real compliance posture: in August 2025 it announced ISO/IEC 42001 (AI management), ISO/IEC 27001 (information security) and SOC 2 certification, claiming to be the first insurtech to hold all three — though no trust center or downloadable report accompanies the announcement.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Concirrus
nav: Providers
network: true
overview: 'Concirrus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Insurtech, Specialty Insurance, and Marine Insurance.


  Concirrus'' developer surface includes engineering blog, YouTube channel, and 18 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 16.6
      score: 10.9
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concirrus/concirrus-2026-07-25T210222.png
security:
- kind: domain-security
  name: Concirrus Domain Security
  slug: concirrus-domain-security
  summary_line: TLSv1.3
slug: concirrus
tags:
- Insurance
- United Kingdom
- Insurtech
- Specialty Insurance
- Marine Insurance
- Aviation Insurance
- Underwriting
- Risk Data
- London Market
- Lloyd's of London
- Exposure Management
- Artificial Intelligence
website: https://concirrus.ai/
---
