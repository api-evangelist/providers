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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/tynker/security/tynker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tynker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tynker.com
- group: agent
  href: https://artifacts.apis.io/tynker/llms/tynker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tynker-llms.txt
- group: agent
  href: https://artifacts.apis.io/tynker/well-known/tynker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tynker-well-known.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tynker.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.tynker.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tynker.com/parents/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tynker.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tynker.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.tynker.com/signup
- group: commercial
  href: https://artifacts.apis.io/tynker/terms/tynker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tynker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tynker/privacy/tynker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tynker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tynker/eligibility/tynker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tynker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tynker/ai-preferences/tynker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tynker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tynker/data-license/tynker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tynker-data-license.yml
created: '2026-07-17'
description: Tynker is a coding platform for kids and teens ages 5-18 that makes it fun to learn programming through game-based, interactive courses, with students starting in visual block-based coding and progressing to real-world languages like Python and JavaScript. The platform powers the creativity of over 100 million students and serves thousands of schools and educators worldwide, spanning home plans for parents, K-12 school curriculum, Hour of Code activities, and Minecraft modding. Tynker is a 500 Global and Felicis portfolio company, now part of CodeHS, and publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tynker.png
layout: provider
modified: '2026-07-21'
name: Tynker
nav: Providers
network: true
overview: 'Tynker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Coding, and Kids.


  Tynker''s developer surface includes engineering blog, support, pricing, signup flow, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.01
  coverage:
    artifact_dirs: 13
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
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tynker/tynker-2026-09-02T164652.png
security:
- kind: domain-security
  name: Tynker Domain Security
  slug: tynker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tynker
tags:
- Company
- Education
- EdTech
- Coding
- Kids
- STEM
- Programming
- Minecraft
website: https://tynker.com
---
