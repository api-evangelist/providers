---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Gradient Labs Agentic Access
  operation_count: 11
  slug: gradient-labs-agentic-access
  summary_line: 11 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.gradient-labs.ai
  baseurl_source: declared
  description: Define and execute business tools the AI agent can call.
  name: Gradient Labs Actions & Tools API
  slug: gradient-labs-actions-tools-api
- baseURL: https://api.gradient-labs.ai
  baseurl_source: declared
  description: Start, read, and manage the lifecycle of AI-agent conversations.
  name: Gradient Labs Conversations API
  slug: gradient-labs-conversations-api
- baseURL: https://api.gradient-labs.ai
  baseurl_source: declared
  description: Assign conversations between the AI agent and human participants.
  name: Gradient Labs Hand-off API
  slug: gradient-labs-hand-off-api
- baseURL: https://api.gradient-labs.ai
  baseurl_source: declared
  description: Manage knowledge-base articles that ground the AI agent.
  name: Gradient Labs Knowledge API
  slug: gradient-labs-knowledge-api
- baseURL: https://api.gradient-labs.ai
  baseurl_source: declared
  description: Add inbound messages to a conversation.
  name: Gradient Labs Messages API
  slug: gradient-labs-messages-api
- baseURL: https://api.gradient-labs.ai
  baseurl_source: declared
  description: The Gradient Labs API API from Gradient Labs — 0 operation(s) for gradient labs api.
  name: Gradient Labs Gradient Labs API
  slug: gradient-labs-gradient-labs-api-api
artifact_total: 19
collections:
- collection_type: open
  name: Gradient Labs Actions & Tools API
  slug: open-gradient-labs-actions-tools-api
- collection_type: open
  name: Gradient Labs Actions & Tools Conversations API
  slug: open-gradient-labs-conversations-api
- collection_type: open
  name: Gradient Labs Actions & Tools Hand-off API
  slug: open-gradient-labs-hand-off-api
- collection_type: open
  name: Gradient Labs Actions & Tools Knowledge API
  slug: open-gradient-labs-knowledge-api
- collection_type: open
  name: Gradient Labs Actions & Tools Messages API
  slug: open-gradient-labs-messages-api
- collection_type: open
  name: Gradient Labs API
  slug: open-gradient-labs
common:
- group: other
  href: https://artifacts.apis.io/gradient-labs/capabilities/gradient-labs-capability-edges.yml
  title: Gradient Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/gradient-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gradient-labs/agentic-access/gradient-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gradient-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gradient-labs/security/gradient-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradient-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gradient-labs/authentication/gradient-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gradient-labs-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gradient-labs-ai
- group: company
  title: ''
  type: Website
  url: https://www.gradient-labs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.gradient-labs.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gradientlabs-ai
- group: commercial
  href: https://artifacts.apis.io/gradient-labs/plans/gradient-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gradient-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gradient-labs/rate-limits/gradient-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gradient-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gradient-labs/finops/gradient-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/gradient-labs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.gradient-labs.ai/feed
created: '2026-07-01'
description: Gradient Labs builds "Otto", an AI customer support agent that autonomously handles complex, end-to-end support conversations for regulated and financial services businesses. The API lets you start and drive conversations, stream customer messages, hand off to human agents, execute business actions/tools, and manage the knowledge base the agent reasons over, with signed webhooks delivering the agent's outbound messages and events.
finops:
- has_sources: true
  method: generated
  name: Gradient Labs Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: gradient-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gradient-labs.png
layout: provider
modified: '2026-07-01'
name: Gradient Labs
nav: Providers
network: true
overview: 'Gradient Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Actions & Tools API, Conversations API, Hand-off API, and 3 more. Tagged areas include Artificial Intelligence, Customer Service, AI Agents, Conversations, and Financial Services.


  The Gradient Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Gradient Labs'' developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Gradient Labs Plans Pricing
  plan_count: 1
  slug: gradient-labs-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Gradient Labs Rate Limits
  slug: gradient-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Gradient Labs API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 2
  slug: gradient-labs-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 59.6
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/gradient-labs/gradient-labs-2026-07-25T220209.png
security:
- kind: authentication
  name: Gradient Labs Authentication
  slug: gradient-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gradient Labs Domain Security
  slug: gradient-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gradient-labs
tags:
- Artificial Intelligence
- Customer Service
- AI Agents
- Conversations
- Financial Services
- Regulated
website: https://www.gradient-labs.ai
---
