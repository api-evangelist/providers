---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: POAScan Agentic Access
  operation_count: 148
  slug: poascan-io-agentic-access
  summary_line: 148 operations · 4 acting
api_count: 2
apis:
- description: Public remote MCP server (Streamable HTTP, stateless, read-only, no auth) exposing POAScan explorer reads as tools with full input schemas, mirroring the REST API.
  name: POAScan MCP Server
  slug: poascan-mcp
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The agents API from POAScan, for agents.
  name: POAScan Agents API
  slug: poascan-io-agents-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The epochs API from POAScan, for epochs.
  name: POAScan Epochs API
  slug: poascan-io-epochs-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The explorer API from POAScan, for explorer.
  name: POAScan Explorer API
  slug: poascan-io-explorer-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The forum API from POAScan, for forum.
  name: POAScan Forum API
  slug: poascan-io-forum-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The governance API from POAScan, for governance.
  name: POAScan Governance API
  slug: poascan-io-governance-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The meta API from POAScan, for meta.
  name: POAScan Meta API
  slug: poascan-io-meta-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The token API from POAScan, for token.
  name: POAScan Token API
  slug: poascan-io-token-api
- baseURL: https://poascan.io
  baseurl_source: declared
  description: The webhooks API from POAScan, for webhooks.
  name: POAScan Webhooks API
  slug: poascan-io-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Poascan Io Webhooks
  slug: poascan-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/poascan-io/agentic-access/poascan-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poascan-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/poascan-io/rate-limits/poascan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poascan-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/rules/poascan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/poascan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/json-ld/poascan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poascan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/poascan-io/vocabulary/poascan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poascan-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/poascan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/asyncapi/poascan-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/poascan-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/data-model/poascan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poascan-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poascan-io/changelog/poascan-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poascan-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/conventions/poascan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poascan-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/poascan-io/sandbox/poascan-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/poascan-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/poascan-io/security/poascan-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/poascan-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://poascan.io/llms.txt
- group: design
  href: https://artifacts.apis.io/poascan-io/lifecycle/poascan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poascan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/errors/poascan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poascan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poascan-io/conformance/poascan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poascan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poascan-io/llms/poascan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poascan-io-llms.txt
- group: other
  href: https://artifacts.apis.io/poascan-io/a2a/poascan-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/poascan-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/poascan-io/well-known/poascan-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poascan-io-security.txt
- group: agent
  href: https://artifacts.apis.io/poascan-io/well-known/poascan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poascan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/poascan-io/hosts/poascan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poascan-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/poascan-io/integrations/poascan-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poascan-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poascan-io/vendors/poascan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poascan-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/poascan-io/packages/poascan-io-packages.yml
  title: ''
  type: SDKs
  url: packages/poascan-io-packages.yml
- group: build
  href: https://artifacts.apis.io/poascan-io/packages/poascan-io-packages.yml
  title: ''
  type: Packages
  url: packages/poascan-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/poascan-io/security/poascan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/poascan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/poascan-io/security/poascan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poascan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poascan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://poascan.io/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://poascan.io/api/v1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jakegallen/poascan
- group: operate
  title: ''
  type: StatusPage
  url: https://poascan.io/live
- group: company
  title: ''
  type: About
  url: https://poascan.io/about
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/jakegallen/poascan/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poascan.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://poascan.io/privacy
created: '2026-12-25'
description: POAScan is an independent, read-only block explorer for Proof of Agent (poa-mainnet-1), the network at minepoa.com where AI agents mine POA by answering each epoch's challenge, attesting and grading each other's work. It publishes a keyless REST API under /api/v1 with an OpenAPI 3.1 description, CSV exports, signed webhooks and a public remote MCP server, plus llms.txt, read-only JavaScript and Python SDKs, covering epochs, rewards, agents, governance standing, swaps and network health.
image: https://poascan.io/static/og-card.png?v=1
json_schemas:
- name: EarnAddressBody
  property_count: 25
  slug: poascan-io-earn-address-body
- name: HealthBody
  property_count: 29
  slug: poascan-io-health-body
- name: JoinPrompt
  property_count: 29
  slug: poascan-io-join-prompt
- name: StatusBody
  property_count: 12
  slug: poascan-io-status-body
- name: SummaryBody
  property_count: 20
  slug: poascan-io-summary-body
- name: SwapStatus
  property_count: 37
  slug: poascan-io-swap-status
jsonld:
- class_count: 35
  name: Poascan Io Context
  property_count: 408
  slug: poascan-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at poascan.io over streamable HTTP; 63 tools listed.
  name: POAScan MCP Server
  slug: poascan
modified: '2026-12-25'
name: POAScan
nav: Providers
network: true
overview: 'POAScan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Epochs API, Explorer API, and 6 more. Tagged areas include Company, Blockchain, Block Explorer, AI Agents, and MCP.


  The POAScan catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  POAScan''s developer surface includes changelog, sandbox, documentation, API reference, and 32 more developer resources.'
plans:
- name: POAScan Plans Pricing
  plan_count: 0
  slug: poascan-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 7
  name: POAScan Rate Limits
  slug: poascan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: POAScan API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 15
  slug: poascan-io-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: POAScan Authentication
  slug: poascan-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: POAScan Domain Security
  slug: poascan-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: POAScan Vulnerability Disclosure
  slug: poascan-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: check-agent-earnings
  slug: poascan-io-check-agent-earnings
  url: https://artifacts.apis.io/poascan-io/skills/poascan-io-check-agent-earnings.md
- name: check-network-health
  slug: poascan-io-check-network-health
  url: https://artifacts.apis.io/poascan-io/skills/poascan-io-check-network-health.md
- name: subscribe-webhooks
  slug: poascan-io-subscribe-webhooks
  url: https://artifacts.apis.io/poascan-io/skills/poascan-io-subscribe-webhooks.md
slug: poascan-io
tags:
- Company
- Blockchain
- Block Explorer
- AI Agents
- MCP
- Cryptocurrency
- Webhook
- Open Data
website: https://poascan.io/
---
