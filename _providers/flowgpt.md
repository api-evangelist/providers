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
  type: Blog
  url: https://flowgpt.com/blog
- group: company
  title: ''
  type: Website
  url: https://flowgpt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://guide.flowgpt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowgpt
- group: commercial
  title: ''
  type: Pricing
  url: https://flowgpt.com/membership
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowgpt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowgpt.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/tWZGzcpTkf
- group: auth
  href: https://artifacts.apis.io/flowgpt/security/flowgpt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowgpt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flowgpt/llms/flowgpt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowgpt-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flowgpt/terms/flowgpt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flowgpt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flowgpt/privacy/flowgpt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flowgpt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flowgpt/eligibility/flowgpt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flowgpt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flowgpt/ai-preferences/flowgpt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flowgpt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flowgpt/data-license/flowgpt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flowgpt-data-license.yml
created: '2026-07-17'
description: FlowGPT is a community platform for discovering, sharing, and chatting with AI prompts, characters, and chatbots. Backed by DCM Ventures, it operates as a ChatGPT prompt and AI-character marketplace where creators publish prompts, roleplay characters, and AI apps across categories such as programming, marketing, business, and entertainment, and users engage them through free chat, leaderboards, bounties, and paid membership tiers. FlowGPT publishes user- and creator-facing product documentation (guide.flowgpt.com) but does not currently expose a public developer REST API, OpenAPI definition, or first-party SDK; programmatic access today is limited to unofficial community wrappers over its internal endpoints.
image: https://flowgpt.com/flowgpt.png
layout: provider
modified: '2026-10-06'
name: FlowGPT
nav: Providers
network: true
overview: 'FlowGPT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Artificial Intelligence, Generative AI, and Chatbots.


  FlowGPT''s developer surface includes engineering blog, documentation, pricing, support, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowgpt/flowgpt-2026-07-25T214840.png
security:
- kind: domain-security
  name: FlowGPT Domain Security
  slug: flowgpt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowgpt
tags:
- Company
- Frontier Tech
- Artificial Intelligence
- Generative AI
- Chatbots
- Prompt Engineering
- LLM
- Community Platform
website: https://flowgpt.com/
---
