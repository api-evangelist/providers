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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 0
  name: Maesn Agentic Access
  operation_count: 145
  slug: maesn-agentic-access
  summary_line: 145 operations · 60 acting
api_count: 1
apis:
- baseURL: https://api.maesn.dev
  baseurl_source: declared
  description: The accounting API from Maesn — 91 operation(s) for accounting.
  name: Maesn Accounting API
  slug: maesn-accounting-api
- baseURL: https://api.maesn.dev
  baseurl_source: declared
  description: The auth API from Maesn — 4 operation(s) for auth.
  name: Maesn Auth API
  phrasing_intents:
  - id: systemLoginUrl
    intent: Get a login URL for a target system
    question: How do I get a login URL for a target system?
  - id: postAuthByTARGETSYSTEM
    intent: Start a login flow for a target system
    question: How do I start a login flow for a target system?
  - id: createEndUserAccount
    intent: Create an end user account for a target system
    question: How do I create an end user account for a target system?
  - id: getEnvironments
    intent: List authentication environments
    question: Which authentication environments are available?
  - id: getCompanies
    intent: List companies in an environment
    question: Which companies exist in an environment?
  phrasing_ops: 5
  slug: maesn-auth-api
- baseURL: https://api.maesn.dev
  baseurl_source: declared
  description: The tenants API from Maesn — 6 operation(s) for tenants.
  name: Maesn Tenants API
  phrasing_intents:
  - id: updateSubmissionPageStyle
    intent: Set the submission page style
    question: How do I change the colors of the end user submission page?
  - id: systemRegistration
    intent: Register a target system
    question: How do I register a new target system with its client ID and secret?
  - id: addCallbackUrl
    intent: Add callback URLs for a tenant
    question: How do I set the callback URL for a tenant?
  - id: getEndUserList
    intent: List end users
    question: Who are the end users registered on my tenant?
  - id: deleteEndUser
    intent: Delete an end user
    question: How do I delete an end user from my tenant?
  - id: createSigningSecret
    intent: Create a signing secret
    question: How do I generate a new signing secret for my tenant?
  phrasing_ops: 6
  slug: maesn-tenants-api
- baseURL: https://api.maesn.dev
  baseurl_source: declared
  description: The user API from Maesn — 1 operation(s) for user.
  name: Maesn User API
  phrasing_intents:
  - id: getUserInfo
    intent: Get the connected user's info
    question: Who is the user behind this Maesn account connection?
  phrasing_ops: 1
  slug: maesn-user-api
- baseURL: https://api.maesn.dev
  baseurl_source: declared
  description: The webhook API from Maesn — 2 operation(s) for webhook.
  name: Maesn Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are registered for my company?
  - id: createWebhook
    intent: Register a webhook
    question: How do I get notified when a new order comes in?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 3
  slug: maesn-webhook-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/maesn/capabilities/maesn-capability-edges.yml
  title: Maesn Business Capability Map
  type: CapabilityMap
  url: capabilities/maesn-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.maesn.com/guides/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.maesn.com/
- group: agent
  href: https://artifacts.apis.io/maesn/agentic-access/maesn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maesn-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/maesn/rate-limits/maesn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maesn-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/maesn/rules/maesn-rules.yml
  title: ''
  type: Spectral
  url: rules/maesn-rules.yml
- group: design
  href: https://artifacts.apis.io/maesn/json-ld/maesn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maesn-context.jsonld
- group: design
  href: https://artifacts.apis.io/maesn/vocabulary/maesn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maesn-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maesn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maesn/data-model/maesn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maesn-data-model.yml
- group: operate
  href: https://artifacts.apis.io/maesn/changelog/maesn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maesn-changelog.yml
- group: design
  href: https://artifacts.apis.io/maesn/conventions/maesn-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/maesn-conventions.yml
- group: design
  href: https://artifacts.apis.io/maesn/conventions/maesn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maesn-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.maesn.com/security/
- group: auth
  href: https://artifacts.apis.io/maesn/authentication/maesn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maesn-authentication.yml
- group: design
  href: https://artifacts.apis.io/maesn/conformance/maesn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maesn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maesn/llms/maesn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maesn-llms.txt
- group: other
  href: https://artifacts.apis.io/maesn/a2a/maesn-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/maesn-a2a.yml
- group: agent
  href: https://artifacts.apis.io/maesn/well-known/maesn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maesn-well-known.yml
- group: other
  href: https://artifacts.apis.io/maesn/hosts/maesn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maesn-hosts.yml
