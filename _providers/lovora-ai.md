---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read‑only Model Context Protocol (MCP) API providing JSON‑RPC tools for Lovora AI companions. No authentication required.
  name: Lovora MCP API
  slug: lovora-mcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lovora-ai/plans/lovora-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lovora-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lovora-ai/llms/lovora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovora-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lovora-ai/mcp/lovora-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lovora-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/lovora-ai/hosts/lovora-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lovora-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://lovora.ai/help
- group: auth
  href: https://artifacts.apis.io/lovora-ai/security/lovora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovora.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lovora.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lovora.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lovora.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lovora.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://lovora.ai/blog
- group: company
  title: ''
  type: PressKit
  url: https://lovora.ai/press
- group: agent
  title: ''
  type: llms.txt
  url: https://lovora.ai/llms.txt
created: '2026-11-17'
description: Lovora is an adult‑only AI companion service that lets users chat, create images, videos, and voice calls with AI‑generated characters. All content is AI‑generated and intended for users 18+. The platform offers free limited access and paid subscription plans for unlimited chats, media credits, and voice calls. It supports nine languages and provides detailed reference documents on usage, pricing, safety, and privacy.
image: https://lovora.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at lovora.ai.
  name: Lovora MCP Server
  slug: lovora-ai-mcp-yml
modified: '2026-11-17'
name: Lovora
nav: Providers
network: true
overview: 'Lovora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Adult, Companion, Chatbots, and Subscription.


  Lovora''s developer surface includes support, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Lovora Plans Pricing
  plan_count: 4
  slug: lovora-ai-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 20.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/lovora-ai/lovora-ai-2026-12-08T225422.png
security:
- kind: domain-security
  name: Lovora Domain Security
  slug: lovora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lovora-ai
tags:
- Artificial Intelligence
- Adult
- Companion
- Chatbots
- Subscription
website: https://lovora.ai/
---
