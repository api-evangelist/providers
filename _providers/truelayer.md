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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: TrueLayer Agentic Access
  operation_count: 13
  slug: truelayer-agentic-access
  summary_line: 13 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The TrueLayer Data API provides access to bank account data including account information, balances, transactions, identity verification, and standing orders. Used for account verification, affordabil
  name: TrueLayer Data API
  slug: data-api
- baseURL: https://api.truelayer.com
  baseurl_source: declared
  description: Variable recurring payment mandates
  name: TrueLayer Mandates API
  slug: truelayer-mandates-api
- baseURL: https://api.truelayer.com
  baseurl_source: declared
  description: Merchant account management and balance
  name: TrueLayer Merchant Accounts API
  slug: truelayer-merchant-accounts-api
- baseURL: https://api.truelayer.com
  baseurl_source: declared
  description: Create and manage individual bank payments
  name: TrueLayer Payments API
  slug: truelayer-payments-api
- baseURL: https://api.truelayer.com
  baseurl_source: declared
  description: Payments from merchant accounts to users
  name: TrueLayer Payouts API
  slug: truelayer-payouts-api
- baseURL: https://api.truelayer.com
  baseurl_source: declared
  description: Refund payments back to users
  name: TrueLayer Refunds API
  slug: truelayer-refunds-api
artifact_total: 36
asyncapis:
- description: ''
  name: Truelayer Webhooks
  slug: truelayer-webhooks
collections:
- collection_type: postman
  name: TrueLayer Payments Mandates API
  slug: postman-truelayer-mandates-api
- collection_type: postman
  name: TrueLayer Payments Mandates Merchant Accounts API
  slug: postman-truelayer-merchant-accounts-api
- collection_type: postman
  name: TrueLayer Mandates Payments API
  slug: postman-truelayer-payments-api
- collection_type: postman
  name: TrueLayer Payments Mandates Payouts API
  slug: postman-truelayer-payouts-api
- collection_type: postman
  name: TrueLayer Payments Mandates Refunds API
  slug: postman-truelayer-refunds-api
- collection_type: open
  name: TrueLayer Payments Mandates API
  slug: open-truelayer-mandates-api
- collection_type: open
  name: TrueLayer Payments Mandates Merchant Accounts API
  slug: open-truelayer-merchant-accounts-api
- collection_type: open
  name: TrueLayer Mandates Payments API
  slug: open-truelayer-payments-api
- collection_type: open
  name: TrueLayer Payments API
  slug: open-truelayer-payments
- collection_type: open
  name: TrueLayer Payments Mandates Payouts API
  slug: open-truelayer-payouts-api
- collection_type: open
  name: TrueLayer Payments Mandates Refunds API
  slug: open-truelayer-refunds-api
common:
- group: design
  href: https://artifacts.apis.io/truelayer/rules/truelayer-rules.yml
  title: ''
  type: Spectral
  url: rules/truelayer-rules.yml
- group: design
  href: https://artifacts.apis.io/truelayer/rules/truelayer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/truelayer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/truelayer/json-ld/truelayer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truelayer-context.jsonld
- group: design
  href: https://artifacts.apis.io/truelayer/vocabulary/truelayer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truelayer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/truelayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/truelayer/asyncapi/truelayer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truelayer-webhooks.yml
- group: design
  href: https://artifacts.apis.io/truelayer/data-model/truelayer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truelayer-data-model.yml
- group: design
  href: https://artifacts.apis.io/truelayer/conventions/truelayer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/truelayer-conventions.yml
- group: design
  href: https://artifacts.apis.io/truelayer/conventions/truelayer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truelayer-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.truelayer.com/
- group: design
  href: https://artifacts.apis.io/truelayer/lifecycle/truelayer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truelayer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truelayer/errors/truelayer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truelayer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truelayer/conformance/truelayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truelayer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truelayer/llms/truelayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truelayer-llms.txt
- group: auth
  href: https://artifacts.apis.io/truelayer/well-known/truelayer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truelayer-security.txt
- group: agent
  href: https://artifacts.apis.io/truelayer/well-known/truelayer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truelayer-well-known.yml
- group: other
  href: https://artifacts.apis.io/truelayer/hosts/truelayer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truelayer-hosts.yml
- group: build
  href: https://artifacts.apis.io/truelayer/integrations/truelayer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/truelayer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/truelayer/vendors/truelayer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truelayer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truelayer.com/ch/legal/nutzungsbedingungen-fur-endbenutzer/
