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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: ''
  type: Product
  url: https://getpoppy.app/
- group: start
  title: ''
  type: SignUp
  url: https://downloadpoppy.com
- group: auth
  href: https://artifacts.apis.io/second-nature/security/second-nature-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/second-nature-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secondnature.io
- group: company
  title: ''
  type: Blog
  url: https://www.secondnature.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.secondnature.io/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.secondnature.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.secondnature.io/terms
- group: agent
  href: https://artifacts.apis.io/second-nature/llms/second-nature-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/second-nature-llms.txt
- group: commercial
  href: https://artifacts.apis.io/second-nature/terms/second-nature-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/second-nature-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/second-nature/privacy/second-nature-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/second-nature-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/second-nature/eligibility/second-nature-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/second-nature-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/second-nature/data-license/second-nature-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/second-nature-data-license.yml
created: '2026-07-17'
description: Second Nature is a UK-based digital weight-loss programme that combines NHS-trusted, CQC-regulated clinical care with dietitian-led coaching and behaviour-change support. The service pairs weight-loss medication (including Wegovy, Mounjaro, oral semaglutide and Orlistat programmes) with personalised medication reviews, a mobile app for tracking, and a science-based content library of guides and member stories. It operates as a registered pharmacy, supports NHS referrals and partnerships, and was surfaced as a portfolio company of 500 Global and Speedinvest. As of this enrichment pass Second Nature publishes a consumer marketing site and an llms.txt discovery file but exposes no public developer portal, API reference, SDKs, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/second-nature.png
layout: provider
modified: '2026-07-21'
name: Second Nature
nav: Providers
network: true
overview: 'Second Nature is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Weight Loss, Digital Health, and Healthcare.


  Second Nature''s developer surface includes signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/second-nature/second-nature-2026-09-02T154658.png
security:
- kind: domain-security
  name: Second Nature Domain Security
  slug: second-nature-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: second-nature
tags:
- Company
- Health
- Weight Loss
- Digital Health
- Healthcare
- Wellness
- Consumer
website: https://secondnature.io
---
