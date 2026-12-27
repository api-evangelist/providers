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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://amt-api.sunculture.io/api
  baseurl_source: declared
  description: The AMT (Account Management Tool) Backend API, documented at docs.sunculture.io, is a RESTful JSON API with JWT bearer authentication for customer lifecycle management, accounts, KYC, payments and rec
  name: SunCulture AMT Backend API
  slug: sunculture2-api
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/sunculture2/integrations/sunculture2-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sunculture2-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/sunculture2/rate-limits/sunculture2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sunculture2-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/rules/sunculture2-rules.yml
  title: ''
  type: Spectral
  url: rules/sunculture2-rules.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/json-ld/sunculture2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sunculture2-context.jsonld
- group: design
  href: https://artifacts.apis.io/sunculture2/vocabulary/sunculture2-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sunculture2-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sunculture2/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/data-model/sunculture2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunculture2-data-model.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/conventions/sunculture2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sunculture2-conventions.yml
- group: start
  href: https://artifacts.apis.io/sunculture2/sandbox/sunculture2-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sunculture2-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sunculture2/authentication/sunculture2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunculture2-authentication.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/lifecycle/sunculture2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sunculture2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/errors/sunculture2-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunculture2-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sunculture2/conformance/sunculture2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunculture2-conformance.yml
- group: other
  href: https://artifacts.apis.io/sunculture2/overlays/sunculture2-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sunculture2-openapi-generated-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sunculture2/hosts/sunculture2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunculture2-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunculture2/vendors/sunculture2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunculture2-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sunculture2/security/sunculture2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunculture2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunculture.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sunculture.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sunculture.io/docs/amt/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sunculture.io/docs/amt/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sunculture
- group: company
  title: ''
  type: Blog
  url: https://sunculture.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://sunculture.io/news/
- group: operate
  title: ''
  type: Support
  url: https://sunculture.io/help-faqs/
- group: operate
  title: ''
  type: Contact
  url: https://sunculture.io/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunculture.io/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://sunculture.io/sign-up/
- group: start
  title: ''
  type: Login
  url: https://my.sunculture.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sunculture.io/
created: '2026-12-22'
description: SunCulture is a Nairobi, Kenya based off-grid solar company serving smallholder farmers, selling solar water pumps and irrigation systems such as the RainMaker pumps and ClimateSmart Battery, along with lighting, mobile charging, climate insurance (SunCulture Protect) and a carbon-market program for solar pumps. Its technical documentation site at docs.sunculture.io describes internal platforms including the AMT (Account Management Tool) backend API for customer lifecycle management, payment processing and commission calculations, with a public status page for its AMT, FMA and M-Pesa services.
image: https://sunculture.io/wp-content/uploads/2022/05/sunculture-seo-banner.jpg
json_schemas:
- name: PostAccountsRequest
  property_count: 4
  slug: sunculture2-post-accounts-request
- name: PostAuthRegisterRequest
  property_count: 4
  slug: sunculture2-post-auth-register-request
- name: PostCustomersRequest
  property_count: 5
  slug: sunculture2-post-customers-request
- name: PostPaymentsRequest
  property_count: 5
  slug: sunculture2-post-payments-request
- name: PostWebhooksPaymentsMpesaRequest
  property_count: 7
  slug: sunculture2-post-webhooks-payments-mpesa-request
- name: PutCustomersIdKycRequest
  property_count: 3
  slug: sunculture2-put-customers-id-kyc-request
jsonld:
- class_count: 24
  name: Sunculture2 Context
  property_count: 36
  slug: sunculture2-context
layout: provider
modified: '2026-12-24'
name: SunCulture
nav: Providers
network: true
overview: 'SunCulture is listed with 1 API on the [APIs.io](https://apis.io/) network: AMT Backend API. Tagged areas include Company, Solar Energy, Agriculture, Irrigation, and Off-Grid.


  The SunCulture catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SunCulture''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 23 more developer resources.'
plans:
- name: SunCulture Plans Pricing
  plan_count: 0
  slug: sunculture2-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: SunCulture Rate Limits
  slug: sunculture2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: SunCulture API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: sunculture2-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 13.2
      score: 11.7
      weight: 0.15
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.48
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 67.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SunCulture Authentication
  slug: sunculture2-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SunCulture Domain Security
  slug: sunculture2-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: sunculture2-create-and-retrieve-payment
  slug: sunculture2-create-and-retrieve-payment
  url: https://artifacts.apis.io/sunculture2/skills/sunculture2-create-and-retrieve-payment.md
- name: sunculture2-customer-onboarding
  slug: sunculture2-customer-onboarding
  url: https://artifacts.apis.io/sunculture2/skills/sunculture2-customer-onboarding.md
- name: sunculture2-invoice-workflow
  slug: sunculture2-invoice-workflow
  url: https://artifacts.apis.io/sunculture2/skills/sunculture2-invoice-workflow.md
- name: sunculture2-invoicing
  slug: sunculture2-invoicing
  url: https://artifacts.apis.io/sunculture2/skills/sunculture2-invoicing.md
- name: sunculture2-payment-reconciliation
  slug: sunculture2-payment-reconciliation
  url: https://artifacts.apis.io/sunculture2/skills/sunculture2-payment-reconciliation.md
slug: sunculture2
tags:
- Company
- Solar Energy
- Agriculture
- Irrigation
- Off-Grid
- Climate
- Kenya
website: https://sunculture.io
---
