---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 4
  name: AccountingKit Agentic Access
  operation_count: 76
  slug: accountingkit-dev-agentic-access
  summary_line: 76 operations · 48 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Attachments API from AccountingKit, for attachments.
  name: AccountingKit Attachments API
  slug: accountingkit-dev-attachments-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Authentication API from AccountingKit, for authentication.
  name: AccountingKit Authentication API
  slug: accountingkit-dev-authentication-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Automations API from AccountingKit, for automations.
  name: AccountingKit Automations API
  slug: accountingkit-dev-automations-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Connections API from AccountingKit, for connections.
  name: AccountingKit Connections API
  slug: accountingkit-dev-connections-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Health API from AccountingKit, for health.
  name: AccountingKit Health API
  slug: accountingkit-dev-health-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The MCP API from AccountingKit, for mcp.
  name: AccountingKit MCP API
  slug: accountingkit-dev-mcp-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Operations API from AccountingKit, for operations.
  name: AccountingKit Operations API
  slug: accountingkit-dev-operations-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Provider Actions API from AccountingKit, for provider actions.
  name: AccountingKit Provider Actions API
  slug: accountingkit-dev-provider-actions-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Reports API from AccountingKit, for reports.
  name: AccountingKit Reports API
  slug: accountingkit-dev-reports-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Resources API from AccountingKit, for resources.
  name: AccountingKit Resources API
  slug: accountingkit-dev-resources-api
- baseURL: https://api.accountingkit.dev
  baseurl_source: declared
  description: The Webhooks API from AccountingKit, for webhooks.
  name: AccountingKit Webhooks API
  slug: accountingkit-dev-webhooks-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/accountingkit-dev/agentic-access/accountingkit-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accountingkit-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/accountingkit-dev/rate-limits/accountingkit-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accountingkit-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accountingkit-dev/plans/accountingkit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accountingkit-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/rules/accountingkit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/accountingkit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/json-ld/accountingkit-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/accountingkit-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/vocabulary/accountingkit-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/accountingkit-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/accountingkit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/data-model/accountingkit-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accountingkit-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/components/accountingkit-dev-components.yml
  title: ''
  type: Components
  url: components/accountingkit-dev-components.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/conventions/accountingkit-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/accountingkit-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/conventions/accountingkit-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accountingkit-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/accountingkit-dev/sandbox/accountingkit-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/accountingkit-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/accountingkit-dev/scopes/accountingkit-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/accountingkit-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/lifecycle/accountingkit-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accountingkit-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/errors/accountingkit-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accountingkit-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accountingkit-dev/conformance/accountingkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accountingkit-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/accountingkit-dev/overlays/accountingkit-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accountingkit-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/accountingkit-dev/llms/accountingkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accountingkit-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/accountingkit-dev/llms/accountingkit-dev-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accountingkit-dev-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/accountingkit-dev/mcp/accountingkit-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/accountingkit-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/accountingkit-dev/mcp/accountingkit-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/accountingkit-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/accountingkit-dev/well-known/accountingkit-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/accountingkit-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/accountingkit-dev/well-known/accountingkit-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accountingkit-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/accountingkit-dev/hosts/accountingkit-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/accountingkit-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/accountingkit-dev/integrations/accountingkit-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/accountingkit-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/accountingkit-dev/vendors/accountingkit-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/accountingkit-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/accountingkit-dev/packages/accountingkit-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/accountingkit-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/accountingkit-dev/packages/accountingkit-dev-packages.yml
  title: ''
  type: Packages
  url: packages/accountingkit-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/accountingkit-dev/authentication/accountingkit-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accountingkit-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/accountingkit-dev/security/accountingkit-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accountingkit-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accountingkit-dev/security/accountingkit-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accountingkit-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accountingkit-dev/security/accountingkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accountingkit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accountingkit.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.accountingkit.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.accountingkit.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.accountingkit.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://accountingkit.dev/#pricing
- group: operate
  title: ''
  type: Support
  url: https://accountingkit.dev/contact/
- group: company
  title: ''
  type: Blog
  url: https://accountingkit.dev/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accountingkit
