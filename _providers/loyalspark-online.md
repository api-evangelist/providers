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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 1
  name: Loyal Spark Agentic Access
  operation_count: 148
  slug: loyalspark-online-agentic-access
  summary_line: 148 operations · 102 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.loyalspark.online
  baseurl_source: declared
  description: The Billing API from Loyal Spark — 1 operation(s) for billing.
  name: Loyal Spark Billing API
  slug: loyalspark-online-billing-api
- baseURL: https://api.loyalspark.online
  baseurl_source: declared
  description: Public SIWE nonce and merchant agent registration (no API key)
  name: Loyal Spark Identity API
  slug: loyalspark-online-identity-api
- baseURL: https://api.loyalspark.online
  baseurl_source: declared
  description: 32 paid merchant MCP tools via x402 (direct loyalty-mcp exposes 43 with x-api-key)
  name: Loyal Spark Merchant MCP API
  slug: loyalspark-online-merchant-mcp-api
- baseURL: https://api.loyalspark.online
  baseurl_source: declared
  description: Authenticated merchant REST API (lsk_)
  name: Loyal Spark Merchant REST API
  slug: loyalspark-online-merchant-rest-api
- baseURL: https://api.loyalspark.online
  baseurl_source: declared
  description: 16 paid recipient MCP tools via x402 (direct recipient-loyalty-mcp exposes 20 with x-api-key)
  name: Loyal Spark Recipient MCP API
  slug: loyalspark-online-recipient-mcp-api
- baseURL: https://api.loyalspark.online
  baseurl_source: declared
  description: Holder REST API (rwk_)
  name: Loyal Spark Recipient REST API
  slug: loyalspark-online-recipient-rest-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/loyalspark-online/capabilities/loyalspark-online-capability-edges.yml
  title: Loyal Spark Business Capability Map
  type: CapabilityMap
  url: capabilities/loyalspark-online-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loyalspark-online/agentic-access/loyalspark-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loyalspark-online-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loyalspark-online/rules/loyalspark-online-rules.yml
  title: ''
  type: Spectral
  url: rules/loyalspark-online-rules.yml
- group: design
  href: https://artifacts.apis.io/loyalspark-online/vocabulary/loyalspark-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loyalspark-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loyalspark-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loyalspark-online/errors/loyalspark-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loyalspark-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loyalspark-online/conformance/loyalspark-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loyalspark-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loyalspark-online/llms/loyalspark-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loyalspark-online-llms.txt
- group: other
  href: https://artifacts.apis.io/loyalspark-online/a2a/loyalspark-online-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/loyalspark-online-a2a.yml
- group: agent
  href: https://artifacts.apis.io/loyalspark-online/mcp/loyalspark-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loyalspark-online-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loyalspark-online/well-known/loyalspark-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loyalspark-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/loyalspark-online/hosts/loyalspark-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loyalspark-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/loyalspark-online/vendors/loyalspark-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loyalspark-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loyalspark-online/authentication/loyalspark-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loyalspark-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/loyalspark-online/security/loyalspark-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loyalspark-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loyalspark.online/
- group: docs
  title: ''
  type: Documentation
  url: https://loyalspark.online/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://loyalspark.online/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loyalspark.online/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loyalspark.online/legal/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://loyalspark.online/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://loyalspark.online/.well-known/skills/index.json
created: '2026-11-17'
description: Loyal Spark is an on‑chain loyalty rewards platform built on Base L2. It enables merchants to launch branded reward programs quickly, allowing customers to earn, redeem, and trade tokens. AI agents can automate loyalty workflows via a REST API and MCP server. The service offers transparent USDC pricing, free trials for merchants, and a free plan for agents, with paid tiers starting at $39 per month.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/QcP56gm92zRuxHY4Fh0ykLpJbVb2/social-images/social-1769011574026-new-favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.loyalspark.online requiring an API key.
  name: Loyal Spark MCP Server
  slug: loyalspark-online-mcp-yml
modified: '2026-11-17'
name: Loyal Spark
nav: Providers
network: true
overview: 'Loyal Spark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Billing API, Identity API, Merchant MCP API, and 3 more. Tagged areas include Loyalty, Blockchain, Rewards, Artificial Intelligence, and Payments.


  The Loyal Spark catalog on APIs.io includes 1 Spectral governance ruleset.


  Loyal Spark''s developer surface includes authentication, documentation, pricing, and 19 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Loyal Spark API Rules
  rule_count: 64
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 7
  slug: loyalspark-online-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 28.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 13.4
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/loyalspark-online/loyalspark-online-2026-12-08T225431.png
security:
- kind: authentication
  name: Loyal Spark Authentication
  slug: loyalspark-online-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Loyal Spark Domain Security
  slug: loyalspark-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: loyalspark-online-create-and-activate-loyalty-program
  slug: loyalspark-online-create-and-activate-loyalty-program
  url: https://artifacts.apis.io/loyalspark-online/skills/loyalspark-online-create-and-activate-loyalty-program.md
- name: loyalspark-online-create-and-redeem-reward
  slug: loyalspark-online-create-and-redeem-reward
  url: https://artifacts.apis.io/loyalspark-online/skills/loyalspark-online-create-and-redeem-reward.md
- name: loyalspark-online-redeem-reward
  slug: loyalspark-online-redeem-reward
  url: https://artifacts.apis.io/loyalspark-online/skills/loyalspark-online-redeem-reward.md
- name: loyalspark-online-register-agent-with-siwe
  slug: loyalspark-online-register-agent-with-siwe
  url: https://artifacts.apis.io/loyalspark-online/skills/loyalspark-online-register-agent-with-siwe.md
slug: loyalspark-online
tags:
- Loyalty
- Blockchain
- Rewards
- Artificial Intelligence
- Payments
website: https://loyalspark.online/
---
