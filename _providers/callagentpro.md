---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: 'REST API for everything the callagent.pro dashboard does: agents, test-chat and test-call, numbers, SIP accounts and trunks, calls and live calls, knowledge, contacts, do-not-call, and billing includi'
  name: callagent.pro Agent API
  slug: agent-api
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.callagent.pro/
- group: company
  title: ''
  type: Blog
  url: https://www.callagent.pro/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callagent.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callagent.pro/policy
- group: commercial
  href: https://artifacts.apis.io/callagentpro/terms/callagentpro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callagentpro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callagentpro/privacy/callagentpro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callagentpro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callagentpro/eligibility/callagentpro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callagentpro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/callagentpro/ai-preferences/callagentpro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/callagentpro-ai-preferences.yml
created: '2026-09-23'
description: callagent.pro provides human-like AI phone agents that answer and place real phone calls. Its REST Agent API (Bearer keys prefixed cak_live_, base https://www.callagent.pro) covers building agents, assigning numbers and SIP trunks, test chats and test calls, call transcripts, recordings and summaries, contacts, do-not-call lists, and billing, including x402 USDC top-ups on Base. Submitted through apis.io/add.
layout: provider
modified: '2026-09-23'
name: callagent.pro
nav: Providers
network: true
overview: 'callagent.pro is listed with 1 API on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include AI Agents, Voice, Telephony, Phone Agents, and SIP.


  callagent.pro''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 21.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callagentpro/callagentpro-2026-10-11T102651.png
slug: callagentpro
tags:
- AI Agents
- Voice
- Telephony
- Phone Agents
- SIP
- x402
- Call Automation
website: https://www.callagent.pro/
---
