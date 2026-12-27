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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 8
  name: FUSE Health Agentic Access
  operation_count: 233
  slug: fusehealth-com-agentic-access
  summary_line: 233 operations · 126 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Affiliate/referral module. Requires a plan that includes Affiliates, resolved from the key's clinic (403 AFFILIATES_TIER_REQUIRED otherwise). The brand pays its affiliates directly from its own accoun
  name: FUSE Health Affiliate Program API
  slug: fusehealth-com-affiliate-program-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Key management uses a brand-admin JWT (from /auth/signin), NOT an API key. Everything else uses x-api-key.
  name: FUSE Health Auth & Key Management API
  slug: fusehealth-com-auth-key-management-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Billing API from FUSE Health — 9 operation(s) for billing.
  name: FUSE Health Billing API
  slug: fusehealth-com-billing-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Checkout Sessions API from FUSE Health — 2 operation(s) for checkout sessions.
  name: FUSE Health Checkout Sessions API
  slug: fusehealth-com-checkout-sessions-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Connect the brand's OWN CRM (GoHighLevel). Requires a plan that includes CRM integration (403 CRM_TIER_REQUIRED otherwise).
  name: FUSE Health CRM · Connection API
  slug: fusehealth-com-crm-connection-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The CRM · Contacts API from FUSE Health — 4 operation(s) for crm · contacts.
  name: FUSE Health CRM · Contacts API
  slug: fusehealth-com-crm-contacts-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The CRM · Sequences API from FUSE Health — 4 operation(s) for crm · sequences.
  name: FUSE Health CRM · Sequences API
  slug: fusehealth-com-crm-sequences-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The CRM · Tags API from FUSE Health — 4 operation(s) for crm · tags.
  name: FUSE Health CRM · Tags API
  slug: fusehealth-com-crm-tags-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The CRM · Templates API from FUSE Health — 4 operation(s) for crm · templates.
  name: FUSE Health CRM · Templates API
  slug: fusehealth-com-crm-templates-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Storefront/portal config (CustomWebsite). No PHI. logo-proxy is a CORS-convenience byte proxy.
  name: FUSE Health Custom Website API
  slug: fusehealth-com-custom-website-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Customers API from FUSE Health — 1 operation(s) for customers.
  name: FUSE Health Customers API
  slug: fusehealth-com-customers-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Clinic-level aggregates only (recent-activity is HIPAA-scrubbed). Reads take clinicId from the key, never the query.
  name: FUSE Health Dashboard & Analytics API
  slug: fusehealth-com-dashboard-analytics-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Moving a Developer Preview sandbox to a live brand. Sandbox keys only; a live brand's key is told it is already live.
  name: FUSE Health Developer Sandbox API
  slug: fusehealth-com-developer-sandbox-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Global-product intake-form builder (TenantProductForm rows).
  name: FUSE Health Forms & Global Products API
  slug: fusehealth-com-forms-global-products-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Intake Requests API from FUSE Health — 1 operation(s) for intake requests.
  name: FUSE Health Intake Requests API
  slug: fusehealth-com-intake-requests-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Misc / Uploads API from FUSE Health — 10 operation(s) for misc / uploads.
  name: FUSE Health Misc / Uploads API
  slug: fusehealth-com-misc-uploads-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Onboarding API from FUSE Health — 5 operation(s) for onboarding.
  name: FUSE Health Onboarding API
  slug: fusehealth-com-onboarding-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Orders API from FUSE Health — 8 operation(s) for orders.
  name: FUSE Health Orders API
  slug: fusehealth-com-orders-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Organization API from FUSE Health — 11 operation(s) for organization.
  name: FUSE Health Organization API
  slug: fusehealth-com-organization-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: 'Clinic settings: the clinic record, fee configuration, organization profile, SendGrid email-domain authentication and logo upload.'
  name: FUSE Health Organization & Clinic API
  slug: fusehealth-com-organization-clinic-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Page Builder API from FUSE Health — 5 operation(s) for page builder.
  name: FUSE Health Page Builder API
  slug: fusehealth-com-page-builder-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Payouts & Refunds API from FUSE Health — 5 operation(s) for payouts & refunds.
  name: FUSE Health Payouts & Refunds API
  slug: fusehealth-com-payouts-refunds-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Products & Catalog API from FUSE Health — 14 operation(s) for products & catalog.
  name: FUSE Health Products & Catalog API
  slug: fusehealth-com-products-catalog-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Shared FUSE catalogues (global by design — same posture as GET /config/fees). No clinic filter, no PHI.
  name: FUSE Health Program Templates & Titration API
  slug: fusehealth-com-program-templates-titration-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The program surface. Every /:id path is scoped to the key's clinic (404 on anything it does not own).
  name: FUSE Health Programs API
  slug: fusehealth-com-programs-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Incoming patient-initiated refund-request triage. Approving a request moves real money.
  name: FUSE Health Refund Requests API
  slug: fusehealth-com-refund-requests-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Patient support threads + tickets. Contains patient PHI (authors + messages). Every handler 404s anything outside the key's clinic.
  name: FUSE Health Support & Conversations API
  slug: fusehealth-com-support-conversations-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Brand-staff management — staff identity and 2FA status, and granting or revoking FUSE platform access.
  name: FUSE Health Team & Users API
  slug: fusehealth-com-team-users-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: Legacy treatment surface (programs are the modern surface).
  name: FUSE Health Treatments API
  slug: fusehealth-com-treatments-api
