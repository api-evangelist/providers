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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Loop Agentic Access
  operation_count: 41
  slug: loop-agentic-access
  summary_line: 41 operations · 15 acting
api_count: 2
apis:
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The artifacts API from Loop — 6 operation(s) for artifacts.
  name: Loop Artifacts API
  slug: loop-artifacts-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The artifacts-schema-validated API from Loop — 6 operation(s) for artifacts-schema-validated.
  name: Loop Artifacts Schema Validated API
  slug: loop-artifacts-schema-validated-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The business-exceptions API from Loop — 3 operation(s) for business-exceptions.
  name: Loop Business Exceptions API
  slug: loop-business-exceptions-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The factoring-relationships API from Loop — 2 operation(s) for factoring-relationships.
  name: Loop Factoring Relationships API
  slug: loop-factoring-relationships-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The invoicing-relationships API from Loop — 2 operation(s) for invoicing-relationships.
  name: Loop Invoicing Relationships API
  slug: loop-invoicing-relationships-api
- baseURL: https://onboarding.api.loop.com
  baseurl_source: contract
  description: The onboarding.api.loop.com API from Loop — 1 operation(s) for onboarding.api.loop.com.
  name: Loop Onboarding.api.loop.com API
  slug: loop-onboarding-api-loop-com-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The organizations API from Loop — 3 operation(s) for organizations.
  name: Loop Organizations API
  slug: loop-organizations-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The payable-allocations API from Loop — 2 operation(s) for payable-allocations.
  name: Loop Payable Allocations API
  slug: loop-payable-allocations-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The payable-invoice-reviews API from Loop — 2 operation(s) for payable-invoice-reviews.
  name: Loop Payable Invoice Reviews API
  slug: loop-payable-invoice-reviews-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The payable-invoices API from Loop — 2 operation(s) for payable-invoices.
  name: Loop Payable Invoices API
  slug: loop-payable-invoices-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The payments API from Loop — 2 operation(s) for payments.
  name: Loop Payments API
  slug: loop-payments-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The ping API from Loop — 1 operation(s) for ping.
  name: Loop Ping API
  slug: loop-ping-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The receivable-invoices API from Loop — 3 operation(s) for receivable-invoices.
  name: Loop Receivable Invoices API
  slug: loop-receivable-invoices-api
- baseURL: https://api.loop.com
  baseurl_source: declared
  description: The shipment-jobs API from Loop — 2 operation(s) for shipment-jobs.
  name: Loop Shipment Jobs API
  slug: loop-shipment-jobs-api
artifact_total: 35
asyncapis:
- description: ''
  name: Loop Webhooks
  slug: loop-webhooks
collections:
- collection_type: open
  name: Loop Onboarding artifacts API
  slug: open-loop-artifacts-api
- collection_type: open
  name: Loop Onboarding artifacts artifacts-schema-validated API
  slug: open-loop-artifacts-schema-validated-api
- collection_type: open
  name: Loop Onboarding artifacts business-exceptions API
  slug: open-loop-business-exceptions-api
- collection_type: open
  name: Loop Onboarding artifacts factoring-relationships API
  slug: open-loop-factoring-relationships-api
- collection_type: open
  name: Loop Onboarding artifacts invoicing-relationships API
  slug: open-loop-invoicing-relationships-api
- collection_type: open
  name: Loop Onboarding artifacts onboarding.api.loop.com API
  slug: open-loop-onboarding-api-loop-com-api
- collection_type: open
  name: Loop Onboarding artifacts organizations API
  slug: open-loop-organizations-api
- collection_type: open
  name: Loop Onboarding artifacts payable-allocations API
  slug: open-loop-payable-allocations-api
- collection_type: open
  name: Loop Onboarding artifacts payable-invoices API
  slug: open-loop-payable-invoices-api
- collection_type: open
  name: Loop Onboarding artifacts payments API
  slug: open-loop-payments-api
- collection_type: open
  name: Loop Onboarding artifacts ping API
  slug: open-loop-ping-api
- collection_type: open
  name: Loop Onboarding artifacts receivable-invoices API
  slug: open-loop-receivable-invoices-api
