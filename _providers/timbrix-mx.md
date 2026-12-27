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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Timbrix Agentic Access
  operation_count: 107
  slug: timbrix-mx-agentic-access
  summary_line: 107 operations · 49 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: API Keys management and validation
  name: Timbrix API Keys API
  slug: timbrix-mx-api-keys-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The audit-logs API from Timbrix — 4 operation(s) for audit-logs.
  name: Timbrix Audit Logs API
  slug: timbrix-mx-audit-logs-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The auth API from Timbrix — 2 operation(s) for auth.
  name: Timbrix Auth API
  slug: timbrix-mx-auth-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The customers API from Timbrix — 2 operation(s) for customers.
  name: Timbrix Customers API
  slug: timbrix-mx-customers-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The invoices API from Timbrix — 17 operation(s) for invoices.
  name: Timbrix Invoices API
  slug: timbrix-mx-invoices-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The monitoring API from Timbrix — 4 operation(s) for monitoring.
  name: Timbrix Monitoring API
  slug: timbrix-mx-monitoring-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: OAuth2 authentication and authorization
  name: Timbrix OAuth API
  slug: timbrix-mx-oauth-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: Organization management endpoints
  name: Timbrix Organizations API
  slug: timbrix-mx-organizations-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The partners-admin API from Timbrix — 1 operation(s) for partners-admin.
  name: Timbrix Partners Admin API
  slug: timbrix-mx-partners-admin-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The partners API from Timbrix — 5 operation(s) for partners.
  name: Timbrix Partners API
  slug: timbrix-mx-partners-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The products API from Timbrix — 3 operation(s) for products.
  name: Timbrix Products API
  slug: timbrix-mx-products-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: API request log
  name: Timbrix Request Logs API
  slug: timbrix-mx-request-logs-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The sat API from Timbrix — 4 operation(s) for sat.
  name: Timbrix Sat API
  slug: timbrix-mx-sat-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: The series API from Timbrix — 3 operation(s) for series.
  name: Timbrix Series API
  slug: timbrix-mx-series-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: User information endpoints
  name: Timbrix Users API
  slug: timbrix-mx-users-api
- baseURL: https://api.timbrix.mx/api
  baseurl_source: declared
  description: Webhook configuration and delivery
  name: Timbrix Webhooks API
  slug: timbrix-mx-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Timbrix Mx Webhooks
  slug: timbrix-mx-webhooks
common:
- group: other
  href: https://artifacts.apis.io/timbrix-mx/capabilities/timbrix-mx-capability-edges.yml
  title: Timbrix Business Capability Map
  type: CapabilityMap
  url: capabilities/timbrix-mx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/timbrix-mx/agentic-access/timbrix-mx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timbrix-mx-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/timbrix-mx/plans/timbrix-mx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timbrix-mx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/rules/timbrix-mx-rules.yml
  title: ''
  type: Spectral
  url: rules/timbrix-mx-rules.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/json-ld/timbrix-mx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timbrix-mx-context.jsonld
- group: design
  href: https://artifacts.apis.io/timbrix-mx/vocabulary/timbrix-mx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timbrix-mx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/timbrix-mx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/asyncapi/timbrix-mx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/timbrix-mx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/data-model/timbrix-mx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timbrix-mx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/timbrix-mx/changelog/timbrix-mx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/timbrix-mx-changelog.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/conventions/timbrix-mx-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/timbrix-mx-conventions.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/conventions/timbrix-mx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/timbrix-mx-conventions.yml
- group: auth
  href: https://artifacts.apis.io/timbrix-mx/authentication/timbrix-mx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timbrix-mx-authentication.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/errors/timbrix-mx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/timbrix-mx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/timbrix-mx/conformance/timbrix-mx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timbrix-mx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timbrix-mx/llms/timbrix-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timbrix-mx-llms.txt
- group: other
  href: https://artifacts.apis.io/timbrix-mx/a2a/timbrix-mx-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/timbrix-mx-a2a.yml
