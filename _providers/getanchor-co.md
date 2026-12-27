---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Anchor Agentic Access
  operation_count: 76
  slug: getanchor-co-agentic-access
  summary_line: 76 operations · 31 acting
api_count: 1
apis:
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for creating Nuban accounts, fetching account details and managing accounts
  name: Anchor Accounts API
  slug: getanchor-co-accounts-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for viewing and managing Banks
  name: Anchor Banks API
  slug: getanchor-co-banks-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for making bill payment
  name: Anchor Bills Payment API
  slug: getanchor-co-bills-payment-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for Counterparty management
  name: Anchor Counter Party API
  slug: getanchor-co-counterparty-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for managing customers
  name: Anchor Customers API
  slug: getanchor-co-customers-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for fetching event details
  name: Anchor Events API
  slug: getanchor-co-events-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for configuring fees
  name: Anchor Fees API
  slug: getanchor-co-fees-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for managing customers
  name: Anchor Individual Customers API
  slug: getanchor-co-individual-customers-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for managing payments
  name: Anchor Payment API
  slug: getanchor-co-payment-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for creating and managing Reports
  name: Anchor Reports API
  slug: getanchor-co-reports-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for creating and managing Statements
  name: Anchor Statements API
  slug: getanchor-co-statements-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for fetching transaction details
  name: Anchor Transactions API
  slug: getanchor-co-transactions-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for posting and managing transfers
  name: Anchor Transfers API
  slug: getanchor-co-transfers-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for creating and managing Webhooks
  name: Anchor Webhooks API
  slug: getanchor-co-webhooks-api
- baseURL: https://api.getanchor.co
  baseurl_source: declared
  description: Endpoints for creating and managing SubAccounts
  name: Anchor Sub Account API
  slug: getanchor-co-sub-account-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/getanchor-co/agentic-access/getanchor-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getanchor-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getanchor-co/rate-limits/getanchor-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getanchor-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/rules/getanchor-co-rules.yml
  title: ''
  type: Spectral
  url: rules/getanchor-co-rules.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/json-ld/getanchor-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getanchor-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/getanchor-co/vocabulary/getanchor-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getanchor-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getanchor-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/data-model/getanchor-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getanchor-co-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getanchor-co/changelog/getanchor-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getanchor-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/conventions/getanchor-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getanchor-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/conventions/getanchor-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getanchor-co-conventions.yml
- group: start
  href: https://artifacts.apis.io/getanchor-co/sandbox/getanchor-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getanchor-co-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/getanchor-co/lifecycle/getanchor-co-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/getanchor-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/lifecycle/getanchor-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getanchor-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/errors/getanchor-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getanchor-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getanchor-co/conformance/getanchor-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getanchor-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/getanchor-co/overlays/getanchor-co-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getanchor-co-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getanchor-co/llms/getanchor-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getanchor-co-llms.txt
- group: build
  href: https://artifacts.apis.io/getanchor-co/mcp/getanchor-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getanchor-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getanchor-co/mcp/getanchor-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getanchor-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getanchor-co/well-known/getanchor-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getanchor-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/getanchor-co/hosts/getanchor-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getanchor-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/getanchor-co/vendors/getanchor-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getanchor-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getanchor-co/authentication/getanchor-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getanchor-co-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://getanchor.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getanchor.co/developer.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getanchor.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getanchor.co/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getanchor.co/docs/developer-onboarding-to-anchor-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getanchor.co/changelog
- group: operate
  title: ''
  type: Support
  url: https://help.getanchor.co/portal/en/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getanchor.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.getanchor.co/
- group: start
  title: ''
  type: SignUp
  url: https://app.getanchor.co/request-invite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getanchor.co/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getanchor.co/privacy-policy.html
- group: auth
  title: ''
  type: Compliance
  url: https://getanchor.co/company/compliance.html
- group: company
  title: ''
  type: About
  url: https://getanchor.co/company/about-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getanchor
- group: other
  title: ''
  type: X
  url: https://x.com/anchor_build
- group: auth
  href: https://artifacts.apis.io/getanchor-co/security/getanchor-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getanchor-co-domain-security.yml
created: '2026-12-16'
description: 'Anchor is a banking-as-a-service and embedded finance platform for African businesses, headquartered in Lagos, Nigeria with a US address in Delaware and backed by Y Combinator (S22). Its APIs, dashboard and tools let businesses build, launch and scale banking and payment products: deposit, savings and virtual accounts, transfers and bill payments, collections and payouts, physical and virtual debit card issuing, credit and loan management, savings and investment, and KYC/KYB customer onboarding. Banking services are provided through partner banks licensed by the Central Bank of Nigeria.'
image: https://uploads-ssl.webflow.com/64fb1d435c8fcad199f146be/653fb963ca10da336ea9c4fb_anchor-opengraph.png
json_schemas:
- name: Address
  property_count: 6
  slug: getanchor-co-address
- name: BusinessDetailDto
  property_count: 8
  slug: getanchor-co-business-detail-dto
- name: CreateBusinessDetailRequest
  property_count: 8
  slug: getanchor-co-create-business-detail-request
- name: DomesticWireTransferEventDto
  property_count: 4
  slug: getanchor-co-domestic-wire-transfer-event-dto
- name: FXConversionEventDto
  property_count: 4
  slug: getanchor-co-fxconversion-event-dto
- name: ITNWireTransferEventDto
  property_count: 4
  slug: getanchor-co-itnwire-transfer-event-dto
jsonld:
- class_count: 70
  name: Getanchor Co Context
  property_count: 196
  slug: getanchor-co-context
layout: provider
mcp_servers:
- description: 'Anchor''s official hosted documentation MCP server (served by its ReadMe developer portal). It exposes Anchor''s API reference and guides to MCP clients (Claude, Cursor, etc.). It is documentation-only:'
  name: Anchor MCP Server
  slug: anchor-mcp-server
modified: '2026-12-16'
name: Anchor
nav: Providers
network: true
overview: 'Anchor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Banks API, Bills Payment API, and 12 more. Tagged areas include Company, Banking as a Service, Embedded Finance, Payments, and Card Issuing.


  The Anchor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anchor''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: Anchor Plans Pricing
  plan_count: 0
  slug: getanchor-co-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Anchor Rate Limits
  slug: getanchor-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Anchor API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 12
  slug: getanchor-co-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.29
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Anchor Authentication
  slug: getanchor-co-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Anchor Domain Security
  slug: getanchor-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: anchor-manage-webhooks
  slug: getanchor-co-manage-webhooks
  url: https://artifacts.apis.io/getanchor-co/skills/getanchor-co-manage-webhooks.md
- name: anchor-onboard-customer
  slug: getanchor-co-onboard-customer
  url: https://artifacts.apis.io/getanchor-co/skills/getanchor-co-onboard-customer.md
- name: anchor-send-and-verify-transfer
  slug: getanchor-co-send-and-verify-transfer
  url: https://artifacts.apis.io/getanchor-co/skills/getanchor-co-send-and-verify-transfer.md
slug: getanchor-co
tags:
- Company
- Banking as a Service
- Embedded Finance
- Payments
- Card Issuing
- Virtual Accounts
- Lending
- KYC
- Fintech
- Nigeria
- Africa
website: https://getanchor.co/
---
