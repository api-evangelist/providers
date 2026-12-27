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
  type: Blog
  url: https://www.cambly.com/press
- group: company
  title: ''
  type: Website
  url: https://www.cambly.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cambly
- group: operate
  title: ''
  type: Support
  url: https://www.cambly.com/en/support
- group: start
  title: ''
  type: SignUp
  url: https://www.cambly.com/onboarding
- group: start
  title: ''
  type: Login
  url: https://www.cambly.com/student/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cambly.com/legal/user_agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cambly.com/legal/privacy_policy
- group: auth
  href: https://artifacts.apis.io/cambly/security/cambly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cambly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cambly/terms/cambly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cambly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cambly/privacy/cambly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cambly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cambly/eligibility/cambly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cambly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cambly/ai-preferences/cambly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cambly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cambly/data-license/cambly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cambly-data-license.yml
created: '2026-07-17'
description: Cambly is an online English-language learning platform, founded in 2012 and based in San Francisco, that connects English learners in more than 190 countries with native-speaking tutors over on-demand video chat. Its consumer products include Cambly (adult learners), Cambly Kids (ages 4-15), Cambly Pro, and Cambly for Organizations/Business. Backed by Bessemer Venture Partners, GV, and Y Combinator, the company operates a marketplace connecting students and tutors with weekly payouts. Cambly does not currently publish a public developer API or developer portal; this API Evangelist profile captures its public company surface, GitHub organization, and domain-security posture.
image: https://www.cambly.com/static/images/cambly-favicon.png
layout: provider
modified: '2026-10-06'
name: Cambly
nav: Providers
network: true
overview: 'Cambly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Language Learning, and EdTech.


  Cambly''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cambly/cambly-2026-07-25T204255.png
security:
- kind: domain-security
  name: Cambly Domain Security
  slug: cambly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cambly
tags:
- Company
- Consumer
- Education
- Language Learning
- EdTech
- Tutoring
- Video
- Marketplace
website: https://www.cambly.com
---