- group: other
  href: https://artifacts.apis.io/timbrix-mx/hosts/timbrix-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timbrix-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/timbrix-mx/vendors/timbrix-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timbrix-mx-vendors.yml
- group: build
  href: https://artifacts.apis.io/timbrix-mx/packages/timbrix-mx-packages.yml
  title: ''
  type: SDKs
  url: packages/timbrix-mx-packages.yml
- group: build
  href: https://artifacts.apis.io/timbrix-mx/packages/timbrix-mx-packages.yml
  title: ''
  type: Packages
  url: packages/timbrix-mx-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Timbrix
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.timbrix.mx/changelog
- group: auth
  href: https://artifacts.apis.io/timbrix-mx/security/timbrix-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timbrix-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timbrix.mx/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.timbrix.mx/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.timbrix.mx/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.timbrix.mx/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.timbrix.mx/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.timbrix.mx/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.timbrix.mx/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timbrix.mx/terminos
- group: start
  title: ''
  type: SignUp
  url: https://app.timbrix.mx/register
- group: start
  title: ''
  type: Login
  url: https://app.timbrix.mx/login
created: '2026-11-26'
description: Timbrix provides modern API‑first invoicing (CFDI 4.0) for Mexican SMEs and developers. The platform lets you emit, timbre, cancel and report fiscal documents through a REST API, SDKs and an AI‑agent interface. It includes sandbox testing, webhooks, multi‑RFC support and compliance with SAT regulations.
image: https://www.timbrix.mx/og-image.jpeg
json_schemas:
- name: AuditLogItemDto
  property_count: 20
  slug: timbrix-mx-audit-log-item-dto
- name: CreateApiKeyDto
  property_count: 8
  slug: timbrix-mx-create-api-key-dto
- name: CreateInvoiceDto
  property_count: 17
  slug: timbrix-mx-create-invoice-dto
- name: InvoiceResponseDto
  property_count: 20
  slug: timbrix-mx-invoice-response-dto
- name: OrganizationResponseDto
  property_count: 18
  slug: timbrix-mx-organization-response-dto
- name: RegisterPaymentDto
  property_count: 15
  slug: timbrix-mx-register-payment-dto
jsonld:
- class_count: 94
  name: Timbrix Mx Context
  property_count: 287
  slug: timbrix-mx-context
layout: provider
modified: '2026-11-26'
name: Timbrix
nav: Providers
network: true
overview: 'Timbrix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API Keys API, Audit Logs API, Auth API, and 13 more. Tagged areas include Company, Invoicing, CFDI, and Mexico.


  The Timbrix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Timbrix''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Timbrix Plans Pricing
  plan_count: 4
  slug: timbrix-mx-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Timbrix API Rules
  rule_count: 52
  severity_counts:
    error: 38
    hint: 0
    info: 8
    warn: 6
  slug: timbrix-mx-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.64
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Timbrix Authentication
  slug: timbrix-mx-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Timbrix Domain Security
  slug: timbrix-mx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: timbrix-mx-create-and-download-invoice
  slug: timbrix-mx-create-and-download-invoice
  url: https://artifacts.apis.io/timbrix-mx/skills/timbrix-mx-create-and-download-invoice.md
- name: timbrix-mx-create-product
  slug: timbrix-mx-create-product
  url: https://artifacts.apis.io/timbrix-mx/skills/timbrix-mx-create-product.md
- name: timbrix-mx-customer-lifecycle
  slug: timbrix-mx-customer-lifecycle
  url: https://artifacts.apis.io/timbrix-mx/skills/timbrix-mx-customer-lifecycle.md
- name: timbrix-mx-invite-organization-member
  slug: timbrix-mx-invite-organization-member
  url: https://artifacts.apis.io/timbrix-mx/skills/timbrix-mx-invite-organization-member.md
- name: timbrix-mx-manage-webhooks
  slug: timbrix-mx-manage-webhooks
  url: https://artifacts.apis.io/timbrix-mx/skills/timbrix-mx-manage-webhooks.md
slug: timbrix-mx
tags:
- Company
- Invoicing
- CFDI
- Mexico
website: https://timbrix.mx/
---