- collection_type: open
  name: Loop Onboarding artifacts shipment-jobs API
  slug: open-loop-shipment-jobs-api
common:
- group: other
  href: https://artifacts.apis.io/loop/capabilities/loop-capability-edges.yml
  title: Loop Business Capability Map
  type: CapabilityMap
  url: capabilities/loop-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/loop/security/loop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loop-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/loop/agentic-access/loop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loop/authentication/loop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loop-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://loop.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.loop.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.loop.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.loop.com/developers/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.loop.com/integration/
- group: company
  title: ''
  type: Blog
  url: https://loop.com/engineering-blog
- group: start
  title: ''
  type: SignUp
  url: https://app.loop.com
- group: start
  title: ''
  type: Login
  url: https://app.loop.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loop.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loop.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loop.com/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.loop.com
- group: agent
  href: https://artifacts.apis.io/loop/mcp/loop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/loop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loop/llms/loop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loop-llms.txt
- group: other
  href: https://artifacts.apis.io/loop/overlays/loop-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loop-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/loop/conformance/loop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loop-conformance.yml
- group: design
  href: https://artifacts.apis.io/loop/errors/loop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loop/lifecycle/loop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/loop/conventions/loop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loop-conventions.yml
- group: design
  href: https://artifacts.apis.io/loop/conventions/loop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/loop-conventions.yml
- group: design
  href: https://artifacts.apis.io/loop/data-model/loop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loop-data-model.yml
- group: design
  href: https://artifacts.apis.io/loop/asyncapi/loop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loop-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/loop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/loop/terms/loop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loop/privacy/loop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loop/compliance/loop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/loop-compliance.yml
- group: other
  href: https://artifacts.apis.io/loop/eligibility/loop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loop-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/loop/data-license/loop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loop-data-license.yml
created: '2026-07-17'
description: Loop is a full-stack, AI-powered logistics data platform that unifies the fragmented operational and financial data of the physical economy. Founded by former Uber Freight leaders Matt McKinney and Shaosu Liu, Loop began in freight audit and payment and has expanded into an intelligence layer spanning freight audit, parcel and carrier-invoice auditing, real-time shipment visibility, parcel contract optimization, carrier payments, and autonomous exception management (DUX and the Exception Agent). The Loop developer platform exposes a REST API (api.loop.com/v1) for ingesting artifacts (invoices, shipment records, purchase orders), resolving business exceptions, managing organizations and factoring/invoicing relationships, and reading payable/receivable invoices and payments, plus a separate Onboarding API and Svix-based webhooks. Loop has raised $210M total, including a $95M Series C, from Valor Equity Partners, 8VC, Founders Fund, Index Ventures, J.P. Morgan Growth Equity, and
  others.
image: https://cdn.prod.website-files.com/668bb14a7a97da320e5022ed/66c70f294893e981b7a38704_OG%20Image.webp
layout: provider
modified: '2026-07-20'
name: Loop
nav: Providers
network: true
overview: 'Loop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Artifacts API, Artifacts Schema Validated API, Business Exceptions API, and 11 more. Tagged areas include Company, Logistics, Supply Chain, Freight, and Freight Audit.


  The Loop catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Loop''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 26 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Loop API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 8
  slug: loop-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 19.5
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 56.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/loop/loop-2026-07-25T225523.png
security:
- kind: authentication
  name: Loop Authentication
  slug: loop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Loop Domain Security
  slug: loop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Ingest and audit a payable invoice with Loop
  slug: loop-ingest-and-audit-payable-invoice
  url: https://artifacts.apis.io/loop/skills/loop-ingest-and-audit-payable-invoice.md
- name: Onboard an organization and set up a factoring relationship
  slug: loop-onboard-org-and-factoring
  url: https://artifacts.apis.io/loop/skills/loop-onboard-org-and-factoring.md
- name: Resolve Loop business exceptions on an entity
  slug: loop-resolve-business-exceptions
  url: https://artifacts.apis.io/loop/skills/loop-resolve-business-exceptions.md
slug: loop
tags:
- Company
- Logistics
- Supply Chain
- Freight
- Freight Audit
- Payments
- Transportation
- Artificial Intelligence
- Data Platform
website: https://loop.com
---
