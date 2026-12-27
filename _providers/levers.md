---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Levers Agentic Access
  operation_count: 32
  slug: levers-agentic-access
  summary_line: 32 operations · 22 acting
api_count: 3
apis:
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The ai-features API from Levers, for ai-features.
  name: Levers AI Features API
  slug: levers-ai-features-api
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The call-data API from Levers, for call-data.
  name: Levers Call Data API
  slug: levers-call-data-api
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The contact API from Levers, for contact.
  name: Levers Contact API
  slug: levers-contact-api
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The invoice API from Levers, for invoice.
  name: Levers Invoice API
  slug: levers-invoice-api
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The nhc API from Levers, for nhc.
  name: Levers Nhc API
  slug: levers-nhc-api
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The Phone Calls API from Levers, for phone calls.
  name: Levers Phone Calls API
  slug: levers-phone-calls-api
- baseURL: https://api.dev.uselevers.com/api-service/v1
  baseurl_source: declared
  description: The public API from Levers, for public.
  name: Levers Public API
  slug: levers-public-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/levers/agentic-access/levers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/levers-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/levers/rate-limits/levers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/levers-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/levers/rules/levers-rules.yml
  title: ''
  type: Spectral
  url: rules/levers-rules.yml
- group: design
  href: https://artifacts.apis.io/levers/json-ld/levers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/levers-context.jsonld
- group: design
  href: https://artifacts.apis.io/levers/vocabulary/levers-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/levers-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/levers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/levers/data-model/levers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/levers-data-model.yml
- group: design
  href: https://artifacts.apis.io/levers/conventions/levers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/levers-conventions.yml
- group: start
  href: https://artifacts.apis.io/levers/sandbox/levers-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/levers-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/levers/lifecycle/levers-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/levers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/levers/lifecycle/levers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/levers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/levers/errors/levers-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/levers-problem-types.yml
- group: design
  href: https://artifacts.apis.io/levers/conformance/levers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/levers-conformance.yml
- group: other
  href: https://artifacts.apis.io/levers/overlays/levers-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/levers-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/levers/llms/levers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levers-llms.txt
- group: other
  href: https://artifacts.apis.io/levers/a2a/levers-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/levers-a2a.yml
- group: agent
  href: https://artifacts.apis.io/levers/well-known/levers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/levers-well-known.yml
- group: other
  href: https://artifacts.apis.io/levers/hosts/levers-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/levers-hosts.yml
- group: build
  href: https://artifacts.apis.io/levers/integrations/levers-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/levers-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/levers/vendors/levers-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/levers-vendors.yml
- group: auth
  href: https://artifacts.apis.io/levers/authentication/levers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/levers-authentication.yml
- group: auth
  href: https://artifacts.apis.io/levers/security/levers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uselevers.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.uselevers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uselevers.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.uselevers.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uselevers.com/quickstart
- group: design
  title: ''
  type: Webhooks
  url: https://docs.uselevers.com/webhooks
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.uselevers.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.uselevers.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://www.uselevers.com/faq
- group: company
  title: ''
  type: About
  url: https://www.uselevers.com/about-us
- group: start
  title: ''
  type: Login
  url: https://app.uselevers.com/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uselevers.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uselevers.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uselevers/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/uselevers
created: '2026-12-23'
description: Levers (uselevers.com) is a Y Combinator-backed B2B receivables collection platform for finance teams. It syncs a company's ERP, email, payment gateway and bank accounts, uses AI to send personalized payment follow-ups across email, phone, SMS and WhatsApp, reconciles incoming payments against invoices, assesses customer credit risk, and offers a B2B payment portal. Its developer documentation describes a RESTful API authenticated with client_id/client_secret JWT tokens, AI outbound phone-call endpoints for collections, and Svix-signed webhooks for account events.
image: https://cdn.prod.website-files.com/667582d0a4595ac186003a30/669aff033253c37fd0421475_open-graph.png
json_schemas:
- name: CreateContact
  property_count: 42
  slug: levers-create-contact
- name: GetContactDetailsResp
  property_count: 35
  slug: levers-get-contact-details-resp
- name: GetContactResp
  property_count: 53
  slug: levers-get-contact-resp
- name: GetInvoiceDetailsRespApiService
  property_count: 29
  slug: levers-get-invoice-details-resp-api-service
- name: ProjectRequest
  property_count: 23
  slug: levers-project-request
- name: UpdateContactAPIService
  property_count: 42
  slug: levers-update-contact-apiservice
jsonld:
- class_count: 69
  name: Levers Context
  property_count: 210
  slug: levers-context
layout: provider
modified: '2026-12-23'
name: Levers
nav: Providers
network: true
overview: 'Levers publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI Features API, Call Data API, Contact API, and 4 more. Tagged areas include Company, Accounts Receivable, Collection, B2B Payments, and Fintech.


  The Levers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Levers'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, FAQ, and 30 more developer resources.'
plans:
- name: Levers Plans Pricing
  plan_count: 0
  slug: levers-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Levers Rate Limits
  slug: levers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Levers API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 5
  slug: levers-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Levers Authentication
  slug: levers-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Levers Domain Security
  slug: levers-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: levers-manage-contacts
  slug: levers-manage-contacts
  url: https://artifacts.apis.io/levers/skills/levers-manage-contacts.md
- name: levers-record-invoice-payment
  slug: levers-record-invoice-payment
  url: https://artifacts.apis.io/levers/skills/levers-record-invoice-payment.md
- name: levers-run-ai-collections-call
  slug: levers-run-ai-collections-call
  url: https://artifacts.apis.io/levers/skills/levers-run-ai-collections-call.md
slug: levers
tags:
- Company
- Accounts Receivable
- Collection
- B2B Payments
- Fintech
- Bank Reconciliation
- Webhook
- Artificial Intelligence
website: https://www.uselevers.com/
---
