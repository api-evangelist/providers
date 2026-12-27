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
  href: https://artifacts.apis.io/poker-skill/security/poker-skill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poker-skill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pokerskill.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pokerskill.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.pokerskill.com/product/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pokerskill.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pokerskill.com/terms/
- group: agent
  href: https://artifacts.apis.io/poker-skill/llms/poker-skill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poker-skill-llms.txt
- group: agent
  href: https://artifacts.apis.io/poker-skill/well-known/poker-skill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poker-skill-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/poker-skill/terms/poker-skill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poker-skill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poker-skill/privacy/poker-skill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poker-skill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poker-skill/eligibility/poker-skill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poker-skill-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/poker-skill/ai-preferences/poker-skill-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/poker-skill-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/poker-skill/data-license/poker-skill-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/poker-skill-data-license.yml
created: '2026-07-17'
description: Poker Skill is a mobile-first poker-training app for iOS and Android that turns learning poker into a daily habit. It teaches through interactive puzzles, bite-sized guided lessons, and daily practice reps that adapt to the player's skill level, from complete beginner to serious improver. At its core is "Showdown AI", a versioned game-theory engine that deals practice hands, plays the opponents, and grades every decision by its expected value — an approach the company says replicates the methods behind Pluribus, the first AI to beat top professionals at six-max no-limit hold'em. The product is subscription-funded with a free-to-start funnel, and is backed by Initialized Capital. Poker Skill is a consumer application and does not publish a public developer API program.
image: https://www.pokerskill.com/og/home.png
layout: provider
modified: '2026-07-20'
name: Poker Skill
nav: Providers
network: true
overview: 'Poker Skill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Poker, Gaming, and Education.


  Poker Skill''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/poker-skill/poker-skill-2026-09-02T151636.png
security:
- kind: domain-security
  name: Poker Skill Domain Security
  slug: poker-skill-domain-security
  summary_line: TLSv1.3 · DMARC
slug: poker-skill
tags:
- Company
- Consumer
- Poker
- Gaming
- Education
- Mobile App
- Training
- Artificial Intelligence
website: https://www.pokerskill.com/
---