- group: other
  href: https://artifacts.apis.io/maesn/vendors/maesn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maesn-vendors.yml
- group: build
  href: https://artifacts.apis.io/maesn/packages/maesn-packages.yml
  title: ''
  type: SDKs
  url: packages/maesn-packages.yml
- group: build
  href: https://artifacts.apis.io/maesn/packages/maesn-packages.yml
  title: ''
  type: Packages
  url: packages/maesn-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maesn.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://www.maesn.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maesn.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maesndev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.maesn.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.maesn.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/maesn/security/maesn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maesn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maesn/security/maesn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maesn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maesn.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maesn.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.maesn.com/blog/
- group: commercial
  href: https://artifacts.apis.io/maesn/terms/maesn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maesn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maesn/privacy/maesn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maesn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maesn/compliance/maesn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maesn-compliance.yml
- group: other
  href: https://artifacts.apis.io/maesn/eligibility/maesn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maesn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/maesn/data-license/maesn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maesn-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.maesn.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.maesn.com/.well-known/skills/index.json
created: '2026-10-20'
description: Maesn provides a unified REST API that connects to major ERP and accounting systems such as DATEV, Sage, and Exact Online. It offers normalized data, authentication, and webhook support, enabling developers to integrate multiple financial platforms through a single endpoint.
image: https://www.maesn.com/images/brand/maesn-logo.svg
json_schemas:
- name: BaseResponseDto
  property_count: 2
  slug: maesn-base-response-dto
- name: BillResponseDto
  property_count: 32
  slug: maesn-bill-response-dto
- name: CallbackUrlRegistrationDto
  property_count: 2
  slug: maesn-callback-url-registration-dto
- name: CompanyResponseDto
  property_count: 6
  slug: maesn-company-response-dto
- name: CreateBillRequestDto
  property_count: 29
  slug: maesn-create-bill-request-dto
- name: CreateEndUserRequestDto
  property_count: 8
  slug: maesn-create-end-user-request-dto
- name: CreateVendorCreditRequestDto
  property_count: 29
  slug: maesn-create-vendor-credit-request-dto
- name: CreateWebhookRequestDto
  property_count: 3
  slug: maesn-create-webhook-request-dto
- name: EndUserResponseDto
  property_count: 4
  slug: maesn-end-user-response-dto
- name: EnvironmentResponseDto
  property_count: 5
  slug: maesn-environment-response-dto
- name: InvoiceResponseDto
  property_count: 30
  slug: maesn-invoice-response-dto
- name: PostAuthRequestDto
  property_count: 7
  slug: maesn-post-auth-request-dto
- name: SystemRegistrationDto
  property_count: 3
  slug: maesn-system-registration-dto
- name: UpdateBillRequestDto
  property_count: 29
  slug: maesn-update-bill-request-dto
- name: UserInfoDto
  property_count: 4
  slug: maesn-user-info-dto
- name: VendorCreditResponseDto
  property_count: 32
  slug: maesn-vendor-credit-response-dto
- name: WebhookResponseDto
  property_count: 5
  slug: maesn-webhook-response-dto
- name: WebhookResponseDtoWithSecret
  property_count: 6
  slug: maesn-webhook-response-dto-with-secret
jsonld:
- class_count: 120
  name: Maesn Context
  property_count: 265
  slug: maesn-context
layout: provider
modified: '2026-10-20'
name: Maesn
nav: Providers
network: true
overview: 'Maesn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounting API, Auth API, Tenants API, and 2 more. Tagged areas include ERP, Accounting, Integration, and Software-as-a-Service.


  The Maesn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Maesn''s developer surface includes getting-started guide, documentation, changelog, authentication, API reference, pricing, engineering blog, and 34 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 9
  name: Maesn Rate Limits
  slug: maesn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Maesn API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 6
  slug: maesn-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.14
  coverage:
    artifact_dirs: 38
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 57.1
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maesn/maesn-2026-11-03T135210.png
security:
- kind: authentication
  name: Maesn Authentication
  slug: maesn-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Maesn Domain Security
  slug: maesn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Maesn Trust Center
  slug: maesn-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 2
skills:
- name: maesn-setup-tenant
  slug: maesn-setup-tenant
  url: https://artifacts.apis.io/maesn/skills/maesn-setup-tenant.md
- name: maesn-webhook-management
  slug: maesn-webhook-management
  url: https://artifacts.apis.io/maesn/skills/maesn-webhook-management.md
slug: maesn
tags:
- ERP
- Accounting
- Integration
- Software-as-a-Service
website: https://www.maesn.com/
---
