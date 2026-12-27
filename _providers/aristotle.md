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
  href: https://artifacts.apis.io/aristotle/security/aristotle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aristotle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heyaristotle.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.heyaristotle.com/go/onboard
- group: start
  title: ''
  type: Login
  url: https://app.heyaristotle.com/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heyaristotle.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.heyaristotle.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heyaristotle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heyaristotle.com/privacy
- group: commercial
  href: https://artifacts.apis.io/aristotle/terms/aristotle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aristotle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aristotle/privacy/aristotle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aristotle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aristotle/eligibility/aristotle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aristotle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aristotle/ai-preferences/aristotle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aristotle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aristotle/data-license/aristotle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aristotle-data-license.yml
created: '2026-07-17'
description: 'Aristotle (heyaristotle.com) is an AI tutoring platform that delivers personalized, one-on-one, dialogue-based instruction across all subjects. Rather than lecturing or simply marking answers wrong, it uses a Socratic, voice-first approach to diagnose conceptual misconceptions and verifies each response turn-by-turn before delivering it to the student. Positioned as an affordable alternative to human tutors, its methodology is grounded in learning science (Bloom''s two-sigma work, ICAP, LearnLM benchmarks). Backed by True Ventures. Sector: EdTech / AI education. No public developer API or SDK surface at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aristotle.png
layout: provider
modified: '2026-07-18'
name: Aristotle
nav: Providers
network: true
overview: 'Aristotle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and Tutoring.


  Aristotle''s developer surface includes getting-started guide, pricing, engineering blog, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.3
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.3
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
screenshot: https://apis.io/screenshots/aristotle/aristotle-2026-07-25T201152.png
security:
- kind: domain-security
  name: Aristotle Domain Security
  slug: aristotle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aristotle
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- Tutoring
- Learning
website: https://www.heyaristotle.com/
---
