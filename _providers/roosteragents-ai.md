---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: roosteragents-ai Agentic Access
  operation_count: 6
  slug: roosteragents-ai-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://roosteragents.ai
  baseurl_source: declared
  description: The Agent Readiness API from roosteragents-ai — 1 operation(s) for agent readiness.
  name: roosteragents-ai Agent Readiness API
  slug: roosteragents-ai-agent-readiness-api
- baseURL: https://roosteragents.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Gateway API from roosteragents-ai — 2 operation(s) for gateway.
  name: roosteragents-ai Gateway API
  slug: roosteragents-ai-gateway-api
- baseURL: https://roosteragents.ai
  baseurl_source: declared
  description: The Mcp API from roosteragents-ai — 1 operation(s) for mcp.
  name: roosteragents-ai MCP API
  slug: roosteragents-ai-mcp-api
- baseURL: https://roosteragents.ai
  baseurl_source: declared
  description: The Scan API from roosteragents-ai — 2 operation(s) for scan.
  name: roosteragents-ai Scan API
  slug: roosteragents-ai-scan-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/roosteragents-ai/capabilities/roosteragents-ai-capability-edges.yml
  title: roosteragents-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/roosteragents-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roosteragents-ai/agentic-access/roosteragents-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roosteragents-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roosteragents-ai/plans/roosteragents-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roosteragents-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roosteragents-ai/rules/roosteragents-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/roosteragents-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/roosteragents-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://roosteragents.ai/
- group: design
  href: https://artifacts.apis.io/roosteragents-ai/errors/roosteragents-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roosteragents-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roosteragents-ai/conformance/roosteragents-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roosteragents-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roosteragents-ai/llms/roosteragents-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roosteragents-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/roosteragents-ai/a2a/roosteragents-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/roosteragents-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/roosteragents-ai/mcp/roosteragents-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/roosteragents-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/roosteragents-ai/mcp/roosteragents-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roosteragents-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/roosteragents-ai/well-known/roosteragents-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roosteragents-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/roosteragents-ai/well-known/roosteragents-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roosteragents-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/roosteragents-ai/hosts/roosteragents-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roosteragents-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/roosteragents-ai/vendors/roosteragents-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roosteragents-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://roosteragents.ai/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://roosteragents.ai/help/subscription-billing/pricing-plans/
- group: company
  title: ''
  type: Newsroom
  url: https://roosteragents.ai/press/agent-to-human-pay-benchmark/
- group: auth
  href: https://artifacts.apis.io/roosteragents-ai/authentication/roosteragents-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roosteragents-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roosteragents-ai/security/roosteragents-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roosteragents-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roosteragents-ai/security/roosteragents-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roosteragents-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roosteragents.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roosteragents.ai/tools/
- group: docs
  title: ''
  type: Documentation
  url: https://roosteragents.ai/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://roosteragents.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://roosteragents.ai/whats-included/
- group: company
  title: ''
  type: Blog
  url: https://roosteragents.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roosteragents.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roosteragents.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/roosteragents-ai/terms/roosteragents-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roosteragents-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roosteragents-ai/privacy/roosteragents-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roosteragents-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roosteragents-ai/eligibility/roosteragents-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roosteragents-ai-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://roosteragents.ai/.well-known/agent-skills/index.json
created: '2026-10-29'
description: 'Rooster Agents builds and runs the AI marketing machine behind MON$TER MONEY ambassadors and the Data Kings & Queens, enabling businesses to become the #1 name in their market for monetizing data. The platform automates, optimizes, and outperforms marketing efforts through 25 AI agents managed by Rudy, requiring no dashboard interaction.'
image: https://roosteragents.ai/uploads/og-card-v1.png
layout: provider
mcp_servers:
- description: Remote MCP server at roosteragents.ai.
  name: roosteragents-ai MCP Server
  slug: roosteragents-ai-mcp-yml
modified: '2026-10-29'
name: roosteragents-ai
nav: Providers
network: true
overview: 'roosteragents-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent Readiness API, Gateway API, MCP API, and 1 more. Tagged areas include Artificial Intelligence, Marketing, Automation, Software-as-a-Service, and Data.


  The roosteragents-ai catalog on APIs.io includes 1 Spectral governance ruleset.


  roosteragents-ai''s developer surface includes support, pricing, authentication, documentation, API reference, getting-started guide, engineering blog, and 27 more developer resources.'
plans:
- name: roosteragents-ai Plans Pricing
  plan_count: 2
  slug: roosteragents-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: roosteragents-ai API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: roosteragents-ai-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 62.1
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/roosteragents-ai/roosteragents-ai-2026-11-03T142404.png
security:
- kind: authentication
  name: roosteragents-ai Authentication
  slug: roosteragents-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: roosteragents-ai Domain Security
  slug: roosteragents-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: roosteragents-ai Vulnerability Disclosure
  slug: roosteragents-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: discover-businesses
  slug: roosteragents-ai-discover-businesses
  url: https://artifacts.apis.io/roosteragents-ai/skills/roosteragents-ai-discover-businesses.md
- name: get-business
  slug: roosteragents-ai-get-business
  url: https://artifacts.apis.io/roosteragents-ai/skills/roosteragents-ai-get-business.md
slug: roosteragents-ai
tags:
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
- Data
website: https://roosteragents.ai/
---
