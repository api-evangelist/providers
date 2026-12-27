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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ext.jodo.in
  baseurl_source: declared
  description: Event delivery surface for the Jodo platform. Jodo POSTs 36 documented events across student master data, manual payments, Flex subscriptions/mandates/instalments, Pay collections and Cred education l
  name: Jodo Webhooks
  slug: jodo-webhooks
- baseURL: https://ext.jodo.in
  baseurl_source: declared
  description: Institute reference data (branches, grades, fee components, discounts) and webhook subscriptions.
  name: Jodo Configuration API
  slug: jodo-configuration-api
- baseURL: https://ext.jodo.in
  baseurl_source: declared
  description: Flexible instalment plans backed by an auto-debit mandate.
  name: Jodo Flex API
  slug: jodo-flex-api
- baseURL: https://ext.jodo.in
  baseurl_source: declared
  description: Checkout orders and shareable hosted payment links.
  name: Jodo Pay API
  slug: jodo-pay-api
- baseURL: https://ext.jodo.in
  baseurl_source: declared
  description: Student master data, fee structures and manual payment reconciliation.
  name: Jodo Students API
  slug: jodo-students-api
- baseURL: https://ext.jodo.in
  baseurl_source: declared
  description: Register ERP/institute users and mint short-lived tokens for Jodo-hosted flows.
  name: Jodo Users API
  slug: jodo-users-api
artifact_total: 17
asyncapis:
- description: Jodo delivers state changes for students, manual payments, Flex instalment plans, Pay collections and Cred education loans as HTTP POST webhooks to a URL the institute registers per event_code. PROVEN
  name: Jodo Webhooks
  slug: jodo-webhooks-asyncapi
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jodo.in/feed.xml
- group: other
  href: https://artifacts.apis.io/jodo/overlays/jodo-integrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jodo-integrations-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.jodo.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.jodo.in/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jodo.in/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jodo.in/getting-started/api-structure/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jodo.in/getting-started/introduction/
- group: auth
  href: https://artifacts.apis.io/jodo/authentication/jodo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jodo-authentication.yml
- group: start
  href: https://artifacts.apis.io/jodo/sandbox/jodo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jodo-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jodo.in/
- group: operate
  href: https://artifacts.apis.io/jodo/lifecycle/jodo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jodo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jodo/lifecycle/jodo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jodo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/jodo/rate-limits/jodo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jodo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jodo/plans/jodo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jodo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jodo/errors/jodo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jodo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jodo/conventions/jodo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jodo-conventions.yml
- group: design
  href: https://artifacts.apis.io/jodo/data-model/jodo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jodo-data-model.yml
- group: design
  href: https://artifacts.apis.io/jodo/conformance/jodo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jodo-conformance.yml
- group: build
  href: https://artifacts.apis.io/jodo/packages/jodo-packages.yml
  title: ''
  type: Packages
  url: packages/jodo-packages.yml
- group: agent
  href: https://artifacts.apis.io/jodo/mcp/jodo-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/jodo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jodo/llms/jodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jodo-llms.txt
- group: agent
  href: https://artifacts.apis.io/jodo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/jodo/security/jodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jodo-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.jodo.in/
- group: company
  title: ''
  type: Blog
  url: https://www.jodo.in/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jodohq
- group: operate
  title: ''
  type: Support
  url: https://www.jodo.in/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.jodo.in/institute/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jodo.in/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jodo.in/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/jodo/terms/jodo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jodo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jodo/privacy/jodo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jodo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jodo/compliance/jodo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jodo-compliance.yml
- group: other
  href: https://artifacts.apis.io/jodo/eligibility/jodo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jodo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jodo/ai-preferences/jodo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jodo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jodo/data-license/jodo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jodo-data-license.yml
created: '2026-08-23'
description: 'Jodo is a Bengaluru-based fintech that automates fee collection for Indian educational institutes — schools, colleges, universities, coaching centres and skilling institutes. Founded in 2020 by Atulya Bhat, Raghav Nagarajan and Koustav Dey, the company says it serves 5,000+ institutes across 90+ cities and has processed over INR 30,000 crore in fees for 25 lakh+ students. Jodo ships three products on one platform: Flex (structured fees paid in instalments through an auto-debit mandate), Pay (student-linked collections, hosted checkout orders and shareable payment links) and Cred (education loans originated with NBFC lending partners). Its public ERP Integrations API lets an institute''s ERP, finance or student-information system register users and students, sync fee structures and discounts, reconcile manual payments, configure instalment schedules, create checkout orders and payment links, and manage webhook subscriptions. Jodo publishes a substantial developer reference at
  docs.jodo.in covering 25 REST operations and 36 webhook events, with documented UAT and production environments, Basic Auth, an error code registry, a retry and idempotency policy, HMAC SHA-256 webhook signatures and published source IP ranges — but no machine-readable OpenAPI or AsyncAPI document, and no public pricing.'
finops:
- has_sources: true
  method: derived
  name: Jodo Finops
  primary_unit: ''
  service_category: ''
  slug: jodo-finops
  template: true
image: https://www.jodo.in/assets/images/icons/favicon.png
layout: provider
modified: '2026-10-06'
name: Jodo
nav: Providers
network: true
overview: 'Jodo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Webhooks, Configuration API, Flex API, and 3 more. Tagged areas include Company, Payments, Education, Fintech, and Fee Collection.


  The Jodo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Jodo''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, engineering blog, support, and 29 more developer resources.'
plans:
- name: Jodo Plans Pricing
  plan_count: 0
  slug: jodo-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Jodo Rate Limits
  slug: jodo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Jodo API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: jodo-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 19.5
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.5
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 28.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 44.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jodo/jodo-2026-09-02T145951.png
security:
- kind: authentication
  name: Jodo Authentication
  slug: jodo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jodo Domain Security
  slug: jodo-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: jodo-collect-adhoc-payment
  slug: jodo-collect-adhoc-payment
  url: https://artifacts.apis.io/jodo/skills/jodo-collect-adhoc-payment.md
- name: jodo-flex-instalment-plan
  slug: jodo-flex-instalment-plan
  url: https://artifacts.apis.io/jodo/skills/jodo-flex-instalment-plan.md
- name: jodo-onboard-student-push
  slug: jodo-onboard-student-push
  url: https://artifacts.apis.io/jodo/skills/jodo-onboard-student-push.md
- name: jodo-receive-webhooks
  slug: jodo-receive-webhooks
  url: https://artifacts.apis.io/jodo/skills/jodo-receive-webhooks.md
slug: jodo
tags:
- Company
- Payments
- Education
- Fintech
- Fee Collection
- Lending
- India
- Webhook
- ERP Integration
- Financial Services
website: https://www.jodo.in/
---
