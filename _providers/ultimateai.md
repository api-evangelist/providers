---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://ultimate.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.zendesk.com/service/ai/ai-agents/ — a different registrable domain (ultimate.ai -> zendesk.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Successor API surface of the Ultimate.ai platform after the Zendesk acquisition - Chat, Ticket, and Widget Escalation APIs with matching webhooks, plus Data Export and Delete User Data. Requires the A
  name: Zendesk AI Agents API (formerly Ultimate.ai)
  slug: zendesk-ai-agents-api-formerly-ultimateai
- description: The original Ultimate.ai Public API on chat.ultimate.ai - Chat Automation (POST /api/v2/automation), Intent Recognition (POST /api/intents), and Delete User Data (POST /api/gdpr/delete-user-data) - do
  name: Ultimate.ai Public API (legacy, retired)
  slug: ultimateai-public-api-legacy-retired
artifact_total: 5
asyncapis:
- description: ''
  name: Ultimateai Ai Agents Webhooks
  slug: ultimateai-ai-agents-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.zendesk.com/blog/
- group: company
  title: ''
  type: Website
  url: https://ultimate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/documentation/ai-agents
- group: docs
  title: ''
  type: APIReference
  url: https://developer.zendesk.com/api-reference/ai-agents/introduction/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultimateai
- group: auth
  href: https://artifacts.apis.io/ultimateai/authentication/ultimateai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultimateai-authentication.yml
- group: design
  href: https://artifacts.apis.io/ultimateai/asyncapi/ultimateai-ai-agents-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ultimateai-ai-agents-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ultimateai/errors/ultimateai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ultimateai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ultimateai/llms/ultimateai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultimateai-llms.txt
- group: auth
  href: https://artifacts.apis.io/ultimateai/security/ultimateai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultimateai-domain-security.yml
created: '2026-07-17'
description: Ultimate.ai was a Helsinki- and Berlin-based customer support automation platform - virtual agents and chatbots with intent recognition and agent-assist - backed by HV Capital and Techstars. Zendesk acquired Ultimate.ai in 2024 and the product now ships as Zendesk AI agents (the "AI agents - Advanced" add-on); ultimate.ai redirects to zendesk.com and the successor AI Agents APIs (Chat, Ticket, Widget Escalation, Data Export, Delete User Data plus webhooks) are documented on developer.zendesk.com, with API keys still generated from the Ultimate.ai dashboard. The legacy Ultimate.ai Public API on chat.ultimate.ai is retired.
image: https://avatars.githubusercontent.com/u/82862471?v=4
layout: provider
modified: '2026-10-06'
name: Ultimate.ai
nav: Providers
network: true
overview: 'Ultimate.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Customer Service, Conversational AI, and Chatbots.


  The Ultimate.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ultimate.ai''s developer surface includes engineering blog, documentation, API reference, authentication, and 6 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 17.9
      score: 8.9
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ultimateai/ultimateai-2026-09-02T164806.png
security:
- kind: authentication
  name: Ultimate.ai Authentication
  slug: ultimateai-authentication
  summary_line: http-basic/apiKey · 4 schemes
- kind: domain-security
  name: Ultimate.ai Domain Security
  slug: ultimateai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ultimateai
tags:
- Company
- Ai Enterprise Software
- Customer Service
- Conversational AI
- Chatbots
- AI Agents
- Automation
- Acquired
website: https://ultimate.ai/
---