- group: start
  title: ''
  type: SignUp
  url: https://app.accountingkit.dev/auth/login
- group: auth
  title: ''
  type: Security
  url: https://accountingkit.dev/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://accountingkit.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accountingkit.dev/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://accountingkit.dev/llms.txt
created: '2026-12-24'
description: AccountingKit provides a unified accounting API and MCP server that lets SaaS platforms and AI agents read and write data in their customers' accounting systems, including QuickBooks Online, Xero, Oracle NetSuite, Sage Intacct, FreshBooks, Wave, Zoho Books and Odoo. It normalizes contacts, invoices, quotes, payments, bills, expenses, accounts and tax rates, returns financial statement reports, and emits signed webhooks for events such as invoice payment status changes.
image: https://accountingkit.dev/og.png
json_schemas:
- name: CashFlowResponse
  property_count: 12
  slug: accountingkit-dev-cash-flow-response
- name: HoldedWrite
  property_count: 0
  slug: accountingkit-dev-holded-write
- name: OdooWrite
  property_count: 0
  slug: accountingkit-dev-odoo-write
- name: PennylaneWrite
  property_count: 0
  slug: accountingkit-dev-pennylane-write
- name: ProfitAndLossResponse
  property_count: 11
  slug: accountingkit-dev-profit-and-loss-response
- name: ZohoBooksWrite
  property_count: 0
  slug: accountingkit-dev-zoho-books-write
jsonld:
- class_count: 91
  name: Accountingkit Dev Context
  property_count: 358
  slug: accountingkit-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.accountingkit.dev.
  name: AccountingKit MCP servers
  slug: accountingkit-mcp-servers
modified: '2026-12-24'
name: AccountingKit
nav: Providers
network: true
overview: 'AccountingKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Attachments API, Authentication API, Automations API, and 8 more. Tagged areas include Company, Accounting, Unified API, Invoicing, and MCP.


  The AccountingKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AccountingKit''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, support, and 38 more developer resources.'
plans:
- name: AccountingKit Plans Pricing
  plan_count: 6
  slug: accountingkit-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: AccountingKit Rate Limits
  slug: accountingkit-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AccountingKit API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 8
  slug: accountingkit-dev-rules
scopes:
- name: AccountingKit Scopes
  scope_count: 2
  slug: accountingkit-dev-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.78
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: AccountingKit Authentication
  slug: accountingkit-dev-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: AccountingKit Domain Security
  slug: accountingkit-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AccountingKit Vulnerability Disclosure
  slug: accountingkit-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AccountingKit Trust Center
  slug: accountingkit-dev-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: create-invoice-idempotently
  slug: accountingkit-dev-create-invoice-idempotently
  url: https://artifacts.apis.io/accountingkit-dev/skills/accountingkit-dev-create-invoice-idempotently.md
- name: accountingkit-api
  slug: accountingkit-dev-provider-accountingkit-api
  url: https://artifacts.apis.io/accountingkit-dev/skills/accountingkit-dev-provider-accountingkit-api.md
- name: accountingkit
  slug: accountingkit-dev-provider-accountingkit
  url: https://artifacts.apis.io/accountingkit-dev/skills/accountingkit-dev-provider-accountingkit.md
- name: provision-sandbox-and-read-invoices
  slug: accountingkit-dev-provision-sandbox-and-read-invoices
  url: https://artifacts.apis.io/accountingkit-dev/skills/accountingkit-dev-provision-sandbox-and-read-invoices.md
- name: pull-financial-reports
  slug: accountingkit-dev-pull-financial-reports
  url: https://artifacts.apis.io/accountingkit-dev/skills/accountingkit-dev-pull-financial-reports.md
- name: receive-signed-webhooks
  slug: accountingkit-dev-receive-signed-webhooks
  url: https://artifacts.apis.io/accountingkit-dev/skills/accountingkit-dev-receive-signed-webhooks.md
slug: accountingkit-dev
tags:
- Company
- Accounting
- Unified API
- Invoicing
- MCP
- Financial Data
- Integration
- Software-as-a-Service
website: https://accountingkit.dev/
---
