---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Galileo Financial Technologies Agentic Access
  operation_count: 19
  slug: galileo-fs-agentic-access
  summary_line: 19 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'REST API for managing accounts and cards: account creation, KYC/CIP verification, balance/funding, card issuance (physical, digital, virtual, instant-issue), authorization controls.'
  name: Galileo Program API
  slug: program-api
- description: REST API for program configuration including card products, fee schedules, MCC controls, and program parameters.
  name: Galileo Config API
  slug: config-api
- description: REST API for the dispute lifecycle (chargebacks, representments, network communications).
  name: Galileo Dispute API 3.0
  slug: dispute-api
- description: REST API for credit, lending, BNPL, and secured-credit products including draw, repayment, and balance inquiry.
  name: Galileo Loan API
  slug: loan-api
- description: REST API for ACH, RTP, Bill Pay, and other payments rails.
  name: Galileo Payment Hub API
  slug: payment-hub-api
- description: REST API for risk and fraud screening tools.
  name: Galileo Risk API
  slug: risk-api
- description: Synchronous webhook-style endpoint customers expose for Galileo to call during authorization for approve/decline decisions.
  name: Galileo Auth API (Authorization Controller)
  slug: auth-api
- description: Outbound webhook delivery for transactions, account events, card events, and other lifecycle events.
  name: Galileo Events API
  slug: events-api
- description: REST API to feed third-party transactions into Galileo program ledgers for unified reporting.
  name: Galileo External Transactions API
  slug: external-transactions-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The Config API from Galileo Financial Technologies — 1 operation(s) for config.
  name: Galileo Financial Technologies Config API
  slug: galileo-fs-config-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The Dispute API from Galileo Financial Technologies — 3 operation(s) for dispute.
  name: Galileo Financial Technologies Dispute API
  slug: galileo-fs-dispute-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The Events API from Galileo Financial Technologies — 1 operation(s) for events.
  name: Galileo Financial Technologies Events API
  slug: galileo-fs-events-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The ExternalTransactions API from Galileo Financial Technologies — 1 operation(s) for externaltransactions.
  name: Galileo Financial Technologies ExternalTransactions API
  slug: galileo-fs-externaltransactions-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The Loan API from Galileo Financial Technologies — 3 operation(s) for loan.
  name: Galileo Financial Technologies Loan API
  slug: galileo-fs-loan-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The PaymentHub API from Galileo Financial Technologies — 3 operation(s) for paymenthub.
  name: Galileo Financial Technologies PaymentHub API
  slug: galileo-fs-paymenthub-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The Program API from Galileo Financial Technologies — 6 operation(s) for program.
  name: Galileo Financial Technologies Program API
  slug: galileo-fs-program-api
- baseURL: https://api-sandbox.cv.gpsrv.com
  baseurl_source: declared
  description: The Risk API from Galileo Financial Technologies — 1 operation(s) for risk.
  name: Galileo Financial Technologies Risk API
  slug: galileo-fs-risk-api
artifact_total: 39
collections:
- collection_type: open
  name: Galileo Financial Technologies Pro Config API
  slug: open-galileo-fs-config-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config Dispute API
  slug: open-galileo-fs-dispute-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config Events API
  slug: open-galileo-fs-events-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config ExternalTransactions API
  slug: open-galileo-fs-externaltransactions-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config Loan API
  slug: open-galileo-fs-loan-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config PaymentHub API
  slug: open-galileo-fs-paymenthub-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config Program API
  slug: open-galileo-fs-program-api
- collection_type: open
  name: Galileo Financial Technologies Pro Config Risk API
  slug: open-galileo-fs-risk-api
- collection_type: open
  name: Galileo Financial Technologies Pro API
  slug: open-galileo-fs
common:
- group: design
  href: https://artifacts.apis.io/galileo-fs/lifecycle/galileo-fs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/galileo-fs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/galileo-fs/rules/galileo-fs-rules.yml
  title: ''
  type: Spectral
  url: rules/galileo-fs-rules.yml
- group: design
  href: https://artifacts.apis.io/galileo-fs/json-ld/galileo-fs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/galileo-fs-context.jsonld
- group: design
  href: https://artifacts.apis.io/galileo-fs/vocabulary/galileo-fs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/galileo-fs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/galileo-fs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/galileo-fs/data-model/galileo-fs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/galileo-fs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/galileo-fs/changelog/galileo-fs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/galileo-fs-changelog.yml
- group: design
  href: https://artifacts.apis.io/galileo-fs/conventions/galileo-fs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/galileo-fs-conventions.yml
- group: design
  href: https://artifacts.apis.io/galileo-fs/conventions/galileo-fs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/galileo-fs-conventions.yml
