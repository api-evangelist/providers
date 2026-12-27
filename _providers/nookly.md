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
  url: https://nookly.com
- group: company
  title: ''
  type: Blog
  url: https://nookly.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.nookly.com
- group: commercial
  title: ''
  type: Pricing
  url: https://nookly.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nookly.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nookly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nookly.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/nookly/llms/nookly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nookly-llms.txt
- group: auth
  href: https://artifacts.apis.io/nookly/security/nookly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nookly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nookly/terms/nookly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nookly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nookly/privacy/nookly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nookly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nookly/eligibility/nookly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nookly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nookly/ai-preferences/nookly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nookly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nookly/data-license/nookly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nookly-data-license.yml
created: '2026-07-17'
description: Nookly is a personalized children's content platform that helps the adults who care for a child — parents, teachers, therapists, and early-childhood organizations — turn their intimate knowledge of that child into custom stories, songs, visual schedules, social stories, emotion cards, and behavior supports. Grounded in social-emotional learning and behavioral science, it produces developmentally appropriate, COPPA/FERPA-compliant content for children ages 2-11, with particular value for neurodivergent kids (autism, ADHD, speech delays, anxiety, and sensory processing differences). Used across homes, classrooms, and clinics in 50+ states.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/zYLhkSz8SHSvumc3ztcxDd4O7Ci2/uploads/1762981320397-Favicon.png
layout: provider
modified: '2026-07-20'
name: Nookly
nav: Providers
network: true
overview: 'Nookly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Children, Education, EdTech, and Social Emotional Learning.


  Nookly''s developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nookly/nookly-2026-08-07T185458.png
security:
- kind: domain-security
  name: Nookly Domain Security
  slug: nookly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nookly
tags:
- Company
- Children
- Education
- EdTech
- Social Emotional Learning
- Personalization
- Therapy
- Neurodiversity
- Content Platform
website: https://nookly.com
---
