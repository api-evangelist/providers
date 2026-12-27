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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: na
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Debbie Collect Agentic Access
  operation_count: 23
  slug: debbie-collect-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Billing API from Debbie Collect — 1 operation(s) for billing.
  name: Debbie Collect Billing API
  slug: debbie-collect-billing-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Case Vouchers API from Debbie Collect — 1 operation(s) for case vouchers.
  name: Debbie Collect Case Vouchers API
  slug: debbie-collect-case-vouchers-api
- baseURL: https://creditor.debbie.dk/api
  baseurl_source: contract
  description: The Cases API from Debbie Collect — 2 operation(s) for cases.
  name: Debbie Collect Cases API
  slug: debbie-collect-cases-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Creditors API from Debbie Collect — 2 operation(s) for creditors.
  name: Debbie Collect Creditors API
  slug: debbie-collect-creditors-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Customers API from Debbie Collect — 2 operation(s) for customers.
  name: Debbie Collect Customers API
  slug: debbie-collect-customers-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Files API from Debbie Collect — 2 operation(s) for files.
  name: Debbie Collect Files API
  slug: debbie-collect-files-api
- baseURL: https://creditor.debbie.dk/api
  baseurl_source: contract
  description: The Payments API from Debbie Collect — 1 operation(s) for payments.
  name: Debbie Collect Payments API
  slug: debbie-collect-payments-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Properties API from Debbie Collect — 1 operation(s) for properties.
  name: Debbie Collect Properties API
  slug: debbie-collect-properties-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Updates API from Debbie Collect — 2 operation(s) for updates.
  name: Debbie Collect Updates API
  slug: debbie-collect-updates-api
- baseURL: https://api.debbie.dk
  baseurl_source: declared
  description: The Webhooks API from Debbie Collect — 2 operation(s) for webhooks.
  name: Debbie Collect Webhooks API
  slug: debbie-collect-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: Debbie Client API
  slug: open-debbie-client-api
- collection_type: open
  name: Debbie Client Billing API
  slug: open-debbie-collect-billing-api
- collection_type: open
  name: Debbie Client Billing Case Vouchers API
  slug: open-debbie-collect-case-vouchers-api
- collection_type: open
  name: Debbie Client Billing Cases API
  slug: open-debbie-collect-cases-api
- collection_type: open
  name: Debbie Client Billing Creditors API
  slug: open-debbie-collect-creditors-api
- collection_type: open
  name: Debbie Client Billing Customers API
  slug: open-debbie-collect-customers-api
- collection_type: open
  name: Debbie Client Billing Files API
  slug: open-debbie-collect-files-api
- collection_type: open
  name: Debbie Client Billing Payments API
  slug: open-debbie-collect-payments-api
- collection_type: open
  name: Debbie Client Billing Properties API
  slug: open-debbie-collect-properties-api
- collection_type: open
  name: Debbie Client Billing Updates API
  slug: open-debbie-collect-updates-api
- collection_type: open
  name: Debbie Client Billing Webhooks API
  slug: open-debbie-collect-webhooks-api
- collection_type: open
  name: Debbie Platform API
  slug: open-debbie-platform-api
common:
- group: commercial
  href: https://artifacts.apis.io/debbie-collect/plans/debbie-collect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/debbie-collect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/debbie-collect/rate-limits/debbie-collect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/debbie-collect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/debbie-collect/finops/debbie-collect-finops.yml
  title: ''
  type: FinOps
  url: finops/debbie-collect-finops.yml
- group: other
  href: https://artifacts.apis.io/debbie-collect/capabilities/debbie-collect-capability-edges.yml
  title: Debbie Collect Business Capability Map
  type: CapabilityMap
  url: capabilities/debbie-collect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/debbie-collect/agentic-access/debbie-collect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debbie-collect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/debbie-collect/security/debbie-collect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debbie-collect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/debbie-collect/authentication/debbie-collect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/debbie-collect-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/debbie-rewards
- group: company
  title: ''
  type: Website
  url: https://debbiecollect.com/
- group: docs
  title: ''
  type: API Documentation
  url: https://debbiecollect.com/api-documentation
- group: operate
  title: ''
  type: StatusPage
  url: https://debbie.freshstatus.io
- group: auth
  title: ''
  type: Security & Compliance
  url: https://debbiecollect.com/security-compliance-2
- group: company
  title: ''
  type: Blog
  url: https://debbiecollect.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:api-support@debbie.dk
- group: design
  href: https://artifacts.apis.io/debbie-collect/json-ld/debbie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/debbie-context.jsonld
- group: design
  href: https://artifacts.apis.io/debbie-collect/vocabulary/debbie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/debbie-vocabulary.yml
created: '2025-02-24'
description: Debbie (Debbie Collect, operated by Intellitech Systems A/S) is an AI-driven SaaS platform that automates debt collection and accounts receivable management. Companies, collection agencies, and law firms use Debbie to run digital reminder flows, debtor dialogue, payment plans, and case management. Debbie publishes two RESTful APIs - a Platform API for collectors integrating Debbie into existing systems, and a Client API for creditors creating cases and exchanging payment data.
finops:
- has_sources: false
  method: generated
  name: Debbie Collect Finops
  primary_unit: request
  service_category: API
  slug: debbie-collect-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/debbie-collect.png
json_schemas:
- name: Debbie Case
  property_count: 11
  slug: debbie-case
- name: Debbie Customer
  property_count: 9
  slug: debbie-customer
jsonld:
- class_count: 5
  name: Debbie Context
  property_count: 10
  slug: debbie-context
layout: provider
modified: '2026-05-19'
name: Debbie Collect
nav: Providers
network: true
overview: 'Debbie Collect publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Billing API, Case Vouchers API, Cases API, and 7 more. Tagged areas include Accounts Receivable, Collection, Debt Collection, Fintech, and Payments.


  The Debbie Collect catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Debbie Collect''s developer surface includes authentication, engineering blog, support, and 13 more developer resources.'
plans:
- name: Debbie Collect Plans Pricing
  plan_count: 3
  slug: debbie-collect-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Debbie Collect Rate Limits
  slug: debbie-collect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Debbie Collect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: debbie-collect-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Debbie Collect — debbie platform api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: debbie-platform-api-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 17
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 62.8
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/debbie-collect/debbie-collect-2026-06-20T175744.png
security:
- kind: authentication
  name: Debbie Collect Authentication
  slug: debbie-collect-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Debbie Collect Domain Security
  slug: debbie-collect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: debbie-collect
tags:
- Accounts Receivable
- Collection
- Debt Collection
- Fintech
- Payments
- Software-as-a-Service
website: https://debbiecollect.com/
---
