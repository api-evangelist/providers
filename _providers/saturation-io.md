---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 2
  name: Saturation Agentic Access
  operation_count: 159
  slug: saturation-io-agentic-access
  summary_line: 159 operations · 95 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Budget lines, phases, phase data, and totals.
  name: Saturation Budget API
  slug: saturation-io-budget-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Comments within a project.
  name: Saturation Comments API
  slug: saturation-io-comments-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Connected bank accounts and which projects see them.
  name: Saturation Connections API
  slug: saturation-io-connections-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Vendors, crew, and other workspace contacts.
  name: Saturation Contacts API
  slug: saturation-io-contacts-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Upload documents, read their content, and link them to other resources.
  name: Saturation Documents API
  slug: saturation-io-documents-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Reusable budget items for a workspace or project.
  name: Saturation Library API
  slug: saturation-io-library-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Identity and workspace for the current token.
  name: Saturation Meta API
  slug: saturation-io-meta-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Requests to pay a person or company. A request stays separate from the payment that follows.
  name: Saturation Payment Requests API
  slug: saturation-io-payment-requests-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Payments from request through settlement, with linked records and a Timeline.
  name: Saturation Payments API
  slug: saturation-io-payments-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Create and manage projects.
  name: Saturation Projects API
  slug: saturation-io-projects-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Purchase orders, items, approvals, payments, and history.
  name: Saturation Purchase Orders API
  slug: saturation-io-purchase-orders-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Search transactions, documents, contacts, and budget lines.
  name: Saturation Search API
  slug: saturation-io-search-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Folders that group projects in a workspace.
  name: Saturation Spaces API
  slug: saturation-io-spaces-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Financial transactions and their items.
  name: Saturation Transactions API
  slug: saturation-io-transactions-api
- baseURL: https://next-api.saturation.io/v1
  baseurl_source: declared
  description: Subscribe to events and review webhook deliveries.
  name: Saturation Webhook Subscriptions API
  slug: saturation-io-webhook-subscriptions-api
artifact_total: 35
asyncapis:
- description: ''
  name: Saturation Io Webhooks
  slug: saturation-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/saturation-io/capabilities/saturation-io-capability-edges.yml
  title: Saturation Business Capability Map
  type: CapabilityMap
  url: capabilities/saturation-io-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saturation.io/
- group: agent
  href: https://artifacts.apis.io/saturation-io/agentic-access/saturation-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saturation-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/saturation-io/plans/saturation-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saturation-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/rules/saturation-io-rules.yml
  title: ''
  type: Spectral
  url: rules/saturation-io-rules.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/json-ld/saturation-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saturation-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/saturation-io/vocabulary/saturation-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saturation-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saturation-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/asyncapi/saturation-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/saturation-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/data-model/saturation-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saturation-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/saturation-io/cli/saturation-io-cli.yml
  title: ''
  type: CLI
  url: cli/saturation-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/saturation-io/changelog/saturation-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/saturation-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/conventions/saturation-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/saturation-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/conventions/saturation-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saturation-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://saturation.io/security
- group: auth
  href: https://artifacts.apis.io/saturation-io/authentication/saturation-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saturation-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/lifecycle/saturation-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saturation-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/errors/saturation-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saturation-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saturation-io/conformance/saturation-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saturation-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saturation-io/llms/saturation-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saturation-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-support-security.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-security.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-next-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-next-security.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-next-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-next-api-security.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-feedback-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-feedback-security.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saturation-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/saturation-io/well-known/saturation-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saturation-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/saturation-io/hosts/saturation-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saturation-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/saturation-io/vendors/saturation-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saturation-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saturation.io/
- group: auth
  title: ''
  type: Security
  url: https://saturation.io/security
- group: company
  title: ''
  type: Newsroom
  url: https://saturation.io/press
- group: start
  title: ''
  type: Login
  url: https://saturation.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://saturation.io/film-crew-positions/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.saturation.io/changelog
- group: auth
  href: https://artifacts.apis.io/saturation-io/security/saturation-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saturation-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/saturation-io/security/saturation-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saturation-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saturation-io/security/saturation-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saturation-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saturation.io/
- group: docs
  title: ''
  type: APIReference
  url: https://saturation.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://saturation.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saturation.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saturation.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://saturation.io/blog
- group: operate
  title: ''
  type: Support
  url: https://support.saturation.io/en/
created: '2026-11-23'
description: Saturation provides cloud‑based film budgeting and production finance software, enabling real‑time tracking of budgets, expenses, and cost reports for feature films, TV series, commercials and other media projects. Trusted by over 17,700 producers managing $2.7 billion in budgets, it offers collaborative tools, templates, integrations with payroll and banking services, and enterprise features like SSO, role‑based access, and API access for custom workflows.
image: https://saturation.io/og/general-key-buckets.jpg
json_schemas:
- name: BudgetLine
  property_count: 19
  slug: saturation-io-budget-line
- name: BudgetPhase
  property_count: 27
  slug: saturation-io-budget-phase
- name: Document
  property_count: 19
  slug: saturation-io-document
- name: Payment
  property_count: 28
  slug: saturation-io-payment
- name: PurchaseOrder
  property_count: 29
  slug: saturation-io-purchase-order
- name: Transaction
  property_count: 39
  slug: saturation-io-transaction
jsonld:
- class_count: 120
  name: Saturation Io Context
  property_count: 204
  slug: saturation-io-context
layout: provider
modified: '2026-11-23'
name: Saturation
nav: Providers
network: true
overview: 'Saturation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Budget API, Comments API, Connections API, and 12 more. Tagged areas include Film, Production, Finance, Software-as-a-Service, and Media.


  The Saturation catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Saturation''s developer surface includes documentation, CLI, changelog, authentication, API reference, pricing, engineering blog, and 39 more developer resources.'
plans:
- name: Saturation Plans Pricing
  plan_count: 4
  slug: saturation-io-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Saturation API Rules
  rule_count: 71
  severity_counts:
    error: 55
    hint: 0
    info: 8
    warn: 8
  slug: saturation-io-rules
score:
  band: exemplar
  composite: 69.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.54
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 55.2
    discoverability: 85.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Saturation Authentication
  slug: saturation-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Saturation Domain Security
  slug: saturation-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Saturation Vulnerability Disclosure
  slug: saturation-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Saturation Trust Center
  slug: saturation-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: saturation-io-contacts-create-and-retrieve
  slug: saturation-io-contacts-create-and-retrieve
  url: https://artifacts.apis.io/saturation-io/skills/saturation-io-contacts-create-and-retrieve.md
- name: saturation-io-create-and-enable-rate-pack
  slug: saturation-io-create-and-enable-rate-pack
  url: https://artifacts.apis.io/saturation-io/skills/saturation-io-create-and-enable-rate-pack.md
- name: saturation-io-create-and-submit-purchase-order
  slug: saturation-io-create-and-submit-purchase-order
  url: https://artifacts.apis.io/saturation-io/skills/saturation-io-create-and-submit-purchase-order.md
- name: saturation-io-create-and-test-webhook
  slug: saturation-io-create-and-test-webhook
  url: https://artifacts.apis.io/saturation-io/skills/saturation-io-create-and-test-webhook.md
- name: saturation-io-create-transaction-with-items
  slug: saturation-io-create-transaction-with-items
  url: https://artifacts.apis.io/saturation-io/skills/saturation-io-create-transaction-with-items.md
slug: saturation-io
tags:
- Film
- Production
- Finance
- Software-as-a-Service
- Media
website: https://saturation.io/
---
