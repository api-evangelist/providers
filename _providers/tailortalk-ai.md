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
    agent_skills: documented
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
    event_surface_described: documented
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TailorTalk AI sales and support agent
  name: TailorTalk API
  slug: tailortalk-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/tailortalk-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tailortalk.ai/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tailortalk.ai/pages/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://tailortalk.ai/guide/api-reference
- group: commercial
  href: https://artifacts.apis.io/tailortalk-ai/plans/tailortalk-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tailortalk-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tailortalk-ai/llms/tailortalk-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tailortalk-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tailortalk-ai/mcp/tailortalk-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tailortalk-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tailortalk-ai/well-known/tailortalk-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tailortalk-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tailortalk-ai/hosts/tailortalk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tailortalk-ai-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://tailortalk.ai/guide/webhook
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TailorTalk
- group: auth
  href: https://artifacts.apis.io/tailortalk-ai/security/tailortalk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailortalk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tailortalk.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.tailortalk.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://tailortalk.ai/guide
- group: operate
  title: ''
  type: Support
  url: https://tailortalk.ai/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://tailortalk.ai/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://tailortalk.ai/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.tailortalk.ai/mcp
  - status: 200
    url: https://tailortalk.ai/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: TailorTalk provides an AI-powered sales and support agent tailored for fashion brands. It automates Instagram and WhatsApp conversations, turning product photos into catalog entries, handling order taking, payment, tracking, returns, and virtual try‑on. The platform integrates with Shopify, WooCommerce, Magento and custom ERP systems, and also works with Google Sheets for catalog data. TailorTalk aims to boost conversion rates by delivering instant, personalized responses 24/7, reducing manual effort for fashion retailers.
image: https://tailortalk.ai/business_images/og-fashion.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.tailortalk.ai requiring OAuth.
  name: TailorTalk MCP Server
  slug: tailortalk-ai-mcp-yml
modified: '2026-11-26'
name: TailorTalk
nav: Providers
network: true
overview: 'TailorTalk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Fashion, Chatbots, and Automation.


  TailorTalk''s developer surface includes API reference, getting-started guide, support, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: TailorTalk Plans Pricing
  plan_count: 3
  slug: tailortalk-ai-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.25
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 24.2
  provenance:
    mcp: derived
    skills: unknown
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
security:
- kind: domain-security
  name: TailorTalk Domain Security
  slug: tailortalk-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tailortalk-ai
tags:
- Artificial Intelligence
- Sales
- Fashion
- Chatbots
- Automation
- Company
website: https://tailortalk.ai/
---