- baseURL: https://api-dev.fusehealth.com
  baseurl_source: declared
  description: The Webhooks API from FUSE Health — 2 operation(s) for webhooks.
  name: FUSE Health Webhooks API
  slug: fusehealth-com-webhooks-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/fusehealth-com/capabilities/fusehealth-com-capability-edges.yml
  title: FUSE Health Business Capability Map
  type: CapabilityMap
  url: capabilities/fusehealth-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fusehealth-com/agentic-access/fusehealth-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fusehealth-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fusehealth-com/plans/fusehealth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fusehealth-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fusehealth-com/rules/fusehealth-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fusehealth-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fusehealth-com/json-ld/fusehealth-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fusehealth-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fusehealth-com/vocabulary/fusehealth-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fusehealth-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fusehealth-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fusehealth-com/data-model/fusehealth-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fusehealth-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fusehealth-com/conventions/fusehealth-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fusehealth-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fusehealth-com/authentication/fusehealth-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fusehealth-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fusehealth-com/errors/fusehealth-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fusehealth-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fusehealth-com/conformance/fusehealth-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fusehealth-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fusehealth-com/llms/fusehealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fusehealth-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fusehealth-com/well-known/fusehealth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fusehealth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fusehealth-com/hosts/fusehealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fusehealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fusehealth-com/vendors/fusehealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fusehealth-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fusehealth.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.fusehealth.com/signin
- group: auth
  href: https://artifacts.apis.io/fusehealth-com/security/fusehealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fusehealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fusehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fusehealth.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.fusehealth.com/developers/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fusehealth.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.fusehealth.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fusehealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fusehealth.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.papermark.com/api/mcp
  - status: 401
    url: https://docs.fusehealth.com/api/mcp
  - status: 200
    url: https://fusehealth.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: FUSE Health provides a white‑label telehealth infrastructure enabling operators to launch peptide brands and D2C telehealth businesses quickly. The platform offers licensed prescribers, pharmacy fulfillment, and a customizable patient portal, allowing businesses to go live in under seven days without a medical license. Over 50 operators already run their brands on FUSE, benefiting from integrated compliance, AI connectors, and robust API access.
image: https://www.fusehealth.com/images/og-default.png
json_schemas:
- name: BrandBalance
  property_count: 6
  slug: fusehealth-com-brand-balance
- name: BrandTreatment
  property_count: 8
  slug: fusehealth-com-brand-treatment
- name: BuildChecklist
  property_count: 6
  slug: fusehealth-com-build-checklist
- name: CheckoutSessionCreate
  property_count: 3
  slug: fusehealth-com-checkout-session-create
- name: Contact
  property_count: 14
  slug: fusehealth-com-contact
- name: CrmStatus
  property_count: 4
  slug: fusehealth-com-crm-status
- name: Customer
  property_count: 10
  slug: fusehealth-com-customer
- name: HelpDoc
  property_count: 6
  slug: fusehealth-com-help-doc
- name: MessageTemplate
  property_count: 12
  slug: fusehealth-com-message-template
- name: OrderBrandView
  property_count: 21
  slug: fusehealth-com-order-brand-view
- name: PayoutItem
  property_count: 10
  slug: fusehealth-com-payout-item
- name: Product
  property_count: 13
  slug: fusehealth-com-product
- name: ProgramOrderQuote
  property_count: 14
  slug: fusehealth-com-program-order-quote
- name: Sequence
  property_count: 11
  slug: fusehealth-com-sequence
- name: SequenceSkipReason
  property_count: 0
  slug: fusehealth-com-sequence-skip-reason
- name: SequenceSkip
  property_count: 2
  slug: fusehealth-com-sequence-skip
- name: SupportAiSettings
  property_count: 3
  slug: fusehealth-com-support-ai-settings
- name: Tag
  property_count: 9
  slug: fusehealth-com-tag
- name: Treatment
  property_count: 8
  slug: fusehealth-com-treatment
jsonld:
- class_count: 37
  name: Fusehealth Com Context
  property_count: 185
  slug: fusehealth-com-context
layout: provider
modified: '2026-11-09'
name: FUSE Health
nav: Providers
network: true
overview: 'FUSE Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Affiliate Program API, Auth & Key Management API, Billing API, and 27 more. Tagged areas include Telehealth, White Label, Platform, Healthcare, and Peptide.


  The FUSE Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FUSE Health''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: FUSE Health Plans Pricing
  plan_count: 3
  slug: fusehealth-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: FUSE Health API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 10
  slug: fusehealth-com-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.7
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fusehealth-com/fusehealth-com-2026-12-08T211129.png
security:
- kind: authentication
  name: FUSE Health Authentication
  slug: fusehealth-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FUSE Health Domain Security
  slug: fusehealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-products
  slug: fusehealth-com-get-products
  url: https://artifacts.apis.io/fusehealth-com/skills/fusehealth-com-get-products.md
slug: fusehealth-com
tags:
- Telehealth
- White Label
- Platform
- Healthcare
- Peptide
website: https://fusehealth.com/
---
