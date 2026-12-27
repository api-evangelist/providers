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
  url: https://playabl.ai/en
- group: start
  title: ''
  type: SignUp
  url: https://playabl.ai/en/auth/signup
- group: start
  title: ''
  type: Login
  url: https://playabl.ai/en/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playabl.ai/en/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playabl.ai/en/legal/terms-and-conditions
- group: other
  title: ''
  type: X
  url: https://x.com/playabl_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/playablai/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/playabl_ai
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@playabl_ai
- group: auth
  href: https://artifacts.apis.io/playablai/security/playablai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playablai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/playablai/llms/playablai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playablai-llms.txt
- group: other
  href: https://artifacts.apis.io/playablai/privacy/playablai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/playablai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/playablai/terms/playablai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/playablai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/playablai/eligibility/playablai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/playablai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/playablai/data-license/playablai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/playablai-data-license.yml
created: '2026-07-17'
description: Playabl is a no-code, conversational game creation platform that lets anyone build games and interactive experiences by chatting with AI. Operated by Replkt, Inc. and backed by Y Combinator, Playabl turns natural-language prompts into playable games across genres including sports, idle, brainrot, dopamine, and think/puzzle categories, with no coding required. The product is a consumer-facing web application (playabl.ai); as of this profile Playabl does not publish a public developer API, SDK, or technical documentation surface. This profile was surfaced as a Y Combinator portfolio company and enriched by the API Evangelist pipeline from the company's public web presence.
image: https://cdn.playabl.ai/web-app/favicon_dark_48x48.png
layout: provider
modified: '2026-07-20'
name: Playabl
nav: Providers
network: true
overview: 'Playabl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Game Development, Artificial Intelligence, and No-Code.


  Playabl''s developer surface includes signup flow, YouTube channel, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 17.9
      score: 11.0
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/playablai/playablai-2026-09-02T151441.png
security:
- kind: domain-security
  name: Playabl Domain Security
  slug: playablai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playablai
tags:
- Company
- Games
- Game Development
- Artificial Intelligence
- No-Code
- Generative AI
- Consumer
- Entertainment
website: https://playabl.ai/en
---
