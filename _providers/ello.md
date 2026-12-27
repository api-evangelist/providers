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
  href: https://artifacts.apis.io/ello/security/ello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ello-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ello.com
- group: company
  title: ''
  type: About
  url: https://www.ello.com/about
- group: start
  title: ''
  type: SignUp
  url: https://www.ello.com/join-waitlist
- group: operate
  title: ''
  type: Support
  url: https://www.ello.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ello.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ello.com/legal/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/ello
- group: commercial
  href: https://artifacts.apis.io/ello/terms/ello-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ello-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ello/privacy/ello-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ello-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ello/eligibility/ello-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ello-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ello/ai-preferences/ello-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ello-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ello/data-license/ello-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ello-data-license.yml
created: '2026-07-17'
description: Ello is a public-benefit AI education company building a 1:1 AI reading and math tutor for children ages 4-9. Its consumer app pairs proprietary child-speech recognition (trained on 100K+ hours of kids' audio) with generative AI and adaptive teaching agents to deliver personalized, sub-second, voice-based reading instruction grounded in the Science of Reading, plus a large catalog of leveled e-books, a "Storytime" create-your-own story feature, and parent progress reports. Recognized as one of TIME's Best Inventions of 2024 and backed by Y Combinator, Goodwater, Project A, and Homebrew, Ello is a consumer (B2C) product with no public developer API program at this time.
image: https://cdn.sanity.io/images/syk5spr9/production/ec494ad4e15d0f28ec8b04d522147735034ba902-1200x630.webp
layout: provider
modified: '2026-07-19'
name: Ello
nav: Providers
network: true
overview: 'Ello is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and Reading.


  Ello''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ello/ello-2026-07-25T213155.png
security:
- kind: domain-security
  name: Ello Domain Security
  slug: ello-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ello
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- Reading
- Literacy
- Speech Recognition
- Children
- Consumer
website: https://www.ello.com
---
