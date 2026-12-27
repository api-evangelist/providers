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
  url: https://strategic-blue.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.strategic-blue.com/#/login
- group: start
  title: ''
  type: SignUp
  url: https://portal.strategic-blue.com/#/sign-up
- group: company
  title: ''
  type: Blog
  url: https://strategic-blue.com/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strategic-blue.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strategic-blue.com/site-terms-of-use
- group: agent
  href: https://artifacts.apis.io/strategic-blue/llms/strategic-blue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strategic-blue-llms.txt
- group: auth
  href: https://artifacts.apis.io/strategic-blue/security/strategic-blue-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/strategic-blue-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strategic-blue/security/strategic-blue-trust-center.yml
  title: ''
  type: Compliance
  url: security/strategic-blue-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strategic-blue/security/strategic-blue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strategic-blue-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/strategic-blue/well-known/strategic-blue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strategic-blue-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/strategic-blue/terms/strategic-blue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/strategic-blue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/strategic-blue/privacy/strategic-blue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strategic-blue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strategic-blue/compliance/strategic-blue-compliance.yml
  title: ''
  type: Attestations
  url: compliance/strategic-blue-compliance.yml
- group: other
  href: https://artifacts.apis.io/strategic-blue/eligibility/strategic-blue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/strategic-blue-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/strategic-blue/data-license/strategic-blue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/strategic-blue-data-license.yml
created: '2026-07-17'
description: Strategic Blue is a UK-headquartered cloud FinOps company founded in 2010 by Dr James Mitchell, a former commodities trader. It specialises in AWS rate optimization through commitment management, delivering Reserved Instance and Savings Plan savings of up to 40-45% without lock-in, forecasting burden, or technical compromise. Strategic Blue treats cloud like a commodity, applying price-risk-management techniques from financial markets to optimize AWS discounts. Its Automate service serves commercial enterprises while Accelerate serves the UK public sector. The company operates on a least-privilege model, accessing only cost and usage metadata and never customer cloud environments. It is ISO 27001, ISO 9001, and ISO 14001 certified, CSA STAR and Cyber Essentials registered, and an AWS Advanced and Google Cloud Premier partner.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strategic-blue.png
layout: provider
modified: '2026-07-21'
name: Strategic Blue
nav: Providers
network: true
overview: 'Strategic Blue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, FinOps, Cloud Cost Management, Amazon Web Services, and Rate Optimization.


  Strategic Blue''s developer surface includes developer portal, signup flow, engineering blog, and 13 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strategic-blue/strategic-blue-2026-09-02T160950.png
security:
- kind: domain-security
  name: Strategic Blue Domain Security
  slug: strategic-blue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Strategic Blue Trust Center
  slug: strategic-blue-trust-center
  summary_line: ISO 27001:2022, ISO 9001:2015, ISO 14001:2015, CSA STAR, Cyber Essentials, HIPAA (Business Associate Agreements available)
slug: strategic-blue
tags:
- Company
- FinOps
- Cloud Cost Management
- Amazon Web Services
- Rate Optimization
- Cloud
- Reserved Instances
- Savings Plans
website: https://strategic-blue.com/
---
