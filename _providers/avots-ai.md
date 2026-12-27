---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Drop-in OpenAI API offering 40+ models via a single base URL and av_mcp_ key.
  name: OpenAI-compatible API
  slug: openai-compatible-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/avots-ai/llms/avots-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avots-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/avots-ai/well-known/avots-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avots-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/avots-ai/hosts/avots-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avots-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/avots-ai/vendors/avots-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avots-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/avots-ai/security/avots-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avots-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avots.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://avots.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avots.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avots.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/avots-ai/terms/avots-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avots-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avots-ai/privacy/avots-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avots-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avots-ai/eligibility/avots-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avots-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avots-ai/ai-preferences/avots-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avots-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avots-ai/data-license/avots-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avots-ai-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: The provider documents an OpenAI-compatible API at https://avots.ai/openai but offers no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://avots.ai/openai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: avots.ai is an AI aggregator platform offering a single subscription that provides access to over 40 AI models, including GPT‑5, Claude, Gemini, Veo, FLUX, DeepSeek and many others. Users can generate text, images, video, music, and code through a unified web app, with plans ranging from a free tier to €149 per month. The service positions itself as a ChatGPT alternative, delivering a broad range of generative AI capabilities under one roof.
image: https://avots.ai/logo.png
layout: provider
modified: '2026-11-02'
name: avots.ai
nav: Providers
network: true
overview: 'avots.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Subscription, Generative AI, Platform, and Aggregator.


  avots.ai''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: avots.ai Plans Pricing
  plan_count: 0
  slug: avots-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: avots.ai Rate Limits
  slug: avots-ai-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 15.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avots-ai/avots-ai-2026-12-08T193515.png
security:
- kind: authentication
  name: avots.ai Authentication
  slug: avots-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: avots.ai Domain Security
  slug: avots-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avots-ai
tags:
- Artificial Intelligence
- Subscription
- Generative AI
- Platform
- Aggregator
website: https://avots.ai/
---
