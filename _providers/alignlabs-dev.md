---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Align Agentic Access
  operation_count: 54
  slug: alignlabs-dev-agentic-access
  summary_line: 54 operations · 29 acting
api_count: 2
apis:
- description: Free, read-only remote MCP server (Streamable HTTP, no API key) with tools for indicative stablecoin rates, off-ramp planning, live network fees, IBAN checks, payment rail holidays, the MiCA e-money t
  name: Align MCP Server
  slug: mcp
- description: Remote MCP server that, after the person signs in with their Align login over OAuth, reads one verified Align account (balances, transactions, invoices, bills, masked recipients) and, with permission,
  name: Align Account MCP Server
  slug: account-mcp
- description: Documentation search MCP server for the Align API docs, advertised on every docs page, letting agents search and read the developer documentation.
  name: Align API Docs MCP Server
  slug: docs-mcp
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Accounts API API from Align, for accounts api.
  name: Align Accounts API
  slug: alignlabs-dev-accounts-api-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Cross Chain Transfers API API from Align, for cross chain transfers api.
  name: Align Cross Chain Transfers API
  slug: alignlabs-dev-cross-chain-transfers-api-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Customers API API from Align, for customers api.
  name: Align Customers API
  slug: alignlabs-dev-customers-api-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Developer API API from Align, for developer api.
  name: Align Developer API
  slug: alignlabs-dev-developer-api-api
- baseURL: https://alignlabs.dev
  baseurl_source: declared
  description: The Eligibility API from Align, for eligibility.
  name: Align Eligibility API
  slug: alignlabs-dev-eligibility-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The External Accounts API API from Align, for external accounts api.
  name: Align External Accounts API
  slug: alignlabs-dev-external-accounts-api-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Files API API from Align, for files api.
  name: Align Files API
  slug: alignlabs-dev-files-api-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Offramp API API from Align, for offramp api.
  name: Align Offramp API
  slug: alignlabs-dev-offramp-api-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Onramp API API from Align, for onramp api.
  name: Align Onramp API
  slug: alignlabs-dev-onramp-api-api
- baseURL: https://alignlabs.dev
  baseurl_source: declared
  description: The Stablecoin Cost Index API from Align, for stablecoin cost index.
  name: Align Stablecoin Cost Index API
  slug: alignlabs-dev-stablecoin-cost-index-api
- baseURL: https://alignlabs.dev
  baseurl_source: declared
  description: The Stablecoin Fees API from Align, for stablecoin fees.
  name: Align Stablecoin Fees API
  slug: alignlabs-dev-stablecoin-fees-api
- baseURL: https://api.alignlabs.dev
  baseurl_source: declared
  description: The Virtual Accounts API API from Align, for virtual accounts api.
  name: Align Virtual Accounts API
  slug: alignlabs-dev-virtual-accounts-api-api
artifact_total: 37
asyncapis:
- description: ''
  name: Alignlabs Dev Webhooks
  slug: alignlabs-dev-webhooks
common:
- group: company
  title: ''
  type: Newsroom
  url: https://alignlabs.dev/press
- group: agent
  href: https://artifacts.apis.io/alignlabs-dev/agentic-access/alignlabs-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alignlabs-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/alignlabs-dev/plans/alignlabs-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alignlabs-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/rules/alignlabs-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/alignlabs-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/json-ld/alignlabs-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alignlabs-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/vocabulary/alignlabs-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alignlabs-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alignlabs-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/asyncapi/alignlabs-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alignlabs-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/data-model/alignlabs-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alignlabs-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/conventions/alignlabs-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alignlabs-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/conventions/alignlabs-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alignlabs-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alignlabs-dev/security/alignlabs-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alignlabs-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alignlabs-dev/scopes/alignlabs-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alignlabs-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/lifecycle/alignlabs-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alignlabs-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/errors/alignlabs-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alignlabs-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alignlabs-dev/conformance/alignlabs-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alignlabs-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/alignlabs-dev/overlays/alignlabs-dev-align-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alignlabs-dev-align-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alignlabs-dev/llms/alignlabs-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alignlabs-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/alignlabs-dev/llms/alignlabs-dev-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alignlabs-dev-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/alignlabs-dev/mcp/alignlabs-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alignlabs-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alignlabs-dev/mcp/alignlabs-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alignlabs-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alignlabs-dev/well-known/alignlabs-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alignlabs-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/alignlabs-dev/hosts/alignlabs-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alignlabs-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/alignlabs-dev/vendors/alignlabs-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alignlabs-dev-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://alignlabs.dev/trust
