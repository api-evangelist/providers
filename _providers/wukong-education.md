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
  href: https://artifacts.apis.io/wukong-education/security/wukong-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wukong-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wukongsch.com/en
- group: start
  title: ''
  type: Login
  url: https://student.wukongsch.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.wukongsch.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.wukongsch.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wukongsch.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wukongsch.com/policy/
- group: agent
  href: https://artifacts.apis.io/wukong-education/llms/wukong-education-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wukong-education-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wukong-education/terms/wukong-education-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wukong-education-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wukong-education/privacy/wukong-education-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wukong-education-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wukong-education/eligibility/wukong-education-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wukong-education-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wukong-education/ai-preferences/wukong-education-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wukong-education-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wukong-education/data-license/wukong-education-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wukong-education-data-license.yml
created: '2026-07-17'
description: WuKong Education is an online education company headquartered in Auckland, New Zealand that delivers live online classes in Chinese language, math, and English ELA for kids, taught by certified teachers to students across more than 100 countries and regions. Surfaced in the API Evangelist network as a portfolio company of Bessemer Venture Partners, it is a consumer edtech business with a student classroom portal but no public developer portal or documented APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wukong-education.png
layout: provider
modified: '2026-07-21'
name: Wukong Education
nav: Providers
network: true
overview: 'Wukong Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, EdTech, and E-Learning.


  Wukong Education''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wukong-education/wukong-education-2026-10-11T194804.png
security:
- kind: domain-security
  name: Wukong Education Domain Security
  slug: wukong-education-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wukong-education
tags:
- Company
- Consumer
- Education
- EdTech
- E-Learning
- Language Learning
- Tutoring
website: https://www.wukongsch.com/en
---
