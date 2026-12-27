---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Veritap Agentic Access
  operation_count: 6
  slug: veritap-dev-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 2
apis:
- baseURL: https://locker.veritap.dev
  baseurl_source: declared
  description: The e2e API from Veritap, for e2e.
  name: Veritap E2e API
  slug: veritap-dev-e2e-api
- baseURL: https://veritap.dev
  baseurl_source: declared
  description: The Health API from Veritap, for health.
  name: Veritap Health API
  slug: veritap-dev-health-api
- baseURL: https://locker.veritap.dev
  baseurl_source: declared
  description: The mailbox API from Veritap, for mailbox.
  name: Veritap Mailbox API
  slug: veritap-dev-mailbox-api
- baseURL: https://veritap.dev
  baseurl_source: declared
  description: The Mcp API from Veritap, for mcp.
  name: Veritap MCP API
  slug: veritap-dev-mcp-api
- baseURL: https://locker.veritap.dev
  baseurl_source: declared
  description: The storage API from Veritap, for storage.
  name: Veritap Storage API
  slug: veritap-dev-storage-api
artifact_total: 17
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://veritap.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://locker.veritap.dev/mcp
- group: agent
  href: https://artifacts.apis.io/veritap-dev/agentic-access/veritap-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veritap-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/veritap-dev/rate-limits/veritap-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veritap-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veritap-dev/plans/veritap-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veritap-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/rules/veritap-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/veritap-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/vocabulary/veritap-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veritap-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veritap-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/veritap-dev/cli/veritap-dev-cli.yml
  title: ''
  type: CLI
  url: cli/veritap-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/conventions/veritap-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/veritap-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/conventions/veritap-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veritap-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/veritap-dev/authentication/veritap-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veritap-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/veritap-dev/lifecycle/veritap-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/veritap-dev-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://locker.veritap.dev/v1/status
- group: design
  href: https://artifacts.apis.io/veritap-dev/lifecycle/veritap-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veritap-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/errors/veritap-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/veritap-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/errors/veritap-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veritap-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veritap-dev/conformance/veritap-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veritap-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veritap-dev/llms/veritap-dev-locker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veritap-dev-locker-llms.txt
- group: agent
  href: https://artifacts.apis.io/veritap-dev/llms/veritap-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veritap-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/veritap-dev/mcp/veritap-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/veritap-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/veritap-dev/well-known/veritap-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veritap-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/veritap-dev/hosts/veritap-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veritap-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/veritap-dev/integrations/veritap-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veritap-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/veritap-dev/vendors/veritap-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veritap-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/veritap-dev/packages/veritap-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/veritap-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/veritap-dev/packages/veritap-dev-packages.yml
  title: ''
  type: Packages
  url: packages/veritap-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/veritap-dev/security/veritap-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritap-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veritap.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://veritap.dev/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veritap.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veritap.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veritap-dev
- group: other
  title: ''
  type: X
  url: https://x.com/veritaplocker
- group: other
  title: ''
  type: NoticeAndAction
  url: https://locker.veritap.dev/abuse
- group: other
  title: ''
  type: ExitAssistance
  url: https://locker.veritap.dev/privacy
created: '2026-12-24'
description: 'Veritap builds agent-native infrastructure delivered over MCP. Veritap Verify is a free, no-auth MCP endpoint where AI agents check whether a real-world fact about a business, listing, object or place can be verified before acting on it, returning an evidence bundle (captured sources, stated method, honest confidence) with business-exists claims answered from public registries such as GLEIF, SEC EDGAR and Wikidata; claims about individual people are refused by policy. Veritap Locker is durable, wallet-addressed memory for AI agents: state that outlives the process, identified by an EVM wallet (EIP-191 signatures, no signup or API key), with paid storage and inbound mail settled via x402 in USDC on Base.'
layout: provider
mcp_servers:
- description: ''
  name: Veritap MCP Server
  slug: mcp
- description: ''
  name: Veritap MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: Veritap
nav: Providers
network: true
overview: 'Veritap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including E2e API, Health API, Mailbox API, and 2 more. Tagged areas include Company, MCP, AI Agents, Verification, and Agent Memory.


  The Veritap catalog on APIs.io includes 1 Spectral governance ruleset.


  Veritap''s developer surface includes CLI, authentication, documentation, and 33 more developer resources.'
plans:
- name: Veritap Plans Pricing
  plan_count: 2
  slug: veritap-dev-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 8
  name: Veritap Rate Limits
  slug: veritap-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Veritap API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: veritap-dev-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.27
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 20.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 50.7
    developer_ergonomics: 50.6
    discoverability: 71.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Veritap Authentication
  slug: veritap-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Veritap Domain Security
  slug: veritap-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: veritap-dev-locker-fund-storage
  slug: veritap-dev-locker-fund-storage
  url: https://artifacts.apis.io/veritap-dev/skills/veritap-dev-locker-fund-storage.md
- name: veritap-dev-locker-send-message
  slug: veritap-dev-locker-send-message
  url: https://artifacts.apis.io/veritap-dev/skills/veritap-dev-locker-send-message.md
- name: veritap-dev-triage-unknowns
  slug: veritap-dev-triage-unknowns
  url: https://artifacts.apis.io/veritap-dev/skills/veritap-dev-triage-unknowns.md
- name: veritap-dev-verify-business-exists
  slug: veritap-dev-verify-business-exists
  url: https://artifacts.apis.io/veritap-dev/skills/veritap-dev-verify-business-exists.md
slug: veritap-dev
tags:
- Company
- MCP
- AI Agents
- Verification
- Agent Memory
- x402
- Payments
- Open Source
website: https://veritap.dev/
---
