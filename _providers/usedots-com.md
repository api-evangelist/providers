---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 59.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Dots Agentic Access
  operation_count: 113
  slug: usedots-com-agentic-access
  summary_line: 113 operations · 67 acting
api_count: 2
apis:
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Accounts Payable Routes
  name: Dots Accounts Payable API
  slug: usedots-com-accounts-payable-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: App Routes
  name: Dots Apps API
  slug: usedots-com-apps-api
- baseURL: https://api.senddots.com/
  baseurl_source: declared
  description: The invoices API from Dots, for invoices.
  name: Dots Invoices API
  slug: usedots-com-invoices-api
- baseURL: https://api.senddots.com/
  baseurl_source: declared
  description: Access Metrics
  name: Dots Metrics API
  slug: usedots-com-metrics-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Organization Routes
  name: Dots Organizations API
  slug: usedots-com-organizations-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Payment Customer Routes
  name: Dots Payment Customers API
  slug: usedots-com-payment-customers-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Payment Routes
  name: Dots Payments API
  slug: usedots-com-payments-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Payout Batch Routes
  name: Dots Payout Batches API
  slug: usedots-com-payout-batches-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Payout Link Routes
  name: Dots Payout Links API
  slug: usedots-com-payout-links-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Payout Request Routes
  name: Dots Payout Requests API
  slug: usedots-com-payout-requests-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Transfer Batch routes
  name: Dots Transfer Batches API
  slug: usedots-com-transfer-batches-api
- baseURL: https://api.dots.dev/api
  baseurl_source: declared
  description: Transfer routes
  name: Dots Transfers API
  slug: usedots-com-transfers-api
- baseURL: https://api.senddots.com/
  baseurl_source: declared
  description: Dots Flows
  name: Dots Flows API
  slug: usedots-com-flows-api
- baseURL: https://api.senddots.com/
  baseurl_source: declared
  description: Create payouts
  name: Dots Payouts API
  slug: usedots-com-payouts-api
- baseURL: https://api.senddots.com/
  baseurl_source: declared
  description: Create transactions
  name: Dots Transactions API
  slug: usedots-com-transactions-api
- baseURL: https://api.senddots.com/
  baseurl_source: declared
  description: Interact with users
  name: Dots Users API
  slug: usedots-com-users-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/usedots-com/agentic-access/usedots-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usedots-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/usedots-com/rate-limits/usedots-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usedots-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usedots-com/plans/usedots-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usedots-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/rules/usedots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usedots-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/json-ld/usedots-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usedots-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usedots-com/vocabulary/usedots-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usedots-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usedots-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/data-model/usedots-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usedots-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/components/usedots-com-components.yml
  title: ''
  type: Components
  url: components/usedots-com-components.yml
- group: build
  href: https://artifacts.apis.io/usedots-com/cli/usedots-com-cli.yml
  title: ''
  type: CLI
  url: cli/usedots-com-cli.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/conventions/usedots-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usedots-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/conventions/usedots-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usedots-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/usedots-com/sandbox/usedots-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/usedots-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/usedots-com/lifecycle/usedots-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/usedots-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/lifecycle/usedots-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usedots-com-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/usedots-com/errors/usedots-com-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/usedots-com-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/errors/usedots-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usedots-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usedots-com/conformance/usedots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usedots-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/usedots-com/overlays/usedots-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usedots-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usedots-com/llms/usedots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usedots-com-llms.txt
- group: build
  href: https://artifacts.apis.io/usedots-com/mcp/usedots-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/usedots-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usedots-com/mcp/usedots-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usedots-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usedots-com/well-known/usedots-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usedots-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/usedots-com/well-known/usedots-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usedots-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usedots-com/hosts/usedots-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usedots-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/usedots-com/integrations/usedots-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usedots-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usedots-com/vendors/usedots-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usedots-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/usedots-com/packages/usedots-com-packages.yml
  title: ''
  type: SDKs
  url: packages/usedots-com-packages.yml
