---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 2
  name: Notabene Agentic Access
  operation_count: 75
  slug: notabene-agentic-access
  summary_line: 75 operations · 50 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Travel-rule integration API for managing assets, chains, currencies, customers, jurisdictions, wallets, and transfers across the Notabene Network, including trust management, delegate tokens, and webh
  name: Notabene Node API (v2.1)
  slug: notabene-node-api-v21
- description: Legacy SafeTransact API covering authentication tokens, customers, transactions, transfers, rules, address book, webhooks, and jurisdictions. Being sunset in favour of v2/v2.1; no public OpenAPI docum
  name: Notabene SafeTransact (v1)
  slug: notabene-safetransact-v1
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Address Ownership API from Notabene, for address ownership.
  name: Notabene Address Ownership API
  slug: notabene-address-ownership-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Audit Log API from Notabene, for audit log.
  name: Notabene Audit Log API
  slug: notabene-audit-log-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The BaselineSecurity API from Notabene, for baselinesecurity.
  name: Notabene Baseline Security API
  slug: notabene-baselinesecurity-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Entities API from Notabene, for entities.
  name: Notabene Entities API
  slug: notabene-entities-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Entity API from Notabene, for entity.
  name: Notabene Entity API
  slug: notabene-entity-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Members API from Notabene, for members.
  name: Notabene Members API
  slug: notabene-members-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Network API from Notabene, for network.
  name: Notabene Network API
  slug: notabene-network-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: Endpoints for managing Personal Identifiable Information (PII)
  name: Notabene PII API
  slug: notabene-pii-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: Endpoints for managing relationships between entities
  name: Notabene Relationships API
  slug: notabene-relationships-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Transfer Checks API from Notabene, for transfer checks.
  name: Notabene Transfer Checks API
  slug: notabene-transfer-checks-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: The Transfer Operations API from Notabene, for transfer operations.
  name: Notabene Transfer Operations API
  slug: notabene-transfer-operations-api
- baseURL: https://api.eu1.notabene.id
  baseurl_source: declared
  description: Endpoints for managing transfers between entities
  name: Notabene Transfers API
  slug: notabene-transfers-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/notabene/agentic-access/notabene-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notabene-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/notabene/rate-limits/notabene-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notabene-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/notabene/plans/notabene-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notabene-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notabene/rules/notabene-rules.yml
  title: ''
  type: Spectral
  url: rules/notabene-rules.yml
- group: design
  href: https://artifacts.apis.io/notabene/json-ld/notabene-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notabene-context.jsonld
- group: design
  href: https://artifacts.apis.io/notabene/vocabulary/notabene-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notabene-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/notabene/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/notabene/data-model/notabene-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notabene-data-model.yml
- group: design
  href: https://artifacts.apis.io/notabene/components/notabene-components.yml
  title: ''
  type: Components
  url: components/notabene-components.yml
- group: build
  href: https://artifacts.apis.io/notabene/cli/notabene-cli.yml
  title: ''
  type: CLI
  url: cli/notabene-cli.yml
- group: operate
  href: https://artifacts.apis.io/notabene/changelog/notabene-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/notabene-changelog.yml
- group: design
  href: https://artifacts.apis.io/notabene/conventions/notabene-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/notabene-conventions.yml
- group: design
  href: https://artifacts.apis.io/notabene/conventions/notabene-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notabene-conventions.yml
- group: start
  href: https://artifacts.apis.io/notabene/sandbox/notabene-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/notabene-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://notabene.id/security
- group: auth
  href: https://artifacts.apis.io/notabene/authentication/notabene-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notabene-authentication.yml
- group: auth
  href: https://artifacts.apis.io/notabene/scopes/notabene-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/notabene-scopes.yml
- group: design
  href: https://artifacts.apis.io/notabene/lifecycle/notabene-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notabene-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/notabene/errors/notabene-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notabene-problem-types.yml
- group: design
  href: https://artifacts.apis.io/notabene/conformance/notabene-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notabene-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notabene/llms/notabene-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notabene-llms.txt
- group: build
  href: https://artifacts.apis.io/notabene/mcp/notabene-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/notabene-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/notabene/mcp/notabene-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notabene-mcp.yml
- group: agent
  href: https://artifacts.apis.io/notabene/well-known/notabene-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notabene-well-known.yml
- group: other
  href: https://artifacts.apis.io/notabene/hosts/notabene-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/notabene-hosts.yml
- group: other
  href: https://artifacts.apis.io/notabene/vendors/notabene-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/notabene-vendors.yml
- group: build
  href: https://artifacts.apis.io/notabene/packages/notabene-packages.yml
  title: ''
  type: SDKs
  url: packages/notabene-packages.yml
