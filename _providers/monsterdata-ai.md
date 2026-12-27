---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Free, read-only remote MCP server (Streamable HTTP, no auth) that tells business owners whether their operational data could be licensed: readiness score with likely buyer types and red flags, a right'
  name: MAX Data Value Check MCP Server
  slug: max-data-value-check-mcp
- description: A2A 0.3 peer agent (JSON-RPC message/send over HTTP POST, no auth) that returns an owner handoff link, explains agent referral terms, and points to the MCP data readiness tools.
  name: MAX A2A Agent
  slug: max-a2a-agent
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/monsterdata-ai/plans/monsterdata-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monsterdata-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monsterdata-ai/conventions/monsterdata-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monsterdata-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/monsterdata-ai/sandbox/monsterdata-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/monsterdata-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/monsterdata-ai/authentication/monsterdata-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monsterdata-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/monsterdata-ai/conformance/monsterdata-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monsterdata-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monsterdata-ai/llms/monsterdata-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monsterdata-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/monsterdata-ai/a2a/monsterdata-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/monsterdata-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/monsterdata-ai/well-known/monsterdata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monsterdata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/monsterdata-ai/hosts/monsterdata-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monsterdata-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/monsterdata-ai/vendors/monsterdata-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monsterdata-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://monsterdata.ai/sandbox/
- group: auth
  href: https://artifacts.apis.io/monsterdata-ai/security/monsterdata-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monsterdata-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monsterdata-ai/security/monsterdata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monsterdata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monsterdata.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://monsterdata.ai/agents/
- group: company
  title: ''
  type: Blog
  url: https://monsterdata.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monsterdata.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monsterdata.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://monsterdata.ai/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://monsterdata.ai/answers/
- group: company
  title: ''
  type: About
  url: https://monsterdata.ai/about/
- group: start
  title: ''
  type: Login
  url: https://monsterdata.ai/bank/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monster-data
- group: other
  title: ''
  type: X
  url: https://x.com/monsterdata_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MONSTERDATA-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://monsterdata.ai/license/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://monsterdata.ai/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://monsterdata.ai/subprocessors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://monsterdata.ai/privacy/
created: '2026-12-23'
description: 'MON$TER (MonsterData.ai), operated by Monster Data Brokers LLC of Las Vegas with its referral affiliate Monster Data Agents LLC, brokers licenses of business owners'' de-identified operational, transaction and usage data to AI companies and institutional data buyers. Its agent-facing surface is MAX Data Value Check: a free, read-only, unauthenticated remote MCP server (Streamable HTTP) with tools for a data-licensing readiness score, a data rights checklist, SEC-sourced public data-licensing disclosures, a licensing glossary and an owner handoff link, plus an A2A 0.3 JSON-RPC agent (MAX) and an Open Agent Referral offer. No REST API or OpenAPI is published.'
image: https://monsterdata.ai/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at monsterdata.ai over streamable HTTP; 5 tools listed.
  name: MAX Data Value Check MCP server
  slug: max-data-value-check
modified: '2026-12-23'
name: MON$TER (MonsterData.ai)
nav: Providers
network: true
overview: 'MON$TER (MonsterData.ai) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Licensing, Data Brokerage, AI Training Data, and Alternative Data.


  MON$TER (MonsterData.ai)''s developer surface includes sandbox, authentication, documentation, engineering blog, support, YouTube channel, pricing, and 22 more developer resources.'
plans:
- name: MON$TER (MonsterData.ai) Plans Pricing
  plan_count: 1
  slug: monsterdata-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: MON$TER (MonsterData.ai) Rate Limits
  slug: monsterdata-ai-rate-limits
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 28.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MON$TER (MonsterData.ai) Authentication
  slug: monsterdata-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MON$TER (MonsterData.ai) Domain Security
  slug: monsterdata-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: MON$TER (MonsterData.ai) Trust Center
  slug: monsterdata-ai-trust-center
  summary_line: trust center published
slug: monsterdata-ai
tags:
- Company
- Data Licensing
- Data Brokerage
- AI Training Data
- Alternative Data
- MCP
- A2A
- Agents
website: https://monsterdata.ai/
---
