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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: sigelo Agentic Access
  operation_count: 16
  slug: sigelo-io-agentic-access
  summary_line: 16 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: http://127.0.0.1:38090
  baseurl_source: declared
  description: The four verbs of MONERO.md §4.2 (`sigelo-wallet balance/receive/pay/history`), plus /bind for the harness.
  name: sigelo Agent API
  slug: sigelo-io-agent-api
- baseURL: http://127.0.0.1:38090
  baseurl_source: declared
  description: MONERO.md §4.1 step 8 — the second signature above `approval_above`.
  name: sigelo Approval API
  slug: sigelo-io-approval-api
- baseURL: http://127.0.0.1:38090
  baseurl_source: declared
  description: MONERO.md §4.3 — agents creating, funding and revoking agents under themselves.
  name: sigelo Delegation API
  slug: sigelo-io-delegation-api
- baseURL: http://127.0.0.1:38090
  baseurl_source: declared
  description: The Owner's signed change of an agent's limits (pause included) and signed read of every agent; no token.
  name: sigelo Owner API
  slug: sigelo-io-owner-api
- baseURL: http://127.0.0.1:38090
  baseurl_source: declared
  description: The caller's own budget, log and health.
  name: sigelo Read API
  slug: sigelo-io-read-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/sigelo-io/capabilities/sigelo-io-capability-edges.yml
  title: sigelo Business Capability Map
  type: CapabilityMap
  url: capabilities/sigelo-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sigelo-io/agentic-access/sigelo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigelo-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sigelo-io/rules/sigelo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sigelo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sigelo-io/json-ld/sigelo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sigelo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sigelo-io/vocabulary/sigelo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sigelo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sigelo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sigelo-io/data-model/sigelo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sigelo-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sigelo-io/changelog/sigelo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sigelo-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://sigelo.io/security.html
- group: operate
  href: https://artifacts.apis.io/sigelo-io/lifecycle/sigelo-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sigelo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sigelo-io/lifecycle/sigelo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sigelo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sigelo-io/errors/sigelo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigelo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigelo-io/conformance/sigelo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigelo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigelo-io/llms/sigelo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigelo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sigelo-io/mcp/sigelo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sigelo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sigelo-io/well-known/sigelo-io-sigelo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigelo-io-sigelo-security.txt
- group: auth
  href: https://artifacts.apis.io/sigelo-io/well-known/sigelo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigelo-io-security.txt
- group: agent
  href: https://artifacts.apis.io/sigelo-io/well-known/sigelo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigelo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigelo-io/hosts/sigelo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigelo-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sigelo-io/authentication/sigelo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigelo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sigelo-io/security/sigelo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sigelo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sigelo-io/security/sigelo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigelo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigelo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sigelo.io/index.md
- group: docs
  title: ''
  type: APIReference
  url: https://sigelo.io/spec.html
- group: start
  title: ''
  type: GettingStarted
  url: https://sigelo.io/adopt.html
- group: operate
  title: ''
  type: Support
  url: https://sigelo.io/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigelo.io/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/csigelo/sigelo
created: '2026-11-24'
description: Sigelo provides portable identity solutions for AI agents, enabling them to have verifiable, offline-checkable IDs without needing accounts or centralized authentication. Built as open‑source software under the MIT license, it includes tools for adopting, verifying, and spending identities, and integrates with a post‑office service (sigelo.ai) for secure message exchange. The platform aims to facilitate trust between autonomous agents by offering a decentralized, cryptographically‑secure identity card that can be audited publicly.
image: https://sigelo.io/brand/og.png
json_schemas:
- name: ApprovalNeeded
  property_count: 0
  slug: sigelo-io-approval-needed
- name: Error
  property_count: 3
  slug: sigelo-io-error
- name: PayRequest
  property_count: 5
  slug: sigelo-io-pay-request
- name: PolicyChange
  property_count: 9
  slug: sigelo-io-policy-change
- name: SpendApproval
  property_count: 12
  slug: sigelo-io-spend-approval
- name: SpendRefusal
  property_count: 12
  slug: sigelo-io-spend-refusal
jsonld:
- class_count: 22
  name: Sigelo Io Context
  property_count: 75
  slug: sigelo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at sigelo.io.
  name: sigelo MCP Server
  slug: sigelo-io-mcp-yml
modified: '2026-11-24'
name: sigelo
nav: Providers
network: true
overview: 'sigelo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Approval API, Delegation API, and 2 more. Tagged areas include Artificial Intelligence, Identity, Open Source, Decentralized, and Agents.


  The sigelo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  sigelo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, and 23 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: sigelo API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: sigelo-io-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: sigelo Authentication
  slug: sigelo-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: sigelo Domain Security
  slug: sigelo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: sigelo Vulnerability Disclosure
  slug: sigelo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: sigelo-io-delegate-fund-revoke
  slug: sigelo-io-delegate-fund-revoke
  url: https://artifacts.apis.io/sigelo-io/skills/sigelo-io-delegate-fund-revoke.md
- name: sigelo-io-owner-policy-update
  slug: sigelo-io-owner-policy-update
  url: https://artifacts.apis.io/sigelo-io/skills/sigelo-io-owner-policy-update.md
- name: sigelo-io-pay-and-check-balance
  slug: sigelo-io-pay-and-check-balance
  url: https://artifacts.apis.io/sigelo-io/skills/sigelo-io-pay-and-check-balance.md
slug: sigelo-io
tags:
- Artificial Intelligence
- Identity
- Open Source
- Decentralized
- Agents
website: https://sigelo.io/
---