- group: build
  href: https://artifacts.apis.io/notabene/packages/notabene-packages.yml
  title: ''
  type: Packages
  url: packages/notabene-packages.yml
- group: company
  title: ''
  type: Website
  url: https://notabene.id
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devx.notabene.id
- group: docs
  title: ''
  type: Documentation
  url: https://doc.notabene.id
- group: company
  title: ''
  type: Blog
  url: https://notabene.id/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://notabene.id/pricing
- group: start
  title: ''
  type: SignUp
  url: https://notabene.id/sign-up-for-notabene
- group: start
  title: ''
  type: Login
  url: https://app.notabene.id/
- group: operate
  title: ''
  type: Support
  url: https://notabene.id/get-in-touch
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notabene.id/
- group: auth
  title: ''
  type: Security
  url: https://notabene.id/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notabene.id/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notabene.id/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notabene-id
- group: auth
  href: https://artifacts.apis.io/notabene/security/notabene-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/notabene-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/notabene/security/notabene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notabene-domain-security.yml
created: '2026-12-23'
description: Notabene provides a compliance and transaction-authorization platform for crypto and stablecoin payments, offering regulated financial institutions, exchanges, custodians, payment providers, and banks the infrastructure to meet the FATF Travel Rule, verify counterparties before funds move, and settle stablecoin payments across jurisdictions. The platform spans an open Transaction Authorization Protocol (TAP), the Notabene Network of regulated counterparties, Notabene Transact for pre-transaction authorization workflows, and Notabene Flow for stablecoin push, pull, and recurring payments.
image: https://cdn.prod.website-files.com/63e601645c92302d9c7f88fc/68d9f25a0c3e545bc1e6c655_Notabene%20Homepage.png
json_schemas:
- name: Agent
  property_count: 7
  slug: notabene-agent
- name: AssessTransferBody
  property_count: 6
  slug: notabene-assess-transfer-body
- name: CreateDelegateTokenBody
  property_count: 5
  slug: notabene-create-delegate-token-body
- name: IVMS101Input
  property_count: 3
  slug: notabene-ivms101-input
- name: SimpleTransferBody
  property_count: 15
  slug: notabene-simple-transfer-body
- name: SimpleTransferOutput
  property_count: 7
  slug: notabene-simple-transfer-output
jsonld:
- class_count: 50
  name: Notabene Context
  property_count: 110
  slug: notabene-context
layout: provider
mcp_servers:
- description: Remote MCP server at devx.notabene.id; 2 tools listed.
  name: Notabene Travel Rule Integration
  slug: notabene-travel-rule-integration
modified: '2026-12-25'
name: Notabene
nav: Providers
network: true
overview: 'Notabene publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Node API (v2.1), Address Ownership API, Audit Log API, and 11 more. Tagged areas include Company, Crypto Compliance, Travel Rule, Stablecoin Payments, and Transaction Authorization.


  The Notabene catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Notabene''s developer surface includes CLI, changelog, sandbox, authentication, documentation, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Notabene Plans Pricing
  plan_count: 2
  slug: notabene-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Notabene Rate Limits
  slug: notabene-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Notabene API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: notabene-rules
scopes:
- name: Notabene Scopes
  scope_count: 22
  slug: notabene-scopes
  summary_line: 22 scopes
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 19.5
      score: 38.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.01
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Notabene Authentication
  slug: notabene-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Notabene Domain Security
  slug: notabene-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Notabene Trust Center
  slug: notabene-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 5
skills:
- name: authorize-travel-rule-transfer
  slug: notabene-authorize-travel-rule-transfer
  url: https://artifacts.apis.io/notabene/skills/notabene-authorize-travel-rule-transfer.md
- name: discover-vasp-counterparty
  slug: notabene-discover-vasp-counterparty
  url: https://artifacts.apis.io/notabene/skills/notabene-discover-vasp-counterparty.md
- name: export-and-audit-transfers
  slug: notabene-export-and-audit-transfers
  url: https://artifacts.apis.io/notabene/skills/notabene-export-and-audit-transfers.md
- name: manage-counterparty-relationships
  slug: notabene-manage-counterparty-relationships
  url: https://artifacts.apis.io/notabene/skills/notabene-manage-counterparty-relationships.md
- name: resolve-flagged-transfer
  slug: notabene-resolve-flagged-transfer
  url: https://artifacts.apis.io/notabene/skills/notabene-resolve-flagged-transfer.md
slug: notabene
tags:
- Company
- Crypto Compliance
- Travel Rule
- Stablecoin Payments
- Transaction Authorization
- Digital Assets
- Blockchain
- Regulations
website: https://notabene.id
---