- group: build
  href: https://artifacts.apis.io/usedots-com/packages/usedots-com-packages.yml
  title: ''
  type: Packages
  url: packages/usedots-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/usedots-com/authentication/usedots-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usedots-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usedots-com/security/usedots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usedots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usedots.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usedots.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usedots.com/api-reference/users/get-users
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usedots.com/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.usedots.com/en/
- group: company
  title: ''
  type: Blog
  url: https://usedots.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Send-Dots
- group: commercial
  title: ''
  type: Pricing
  url: https://usedots.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usedots.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usedots.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://dots.instatus.com/
- group: auth
  title: ''
  type: Security
  url: https://usedots.com/platform/comprehensive-security/
- group: company
  title: ''
  type: About
  url: https://usedots.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://usedots.com/contact-us/
created: '2026-12-24'
description: Dots is a Y Combinator-backed global payouts platform that lets businesses send automated payouts to contractors, creators, affiliates and other payees worldwide. Its products include Dots Payouts, Dots Onboard for payee onboarding, Payout Links, Payouts Automation and Dots Tax for 1099 filing, and the Dots Payouts API lets developers integrate payee onboarding, payouts and compliance into their own applications. (Listed as 'Dots 💸' in the harvest source.)
image: https://usedots.com/og.png
json_schemas:
- name: 1099-adjustment
  property_count: 0
  slug: usedots-com-1099-adjustment
- name: business-compliance-info
  property_count: 4
  slug: usedots-com-business-compliance-info
- name: Flow
  property_count: 8
  slug: usedots-com-flow
- name: payable
  property_count: 22
  slug: usedots-com-payable
- name: payout-create-request
  property_count: 9
  slug: usedots-com-payout-create-request
- name: payout-link
  property_count: 16
  slug: usedots-com-payout-link
- name: Transaction
  property_count: 10
  slug: usedots-com-transaction
- name: UserLimited
  property_count: 6
  slug: usedots-com-user-limited
- name: user
  property_count: 13
  slug: usedots-com-user
jsonld:
- class_count: 23
  name: Usedots Com Context
  property_count: 91
  slug: usedots-com-context
layout: provider
mcp_servers:
- description: Search and read Dots payouts API docs and CLI operation schemas.
  name: Dots MCP server
  slug: dots
modified: '2026-12-24'
name: Dots
nav: Providers
network: true
overview: 'Dots publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts Payable API, Apps API, Invoices API, and 13 more. Tagged areas include Company, Payments, Payouts, Fintech, and Global Payouts.


  The Dots catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dots'' developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Dots Plans Pricing
  plan_count: 3
  slug: usedots-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Dots Rate Limits
  slug: usedots-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Dots API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: usedots-com-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.47
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dots Authentication
  slug: usedots-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Dots Domain Security
  slug: usedots-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: usedots-com-create-a-payout-link
  slug: usedots-com-create-a-payout-link
  url: https://artifacts.apis.io/usedots-com/skills/usedots-com-create-a-payout-link.md
- name: usedots-com-onboard-a-payee
  slug: usedots-com-onboard-a-payee
  url: https://artifacts.apis.io/usedots-com/skills/usedots-com-onboard-a-payee.md
- name: usedots-com-pay-a-vendor-bill
  slug: usedots-com-pay-a-vendor-bill
  url: https://artifacts.apis.io/usedots-com/skills/usedots-com-pay-a-vendor-bill.md
- name: usedots-com-send-a-payout-batch
  slug: usedots-com-send-a-payout-batch
  url: https://artifacts.apis.io/usedots-com/skills/usedots-com-send-a-payout-batch.md
- name: usedots-com-send-a-payout
  slug: usedots-com-send-a-payout
  url: https://artifacts.apis.io/usedots-com/skills/usedots-com-send-a-payout.md
slug: usedots-com
tags:
- Company
- Payments
- Payouts
- Fintech
- Global Payouts
- Contractor Payments
- Tax Compliance
website: https://usedots.com/
---
