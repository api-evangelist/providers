---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Tratta Agentic Access
  operation_count: 27
  slug: tratta-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Bulk import and export operations
  name: Tratta Bulk Operations API
  slug: tratta-bulk-operations-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Charge processing and management
  name: Tratta Charges API
  slug: tratta-charges-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Secure customer session management
  name: Tratta Customer Sessions API
  slug: tratta-customer-sessions-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Customer account management
  name: Tratta Customers API
  slug: tratta-customers-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Debt account operations and management
  name: Tratta Debt Accounts API
  slug: tratta-debt-accounts-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Payment method storage and management
  name: Tratta Payment Methods API
  slug: tratta-payment-methods-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Payment plan creation and management
  name: Tratta Payment Plans API
  slug: tratta-payment-plans-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Support ticket management
  name: Tratta Tickets API
  slug: tratta-tickets-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Transaction history and reporting
  name: Tratta Transactions API
  slug: tratta-transactions-api
- baseURL: https://api.tratta.io
  baseurl_source: declared
  description: Webhook configuration for event notifications
  name: Tratta Webhooks API
  slug: tratta-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Tratta Webhooks
  slug: tratta-webhooks
collections:
- collection_type: open
  name: Tratta Bulk Operations API
  slug: open-tratta-bulk-operations-api
- collection_type: open
  name: Tratta Bulk Operations Charges API
  slug: open-tratta-charges-api
- collection_type: open
  name: Tratta Bulk Operations Customer Sessions API
  slug: open-tratta-customer-sessions-api
- collection_type: open
  name: Tratta Bulk Operations Customers API
  slug: open-tratta-customers-api
- collection_type: open
  name: Tratta Bulk Operations Debt Accounts API
  slug: open-tratta-debt-accounts-api
- collection_type: open
  name: Tratta Bulk Operations Payment Methods API
  slug: open-tratta-payment-methods-api
- collection_type: open
  name: Tratta Bulk Operations Payment Plans API
  slug: open-tratta-payment-plans-api
- collection_type: open
  name: Tratta Bulk Operations Tickets API
  slug: open-tratta-tickets-api
- collection_type: open
  name: Tratta Bulk Operations Transactions API
  slug: open-tratta-transactions-api
- collection_type: open
  name: Tratta Bulk Operations Webhooks API
  slug: open-tratta-webhooks-api
- collection_type: open
  name: Tratta API
  slug: open-tratta
common:
- group: design
  href: https://artifacts.apis.io/tratta/rules/tratta-rules.yml
  title: ''
  type: Spectral
  url: rules/tratta-rules.yml
- group: design
  href: https://artifacts.apis.io/tratta/rules/tratta-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tratta-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/tratta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tratta/asyncapi/tratta-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tratta-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tratta/data-model/tratta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tratta-data-model.yml
- group: design
  href: https://artifacts.apis.io/tratta/errors/tratta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tratta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tratta/conformance/tratta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tratta-conformance.yml
- group: other
  href: https://artifacts.apis.io/tratta/hosts/tratta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tratta-hosts.yml
- group: other
  href: https://artifacts.apis.io/tratta/vendors/tratta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tratta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tratta.io/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tratta.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tratta.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tratta.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tratta.io/login
- group: commercial
  href: https://artifacts.apis.io/tratta/plans/tratta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tratta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tratta/rate-limits/tratta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tratta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tratta/finops/tratta-finops.yml
  title: ''
  type: FinOps
  url: finops/tratta-finops.yml
- group: other
  href: https://artifacts.apis.io/tratta/capabilities/tratta-capability-edges.yml
  title: Tratta Business Capability Map
  type: X-CapabilityMap
  url: capabilities/tratta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tratta/agentic-access/tratta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tratta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tratta/security/tratta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tratta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tratta/authentication/tratta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tratta-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tratta
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tratta
- group: company
  title: ''
  type: Website
  url: https://www.tratta.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tratta.io/
- group: start
  title: ''
  type: Signup
  url: https://www.tratta.io/
- group: company
  title: ''
  type: Blog
  url: https://www.tratta.io/blog/rss.xml
created: '2025-02-24'
description: Tratta is a debt collection and payment experience platform that provides REST APIs and webhooks for integrating payment plans, billing, customer session management, and collections workflows into existing tech stacks. The platform supports OAuth 2.0 / bearer token authentication and offers sandbox and production environments.
examples:
- key_count: 2
  name: Tratta Create Customer Session Example
  slug: tratta-create-customer-session-example
- key_count: 2
  name: Tratta Create Payment Plan Example
  slug: tratta-create-payment-plan-example
finops:
- has_sources: false
  method: generated
  name: Tratta Finops
  primary_unit: request
  service_category: API
  slug: tratta-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tratta.png
json_schemas:
- name: Tratta Debt Account
  property_count: 8
  slug: tratta-debt-account
- name: Tratta Payment Plan
  property_count: 10
  slug: tratta-payment-plan
json_structures:
- name: Tratta Payment Plan Structure
  property_count: 0
  slug: tratta-payment-plan-structure
jsonld:
- class_count: 35
  name: Tratta Context
  property_count: 0
  slug: tratta-context
layout: provider
modified: '2026-05-19'
name: Tratta
nav: Providers
network: true
overview: 'Tratta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Bulk Operations API, Charges API, Customer Sessions API, and 7 more. Tagged areas include Billing, Collection, Payments, Debt Collection, and Fintech.


  The Tratta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Tratta''s developer surface includes pricing, authentication, documentation, signup flow, engineering blog, and 22 more developer resources.'
plans:
- name: Tratta Plans Pricing
  plan_count: 3
  slug: tratta-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Tratta Rate Limits
  slug: tratta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tratta — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tratta-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Tratta API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: tratta-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.42
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.2
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 70.2
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tratta/tratta-2026-06-20T195633.png
security:
- kind: authentication
  name: Tratta Authentication
  slug: tratta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tratta Domain Security
  slug: tratta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: tratta-create-and-retrieve-charge
  slug: tratta-create-and-retrieve-charge
  url: https://artifacts.apis.io/tratta/skills/tratta-create-and-retrieve-charge.md
- name: tratta-debt-accounts-create-and-retrieve
  slug: tratta-debt-accounts-create-and-retrieve
  url: https://artifacts.apis.io/tratta/skills/tratta-debt-accounts-create-and-retrieve.md
- name: tratta-manage-payment-methods
  slug: tratta-manage-payment-methods
  url: https://artifacts.apis.io/tratta/skills/tratta-manage-payment-methods.md
- name: tratta-webhook-lifecycle
  slug: tratta-webhook-lifecycle
  url: https://artifacts.apis.io/tratta/skills/tratta-webhook-lifecycle.md
slug: tratta
tags:
- Billing
- Collection
- Payments
- Debt Collection
- Fintech
website: https://www.tratta.io/
---