- group: operate
  title: ''
  type: Support
  url: https://support.truelayer.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truelayer.com/
- group: start
  title: ''
  type: SignUp
  url: https://truelayer.com/signup-plus/
- group: auth
  title: ''
  type: Security
  url: https://truelayer.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truelayer.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://truelayer.com/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.truelayer.com/docs/quickstart-guides
- group: commercial
  href: https://artifacts.apis.io/truelayer/plans/truelayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truelayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truelayer/rate-limits/truelayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truelayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truelayer/finops/truelayer-finops.yml
  title: ''
  type: FinOps
  url: finops/truelayer-finops.yml
- group: other
  href: https://artifacts.apis.io/truelayer/capabilities/truelayer-capability-edges.yml
  title: TrueLayer Business Capability Map
  type: CapabilityMap
  url: capabilities/truelayer-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/truelayer/overview
- group: agent
  href: https://artifacts.apis.io/truelayer/agentic-access/truelayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truelayer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truelayer/security/truelayer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truelayer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truelayer/security/truelayer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truelayer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truelayer/security/truelayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truelayer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truelayer/authentication/truelayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truelayer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://truelayer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.truelayer.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.truelayer.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrueLayer
- group: start
  title: ''
  type: Console
  url: https://console.truelayer.com/
- group: start
  title: ''
  type: Sandbox
  url: https://console.truelayer-sandbox.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.truelayer.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://truelayer.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truelayer/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TrueLayer
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/TrueLayer/truelayer_mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.truelayer.com/llms.txt
coverage:
  checked: '2026-12-12'
  detail: OpenAPI spec endpoints require Bearer token authentication, returning 401 Unauthorized.
  evidence:
  - status: 401
    url: https://api.truelayer.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-03-27'
description: TrueLayer is Europe's leading open banking platform providing unified access to bank data, payments, payouts, refunds, and variable recurring payments across the UK and EU. TrueLayer connects to 69+ financial institutions and enables instant bank payments, data enrichment, and account verification through a single API.
examples:
- key_count: 3
  name: TrueLayer Create Mandate Example
  slug: truelayer-create-mandate-example
- key_count: 2
  name: TrueLayer Create Payment Example
  slug: truelayer-create-payment-example
finops:
- has_sources: false
  method: generated
  name: TrueLayer Finops
  primary_unit: request
  service_category: API
  slug: truelayer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truelayer.png
json_schemas:
- name: Payment
  property_count: 11
  slug: truelayer-payment
json_structures:
- name: TrueLayer Payment Structure
  property_count: 0
  slug: truelayer-payment-structure
jsonld:
- class_count: 25
  name: Truelayer Context
  property_count: 5
  slug: truelayer-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: TrueLayer
nav: Providers
network: true
overview: 'TrueLayer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Mandates API, Merchant Accounts API, Payments API, and 3 more. Tagged areas include Data API, Financial Services, Open Banking, Payments, and PSD2.


  The TrueLayer catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  TrueLayer''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, API reference, developer console, and 42 more developer resources.'
plans:
- name: TrueLayer Plans Pricing
  plan_count: 3
  slug: truelayer-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: TrueLayer Rate Limits
  slug: truelayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TrueLayer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: truelayer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: TrueLayer API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 3
    info: 0
    warn: 2
  slug: truelayer-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 20.4
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.55
  coverage:
    artifact_dirs: 41
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 66.6
    developer_ergonomics: 57.4
    discoverability: 86.7
    operational_transparency: 57.1
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truelayer/truelayer-2026-06-20T195753.png
security:
- kind: authentication
  name: TrueLayer Authentication
  slug: truelayer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TrueLayer Domain Security
  slug: truelayer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TrueLayer Vulnerability Disclosure
  slug: truelayer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TrueLayer Trust Center
  slug: truelayer-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 2
skills:
- name: truelayer-create-payment-flow
  slug: truelayer-create-payment-flow
  url: https://artifacts.apis.io/truelayer/skills/truelayer-create-payment-flow.md
- name: truelayer-refunds-create-and-list
  slug: truelayer-refunds-create-and-list
  url: https://artifacts.apis.io/truelayer/skills/truelayer-refunds-create-and-list.md
slug: truelayer
tags:
- Data API
- Financial Services
- Open Banking
- Payments
- PSD2
- UK Banking
- VRP
website: https://truelayer.com/
---