- group: auth
  href: https://artifacts.apis.io/alignlabs-dev/authentication/alignlabs-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alignlabs-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alignlabs-dev/security/alignlabs-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alignlabs-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alignlabs.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alignlabs.dev/connect
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alignlabs.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alignlabs.dev/align-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alignlabs.dev/guides/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://alignlabs.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pay.alignlabs.dev/signup
- group: start
  title: ''
  type: Login
  url: https://pay.alignlabs.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.alignlabs.dev/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.alignlabs.dev/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://alignlabs.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://alignlabs.dev/guides
- group: company
  title: ''
  type: BlogRSS
  url: https://alignlabs.dev/feed.xml
- group: company
  title: ''
  type: Twitter
  url: https://x.com/AlignPayments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alignpayments/
- group: start
  title: ''
  type: Console
  url: https://dashboard.alignlabs.dev/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pay.alignlabs.dev/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://pay.alignlabs.dev/privacy
- group: learn
  title: ''
  type: DecisionRecourse
  url: https://pay.alignlabs.dev/privacy
created: '2026-12-24'
description: 'Align (Align Payments Ltd., Toronto, a FINTRAC-registered money services business) gives businesses a stablecoin-based account with named USD, EUR, GBP and AED account details, local bank rails (ACH, Fedwire, FedNow, SWIFT, SEPA, Faster Payments, UAE IPP/UAEFTS) and USDC/USDT in and out across major blockchains. AlignConnect exposes the same infrastructure as a REST API for fintechs, marketplaces, payment platforms and payroll providers: customers and KYC/KYB, virtual accounts, fiat-to-stablecoin on-ramp, stablecoin-to-fiat off-ramp, cross-chain transfers, accounts and webhooks. Align also publishes free open data JSON, a public read-only MCP server and an OAuth MCP server for a person''s own Align account.'
image: https://alignlabs.dev/og-image.png
json_schemas:
- name: CreateExternalAccountBodyModel
  property_count: 0
  slug: alignlabs-dev-create-external-account-body-model
- name: CreateOfframpResponseSuccessModel
  property_count: 11
  slug: alignlabs-dev-create-offramp-response-success-model
- name: CreateOnrampResponseSuccessModel
  property_count: 11
  slug: alignlabs-dev-create-onramp-response-success-model
- name: CreateVAResponseSuccessModel
  property_count: 7
  slug: alignlabs-dev-create-varesponse-success-model
- name: ExternalAccountModel
  property_count: 0
  slug: alignlabs-dev-external-account-model
- name: GetAllOfframpTransfersResponseModel
  property_count: 1
  slug: alignlabs-dev-get-all-offramp-transfers-response-model
jsonld:
- class_count: 53
  name: Alignlabs Dev Context
  property_count: 105
  slug: alignlabs-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at alignlabs.dev; 9 tools listed.
  name: Align MCP Server
  slug: align
modified: '2026-12-24'
name: Align
nav: Providers
network: true
overview: 'Align publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Cross Chain Transfers API, Customers API, and 12 more. Tagged areas include Company, Payments, Stablecoins, Cross-Border Payments, and Virtual Accounts.


  The Align catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Align''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 39 more developer resources.'
plans:
- name: Align Plans Pricing
  plan_count: 1
  slug: alignlabs-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Align Rate Limits
  slug: alignlabs-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Align API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 9
  slug: alignlabs-dev-rules
scopes:
- name: Align Scopes
  scope_count: 3
  slug: alignlabs-dev-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.32
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 69.8
    discoverability: 86.7
    operational_transparency: 7.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Align Authentication
  slug: alignlabs-dev-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Align Domain Security
  slug: alignlabs-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Align Trust Center
  slug: alignlabs-dev-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: align-payments-data
  slug: alignlabs-dev-align-payments-data
  url: https://artifacts.apis.io/alignlabs-dev/skills/alignlabs-dev-align-payments-data.md
- name: align-site-content
  slug: alignlabs-dev-align-site-content
  url: https://artifacts.apis.io/alignlabs-dev/skills/alignlabs-dev-align-site-content.md
- name: alignlabs-dev-customer-onboarding
  slug: alignlabs-dev-customer-onboarding
  url: https://artifacts.apis.io/alignlabs-dev/skills/alignlabs-dev-customer-onboarding.md
- name: alignlabs-dev-fiat-onramp
  slug: alignlabs-dev-fiat-onramp
  url: https://artifacts.apis.io/alignlabs-dev/skills/alignlabs-dev-fiat-onramp.md
- name: alignlabs-dev-stablecoin-offramp
  slug: alignlabs-dev-stablecoin-offramp
  url: https://artifacts.apis.io/alignlabs-dev/skills/alignlabs-dev-stablecoin-offramp.md
slug: alignlabs-dev
tags:
- Company
- Payments
- Stablecoins
- Cross-Border Payments
- Virtual Accounts
- On-Ramp
- Off-Ramp
- Fintech
- MCP
website: https://alignlabs.dev/
---
