---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 66.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Straddle Agentic Access
  operation_count: 103
  slug: straddle-agentic-access
  summary_line: 103 operations · 60 acting
api_count: 1
apis:
- description: Hosted remote MCP server that lets coding agents discover Straddle API operations, inspect account context, run masked reads in Sandbox and Production, and run allowlisted writes in Sandbox only. Auth
  name: Straddle API MCP
  slug: straddle-api-mcp
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Accounts represent businesses using Straddle through your platform. Each account must complete automated verification before processing payments. Use accounts to manage your users' payment capabilitie
  name: Straddle Accounts API
  slug: straddle-accounts-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The Balance Activity API from Straddle, for balance activity.
  name: Straddle Balance Activity API
  slug: straddle-balance-activity-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The Balances API from Straddle, for balances.
  name: Straddle Balances API
  slug: straddle-balances-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The BalanceSweeps API from Straddle, for balancesweeps.
  name: Straddle Balance Sweeps API
  slug: straddle-balancesweeps-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The BalanceTransfers API from Straddle, for balancetransfers.
  name: Straddle Balance Transfers API
  slug: straddle-balancetransfers-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Bridge provides a comprehensive suite of tools for connecting customer bank accounts. Use it to generate secure widget sessions for instant account verification, accept tokens from major providers lik
  name: Straddle Bridge API
  slug: straddle-bridge-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The BridgeSessionsV1 API from Straddle, for bridgesessionsv1.
  name: Straddle Bridge Sessions V1 API
  slug: straddle-bridgesessionsv1-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Capabilities enable specific features and services for an Account. Use capability requests to unlock higher processing limits, new payment types, or additional platform features as your users' busines
  name: Straddle Capability Requests API
  slug: straddle-capabilityrequests-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Charges represent attempts to debit money from a customer's bank account using a Paykey. Each charge includes automatic balance verification, real-time fraud screening, and multi-rail optimization and
  name: Straddle Charge API
  slug: straddle-charge-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Customers represent the end users who send or receive payments through your integration. Each customer undergoes automatic identity verification and fraud screening upon creation. Use customers to tra
  name: Straddle Customers API
  slug: straddle-customers-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Funding events represent all money movement between Straddle and an Account's external bank accounts. They are automatically generated when charges settle or payouts are initiated. Each event provides
  name: Straddle Funding Events API
  slug: straddle-funding-events-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Linked bank accounts connect your platform users' external bank accounts to Straddle for settlements and payment funding. Each linked account undergoes automated verification and continuous monitoring
  name: Straddle Linked Bank Accounts API
  slug: straddle-linkedbankaccounts-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Organizations are a powerful feature in Straddle that allow you to manage multiple accounts under a single umbrella. This hierarchical structure is particularly useful for businesses with complex oper
  name: Straddle Organizations API
  slug: straddle-organizations-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Paykeys are secure tokens that link verified customer identities to their bank accounts. Each Paykey includes built-in balance checking, fraud detection through LSTM machine learning models, and can b
  name: Straddle Paykeys API
  slug: straddle-paykeys-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Payments provide endpoints to filter both Charges and Payouts with multiple different parameters.
  name: Straddle Payments API
  slug: straddle-payments-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Payouts represent transfers from Straddle to customer bank accounts. Create payouts to handle disbursements, process refunds, or manage marketplace settlements. Use payouts to send money quickly and s
  name: Straddle Payout API
  slug: straddle-payout-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The Plans API from Straddle, for plans.
  name: Straddle Plans API
  slug: straddle-plans-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The Reports API from Straddle, for reports.
  name: Straddle Reports API
  slug: straddle-reports-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: Representatives are individuals who have legal authority or significant responsibility within a business entity associated with a Straddle account. Each representative undergoes automated verification
  name: Straddle Representatives API
  slug: straddle-representatives-api
- baseURL: https://production.straddle.com
  baseurl_source: declared
  description: The Subscriptions API from Straddle, for subscriptions.
  name: Straddle Subscriptions API
  slug: straddle-subscriptions-api
- baseURL: https://mcp.straddle.com/mcp
  baseurl_source: declared
  description: The Account Settings API from Straddle, for account settings.
  name: Straddle Account Settings API
  slug: straddle-account-settings-api
artifact_total: 44
asyncapis:
- description: ''
  name: Straddle Webhooks
  slug: straddle-webhooks
common:
- group: other
  href: https://artifacts.apis.io/straddle/overlays/straddle-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/straddle-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/straddle/agentic-access/straddle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/straddle-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/straddle/plans/straddle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/straddle-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/straddle/rules/straddle-rules.yml
  title: ''
  type: Spectral
  url: rules/straddle-rules.yml
- group: design
  href: https://artifacts.apis.io/straddle/json-ld/straddle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/straddle-context.jsonld
- group: design
  href: https://artifacts.apis.io/straddle/vocabulary/straddle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/straddle-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/straddle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/straddle/asyncapi/straddle-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/straddle-webhooks.yml
- group: design
  href: https://artifacts.apis.io/straddle/data-model/straddle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/straddle-data-model.yml
- group: design
  href: https://artifacts.apis.io/straddle/components/straddle-components.yml
  title: ''
  type: Components
  url: components/straddle-components.yml
- group: build
  href: https://artifacts.apis.io/straddle/cli/straddle-cli.yml
  title: ''
  type: CLI
  url: cli/straddle-cli.yml
- group: operate
  href: https://artifacts.apis.io/straddle/changelog/straddle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/straddle-changelog.yml
- group: design
  href: https://artifacts.apis.io/straddle/conventions/straddle-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/straddle-conventions.yml
- group: design
  href: https://artifacts.apis.io/straddle/conventions/straddle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/straddle-conventions.yml