- group: design
  href: https://artifacts.apis.io/galileo-fs/conformance/galileo-fs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/galileo-fs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/galileo-fs/llms/galileo-fs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galileo-fs-llms.txt
- group: agent
  href: https://artifacts.apis.io/galileo-fs/mcp/galileo-fs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/galileo-fs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/galileo-fs/well-known/galileo-fs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/galileo-fs-well-known.yml
- group: other
  href: https://artifacts.apis.io/galileo-fs/hosts/galileo-fs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galileo-fs-hosts.yml
- group: other
  href: https://artifacts.apis.io/galileo-fs/vendors/galileo-fs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galileo-fs-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tech.sofi.com/privacy-disclosure/
- group: company
  title: ''
  type: Newsroom
  url: https://tech.sofi.com/news/
- group: company
  title: ''
  type: Blog
  url: https://tech.sofi.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tech.sofi.com/pro/reference/program-api-intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tech.sofi.com/pro/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tech.sofi.com/
- group: other
  href: https://artifacts.apis.io/galileo-fs/capabilities/galileo-fs-capability-edges.yml
  title: Galileo Financial Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/galileo-fs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/galileo-fs/agentic-access/galileo-fs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/galileo-fs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/galileo-fs/security/galileo-fs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galileo-fs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/galileo-fs/authentication/galileo-fs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/galileo-fs-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/galileo-financial-technologies
- group: company
  title: ''
  type: Website
  url: https://tech.sofi.com/
- group: commercial
  href: https://artifacts.apis.io/galileo-fs/plans/galileo-fs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/galileo-fs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/galileo-fs/rate-limits/galileo-fs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/galileo-fs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/galileo-fs/finops/galileo-fs-finops.yml
  title: ''
  type: FinOps
  url: finops/galileo-fs-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.galileo-ft.com/llms.txt
coverage:
  checked: '2026-12-09'
  detail: Documentation pages for API references returned HTTP 429 errors, preventing access to machine-readable specs.
  evidence:
  - status: 429
    url: https://docs.galileo-ft.com/pro/reference/program-api-intro
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Galileo Financial Technologies (a SoFi company) is a card-issuing and banking platform powering many fintechs. Provides Program API (accounts, cards), Config API, Dispute API 3.0, Loan API, Payment Hub API, Risk API, Auth API (authorization controller webhook), Events API webhooks, and External Transactions API.
finops:
- has_sources: true
  method: generated
  name: Galileo Financial Technologies Finops
  primary_unit: ''
  service_category: FinTech
  slug: galileo-fs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/galileo-fs.png
json_schemas:
- name: GalileoRequest
  property_count: 5
  slug: galileo-fs-galileo-request
jsonld:
- class_count: 2
  name: Galileo Fs Context
  property_count: 9
  slug: galileo-fs-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.galileo-ft.com.
  name: Galileo Financial Technologies MCP Server
  slug: galileo-fs-mcp-yml
modified: '2026-05-08'
name: Galileo Financial Technologies
nav: Providers
network: true
overview: 'Galileo Financial Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Config API, Dispute API, Events API, and 14 more. Tagged areas include Fintech, Banking as a Service, Card Issuing, Banking, and Payments.


  The Galileo Financial Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Galileo Financial Technologies'' developer surface includes changelog, engineering blog, API reference, getting-started guide, documentation, authentication, and 25 more developer resources.'
plans:
- name: Galileo Financial Technologies Plans Pricing
  plan_count: 1
  slug: galileo-fs-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Galileo Financial Technologies Rate Limits
  slug: galileo-fs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Galileo Financial Technologies API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: galileo-fs-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.53
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 43.5
    discoverability: 76.7
    operational_transparency: 19.0
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/galileo-fs/galileo-fs-2026-06-20T181643.png
security:
- kind: authentication
  name: Galileo Financial Technologies Authentication
  slug: galileo-fs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Galileo Financial Technologies Domain Security
  slug: galileo-fs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: galileo-fs-dispute-claim-flow
  slug: galileo-fs-dispute-claim-flow
  url: https://artifacts.apis.io/galileo-fs/skills/galileo-fs-dispute-claim-flow.md
- name: galileo-fs-loan-processing
  slug: galileo-fs-loan-processing
  url: https://artifacts.apis.io/galileo-fs/skills/galileo-fs-loan-processing.md
- name: galileo-fs-payment-hub-transfer
  slug: galileo-fs-payment-hub-transfer
  url: https://artifacts.apis.io/galileo-fs/skills/galileo-fs-payment-hub-transfer.md
slug: galileo-fs
tags:
- Fintech
- Banking as a Service
- Card Issuing
- Banking
- Payments
- ACH
website: https://tech.sofi.com/
---
