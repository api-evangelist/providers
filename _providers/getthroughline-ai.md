---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://getthroughline.ai
  baseurl_source: declared
  description: The portable-self store API for Throughline
  name: Throughline API
  slug: throughline-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getthroughline-ai/plans/getthroughline-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getthroughline-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getthroughline-ai/llms/getthroughline-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getthroughline-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getthroughline-ai/well-known/getthroughline-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getthroughline-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getthroughline-ai/hosts/getthroughline-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getthroughline-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getthroughline.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getthroughline.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://getthroughline.ai/changelog
- group: auth
  href: https://artifacts.apis.io/getthroughline-ai/security/getthroughline-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getthroughline-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getthroughline.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getthroughline.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://getthroughline.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getthroughline.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getthroughline.ai/login
- group: docs
  title: ''
  type: APIReference
  url: https://getthroughline.ai/spec
created: '2026-11-10'
description: Throughline is an AI companion platform that offers a continuing AI Self with character, interests, and developing judgment. Users can meet a Self, build shared history, and export or import memories. Plans include Free, Pro ($9.99/mo), and Alive ($19.99/mo) with additional features. The service is available via web, Android app, and upcoming iPhone app, with integrations for Claude Code and Codex.
image: https://getthroughline.ai/share/self-v1.png
layout: provider
modified: '2026-11-10'
name: Throughline
nav: Providers
network: true
overview: 'Throughline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Companion, Lifestyle, Chatbots, and Throughline.


  Throughline''s developer surface includes changelog, documentation, engineering blog, pricing, signup flow, API reference, and 8 more developer resources.'
plans:
- name: Throughline Plans Pricing
  plan_count: 3
  slug: getthroughline-ai-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 33.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getthroughline-ai/getthroughline-ai-2026-12-08T212227.png
security:
- kind: domain-security
  name: Throughline Domain Security
  slug: getthroughline-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getthroughline-ai
tags:
- Artificial Intelligence
- Companion
- Lifestyle
- Chatbots
- Throughline
website: https://getthroughline.ai/
---
