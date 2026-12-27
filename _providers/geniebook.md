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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/geniebook/security/geniebook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geniebook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geniebook.com
- group: company
  title: ''
  type: About
  url: https://geniebook.com/why_geniebook
- group: commercial
  title: ''
  type: Pricing
  url: https://geniebook.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://app.geniebook.com/
- group: start
  title: ''
  type: Login
  url: https://app.geniebook.com/
- group: company
  title: ''
  type: Blog
  url: https://geniebook.com/blog
- group: operate
  title: ''
  type: Support
  url: https://geniebook.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geniebook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geniebook.com/policies/privacy
- group: commercial
  href: https://artifacts.apis.io/geniebook/terms/geniebook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geniebook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geniebook/privacy/geniebook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geniebook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/geniebook/eligibility/geniebook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/geniebook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/geniebook/ai-preferences/geniebook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/geniebook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/geniebook/data-license/geniebook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/geniebook-data-license.yml
created: '2026-07-17'
description: Geniebook is a Singapore-based educational technology company (Geniebook Pte Ltd, incorporated 2016) offering an AI-powered online learning platform for primary, secondary, and JC students. Its product suite includes GenieSmart (AI-personalised worksheets generated from a library of 300,000+ MOE syllabus-aligned questions, using algorithms co-developed with A*STAR), GenieClass (live and recorded online classes taught by experienced teachers), and GenieAsk (real-time moderated teacher chats for after-school academic support), plus a CAMPUS physical-tutoring offering and PSLE/JC preparation programmes. Geniebook serves more than 220,000 students across Singapore, Vietnam, Malaysia, and Indonesia, and is backed by Lightspeed Venture Partners. It is a consumer (B2C) learning application delivered via web and mobile apps; no public developer API is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geniebook.png
layout: provider
modified: '2026-07-19'
name: Geniebook
nav: Providers
network: true
overview: 'Geniebook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Artificial Intelligence.


  Geniebook''s developer surface includes pricing, signup flow, engineering blog, support, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geniebook/geniebook-2026-07-25T215622.png
security:
- kind: domain-security
  name: Geniebook Domain Security
  slug: geniebook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geniebook
tags:
- Company
- Education
- EdTech
- E-Learning
- Artificial Intelligence
- Tutoring
- Singapore
- Consumer
website: https://geniebook.com
---
