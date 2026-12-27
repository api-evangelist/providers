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
- group: company
  title: ''
  type: Website
  url: https://jala.tech
- group: start
  title: ''
  type: Portal
  url: https://app.jala.tech
- group: start
  title: ''
  type: Login
  url: https://app.jala.tech/jala_web_view
- group: company
  title: ''
  type: Blog
  url: https://jala.tech/blog
- group: operate
  title: ''
  type: Support
  url: https://jala.tech/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jala.tech/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jala.tech/privacy-policy
- group: auth
  href: https://artifacts.apis.io/jala/security/jala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jala-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jala/llms/jala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jala-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jala/terms/jala-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jala-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jala/privacy/jala-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jala-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jala/eligibility/jala-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jala-eligibility.yml
created: '2026-07-17'
description: JALA is an Indonesian aquaculture technology company providing end-to-end solutions for the shrimp farming industry, describing itself as a fully connected system powered by data farmers can trust. It connects farmers, processors, and buyers through the JALA App for real-time pond monitoring and data analytics, the Baruni technology platform, farming supplies (post-larvae, feed, technical assistance), harvest and cold-chain logistics services, and traceable certified supply chains for processors and buyers. Backed by 500 Global, JALA operates a consumer/operator SaaS platform (app.jala.tech) rather than a public developer API program. This profile was surfaced as a portfolio-company lead and enriched by the pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jala.png
layout: provider
modified: '2026-07-19'
name: Jala
nav: Providers
network: true
overview: 'Jala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aquaculture, Agriculture, Shrimp Farming, and Supply Chain.


  Jala''s developer surface includes developer portal, engineering blog, support, and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 15.6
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
screenshot: https://apis.io/screenshots/jala/jala-2026-07-25T223046.png
security:
- kind: domain-security
  name: Jala Domain Security
  slug: jala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jala
tags:
- Company
- Aquaculture
- Agriculture
- Shrimp Farming
- Supply Chain
- Traceability
- Indonesia
- Data Analytics
- IoT
website: https://jala.tech
---
