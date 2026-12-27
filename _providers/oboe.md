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
  url: https://oboe.com
- group: company
  title: ''
  type: Blog
  url: https://oboe.com/blog
- group: operate
  title: ''
  type: Support
  url: https://oboe.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oboe.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oboe.com/privacy
- group: auth
  href: https://artifacts.apis.io/oboe/security/oboe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oboe-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/oboe/llms/oboe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oboe-llms.txt
- group: commercial
  href: https://artifacts.apis.io/oboe/terms/oboe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oboe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oboe/privacy/oboe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oboe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oboe/eligibility/oboe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oboe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oboe/ai-preferences/oboe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oboe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oboe/data-license/oboe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oboe-data-license.yml
created: '2026-07-17'
description: Oboe is an AI-powered learning platform whose mission is to teach one billion people one trillion things. Positioned as "AI that won't make you stupid," it lets anyone learn virtually any subject through a conversational interface that generates personalized, on-demand courses and lessons ("magical courses made just for you"). Founded in New York and backed by Homebrew, Oboe is building what it calls the world's first completely generalized AI-powered learning platform, focused on making humans smarter rather than only making machines smarter. As a consumer web application, Oboe does not currently publish a public developer API, SDKs, or developer documentation; api.oboe.com serves only an XML sitemap index for public course pages.
image: https://oboe.com/assets/oboe-logo-opengraph.png
layout: provider
modified: '2026-07-20'
name: Oboe
nav: Providers
network: true
overview: 'Oboe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Learning, Artificial Intelligence, and EdTech.


  Oboe''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oboe/oboe-2026-10-11T191212.png
security:
- kind: domain-security
  name: Oboe Domain Security
  slug: oboe-domain-security
  summary_line: TLSv1.2 · DMARC
slug: oboe
tags:
- Company
- Education
- Learning
- Artificial Intelligence
- EdTech
- Generative AI
- Consumer
- Courses
website: https://oboe.com
---