- group: start
  href: https://artifacts.apis.io/straddle/sandbox/straddle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/straddle-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.straddle.com/
- group: auth
  href: https://artifacts.apis.io/straddle/authentication/straddle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/straddle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/straddle/scopes/straddle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/straddle-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.straddle.com
- group: design
  href: https://artifacts.apis.io/straddle/lifecycle/straddle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/straddle-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/straddle/errors/straddle-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/straddle-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/straddle/errors/straddle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/straddle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/straddle/conformance/straddle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/straddle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/straddle/llms/straddle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/straddle-llms.txt
- group: other
  href: https://artifacts.apis.io/straddle/a2a/straddle-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/straddle-a2a.yml
- group: build
  href: https://artifacts.apis.io/straddle/mcp/straddle-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/straddle-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/straddle/mcp/straddle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/straddle-mcp.yml
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-sandbox-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-production-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-production-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-irp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-irp-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-api-security.txt
- group: auth
  href: https://artifacts.apis.io/straddle/well-known/straddle-agentpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/straddle-agentpay-security.txt
- group: agent
  href: https://artifacts.apis.io/straddle/well-known/straddle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/straddle-well-known.yml
- group: other
  href: https://artifacts.apis.io/straddle/hosts/straddle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/straddle-hosts.yml
- group: build
  href: https://artifacts.apis.io/straddle/integrations/straddle-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/straddle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/straddle/vendors/straddle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/straddle-vendors.yml
- group: build
  href: https://artifacts.apis.io/straddle/packages/straddle-packages.yml
  title: ''
  type: SDKs
  url: packages/straddle-packages.yml
- group: build
  href: https://artifacts.apis.io/straddle/packages/straddle-packages.yml
  title: ''
  type: Packages
  url: packages/straddle-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://straddle.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://straddle.com/glossary/sandbox
- group: auth
  href: https://artifacts.apis.io/straddle/security/straddle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/straddle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/straddle/security/straddle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/straddle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/straddle/security/straddle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/straddle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://straddle.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.straddle.com/guides/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.straddle.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.straddle.com/guides/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.straddle.com/developer-tools/overview
- group: company
  title: ''
  type: Blog
  url: https://straddle.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://straddle.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://straddle.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://straddle.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://help.straddle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/straddle-build
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/straddleio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.straddle.com/legal/straddle-services-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.straddle.com/legal/privacy-policy
created: '2026-12-23'
description: Straddle is a US pay-by-bank platform that combines identity verification (KYC, KYB and sanctions screening), open-banking bank linking (Bridge), ACH and Same Day ACH payments (Pay by Bank), real-time fraud monitoring (Watchtower), a ledger and reconciliation engine, and white-label embedded payments for SaaS platforms and marketplaces (Embed) behind one REST API. It ships official SDKs, a CLI, hosted MCP servers and agent skills for coding agents.
image: https://straddle.com/og/home.png?v=17d743a2
json_schemas:
- name: CreateChargeV1Request
  property_count: 10
  slug: straddle-create-charge-v1-request
- name: CreateCustomerV1Request
  property_count: 10
  slug: straddle-create-customer-v1-request
- name: CreateRepresentativeV1Request
  property_count: 10
  slug: straddle-create-representative-v1-request
- name: CreateSubscriptionV1Request
  property_count: 15
  slug: straddle-create-subscription-v1-request
- name: UpdatePlanV1Request
  property_count: 5
  slug: straddle-update-plan-v1-request
- name: UpdateSubscriptionV1Request
  property_count: 8
  slug: straddle-update-subscription-v1-request
jsonld:
- class_count: 120
  name: Straddle Context
  property_count: 172
  slug: straddle-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.straddle.com requiring OAuth; 5 tools listed.
  name: Straddle API MCP (straddle-api)
  slug: straddle-api-mcp-straddle-api
modified: '2026-12-24'
name: Straddle
nav: Providers
network: true
overview: 'Straddle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Accounts API, Balance Activity API, Balances API, and 19 more. Tagged areas include Company, Payments, ACH, Pay by Bank, and Open Banking.


  The Straddle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Straddle''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 54 more developer resources.'
plans:
- name: Straddle Plans Pricing
  plan_count: 4
  slug: straddle-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Straddle Rate Limits
  slug: straddle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Straddle API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 10
  slug: straddle-rules
scopes:
- name: Straddle Scopes
  scope_count: 1
  slug: straddle-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 20.4
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.68
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.6
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 37.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Straddle Authentication
  slug: straddle-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Straddle Domain Security
  slug: straddle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Straddle Vulnerability Disclosure
  slug: straddle-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Straddle Trust Center
  slug: straddle-trust-center
  summary_line: SOC 2, CSA STAR
skill_count: 4
skills:
- name: straddle-collect-bank-payment
  slug: straddle-collect-bank-payment
  url: https://artifacts.apis.io/straddle/skills/straddle-collect-bank-payment.md
- name: straddle-onboard-platform-account
  slug: straddle-onboard-platform-account
  url: https://artifacts.apis.io/straddle/skills/straddle-onboard-platform-account.md
- name: straddle-reconcile-funding
  slug: straddle-reconcile-funding
  url: https://artifacts.apis.io/straddle/skills/straddle-reconcile-funding.md
- name: straddle-send-payout
  slug: straddle-send-payout
  url: https://artifacts.apis.io/straddle/skills/straddle-send-payout.md
slug: straddle
tags:
- Company
- Payments
- ACH
- Pay by Bank
- Open Banking
- Identity Verification
- KYC
- Fraud Prevention
- Embedded Payments
- Fintech
website: https://straddle.com
---
