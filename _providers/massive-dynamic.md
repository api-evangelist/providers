---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://massive-dynamic.ai
- group: company
  title: ''
  type: Careers
  url: https://massive-dynamic.notion.site/
- group: auth
  href: https://artifacts.apis.io/massive-dynamic/security/massive-dynamic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/massive-dynamic-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://app.massive-dynamic.ai
- group: agent
  href: https://artifacts.apis.io/massive-dynamic/llms/massive-dynamic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/massive-dynamic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/massive-dynamic/plans/massive-dynamic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/massive-dynamic-plans-pricing.yml
coverage:
  checked: '2026-08-12'
  detail: Massive Dynamic ships only an end-user product — a login-gated Next.js app at app.massive-dynamic.ai titled "Quantum One" backed by a private Express service at api.massive-dynamic.ai that answers "Cannot GET /" for every path including /openapi.json, /graphql and /mcp — and its Figma Sites marketing page offers no developer link at all, only a "Request a demo" button.
  evidence:
  - status: 404
    url: https://api.massive-dynamic.ai/openapi.json
  - status: 404
    url: https://api.massive-dynamic.ai/
  - status: 404
    url: https://massive-dynamic.ai/llms.txt
  - status: 404
    url: https://massive-dynamic.ai/.well-known/agent-card.json
  - status: 404
    url: https://massive-dynamic.ai/privacy
  - status: 200
    url: https://app.massive-dynamic.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Massive Dynamic is an AI-powered advertising platform that bills itself as "The Advertising Copilot" and "the human-AI interface for massive scale." It helps media and advertising teams coordinate large-scale digital ad campaigns by pairing an AI Analysis Copilot (automating daily analytics checks, quarterly business reviews, and Media Mix Modeling) with Execution Delegation, where an AI agent handles operational campaign setup so strategists can focus on decisions. The tool works inside existing Slack and email workflows as a conduit between strategy and activation teams, and emphasizes enterprise-grade data governance with ring-fenced customer data and an explicit commitment not to use customer data to train or improve models. Founded in Paris in 2025 by Trystan Chabert (formerly Head of Growth at Voodoo) and Guillaume le Roy (formerly Head of Engineering at Qonto), the company raised a roughly EUR 3M pre-seed led by Seedcamp in July 2025, with Founders Future, Kima Ventures
  and others participating, and is deployed with a select group of early design partners. It sells its product as an end-user application — the marketing site is a Figma Sites page whose only call to action is "Request a demo", and the product itself is a login-gated web app at app.massive-dynamic.ai. As of the 2026-08-12 enrichment pass Massive Dynamic publishes no public API, no developer documentation, no SDKs, and no machine-readable contract of any kind — every OpenAPI, GraphQL, MCP, agent-card and /.well-known/ probe against its marketing, API and app hosts returned 404 or an application shell.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/massive-dynamic.png
layout: provider
modified: '2026-08-12'
name: Massive Dynamic
nav: Providers
network: true
overview: Massive Dynamic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Artificial Intelligence, and Marketing.
plans:
- name: Massive Dynamic Plans Pricing
  plan_count: 0
  slug: massive-dynamic-plans-pricing
random_paper: 26
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/massive-dynamic/massive-dynamic-2026-07-25T230328.png
security:
- kind: domain-security
  name: Massive Dynamic Domain Security
  slug: massive-dynamic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: massive-dynamic
tags:
- Company
- Advertising
- AdTech
- Artificial Intelligence
- Marketing
- Media
- Analytics
- Automation
- Agents
website: https://massive-dynamic.ai
---
