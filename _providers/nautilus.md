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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Nautilus Agentic Access
  operation_count: 62
  slug: nautilus-agentic-access
  summary_line: 62 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Analytics API from Nautilus, for analytics.
  name: Nautilus Analytics API
  slug: nautilus-analytics-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Automations API from Nautilus, for automations.
  name: Nautilus Automations API
  slug: nautilus-automations-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Cancellations API from Nautilus, for cancellations.
  name: Nautilus Cancellations API
  slug: nautilus-cancellations-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Cases API from Nautilus, for cases.
  name: Nautilus Cases API
  slug: nautilus-cases-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Checkout links API from Nautilus, for checkout links.
  name: Nautilus Checkout links API
  slug: nautilus-checkout-links-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Contact lists API from Nautilus, for contact lists.
  name: Nautilus Contact lists API
  slug: nautilus-contact-lists-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Contacts API from Nautilus, for contacts.
  name: Nautilus Contacts API
  slug: nautilus-contacts-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Contract API from Nautilus, for contract.
  name: Nautilus Contract API
  slug: nautilus-contract-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Forms API from Nautilus, for forms.
  name: Nautilus Forms API
  slug: nautilus-forms-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Inventory API from Nautilus, for inventory.
  name: Nautilus Inventory API
  slug: nautilus-inventory-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: Deprecated noncanonical endpoints retained for compatibility.
  name: Nautilus Legacy API
  slug: nautilus-legacy-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Links API from Nautilus, for links.
  name: Nautilus Links API
  slug: nautilus-links-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Marketing API from Nautilus, for marketing.
  name: Nautilus Marketing API
  slug: nautilus-marketing-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Messaging API from Nautilus, for messaging.
  name: Nautilus Messaging API
  slug: nautilus-messaging-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: Point-of-sale data for the organization that owns the API key. The POS is resolved server-side from that organization; requests never name or select a provider.
  name: Nautilus POS API
  slug: nautilus-pos-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Products API from Nautilus, for products.
  name: Nautilus Products API
  slug: nautilus-products-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Purchases API from Nautilus, for purchases.
  name: Nautilus Purchases API
  slug: nautilus-purchases-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Reports API from Nautilus, for reports.
  name: Nautilus Reports API
  slug: nautilus-reports-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Reviews API from Nautilus, for reviews.
  name: Nautilus Reviews API
  slug: nautilus-reviews-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Sites API from Nautilus, for sites.
  name: Nautilus Sites API
  slug: nautilus-sites-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Surveys API from Nautilus, for surveys.
  name: Nautilus Surveys API
  slug: nautilus-surveys-api
- baseURL: https://app.nautilus.co/api/v1
  baseurl_source: declared
  description: The Vouchers API from Nautilus, for vouchers.
  name: Nautilus Vouchers API
  slug: nautilus-vouchers-api
artifact_total: 35
asyncapis:
- description: ''
  name: Nautilus Webhooks
  slug: nautilus-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nautilus/agentic-access/nautilus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nautilus-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nautilus/plans/nautilus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nautilus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nautilus/rules/nautilus-rules.yml
  title: ''
  type: Spectral
  url: rules/nautilus-rules.yml
- group: design
  href: https://artifacts.apis.io/nautilus/json-ld/nautilus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nautilus-context.jsonld
- group: design
  href: https://artifacts.apis.io/nautilus/vocabulary/nautilus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nautilus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nautilus/asyncapi/nautilus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nautilus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nautilus/data-model/nautilus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nautilus-data-model.yml
- group: design
  href: https://artifacts.apis.io/nautilus/conventions/nautilus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nautilus-conventions.yml
- group: design
  href: https://artifacts.apis.io/nautilus/errors/nautilus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nautilus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nautilus/conformance/nautilus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nautilus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nautilus/llms/nautilus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nautilus-llms.txt
- group: other
  href: https://artifacts.apis.io/nautilus/a2a/nautilus-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nautilus-a2a.yml
- group: agent
  href: https://artifacts.apis.io/nautilus/well-known/nautilus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nautilus-well-known.yml
- group: other
  href: https://artifacts.apis.io/nautilus/hosts/nautilus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nautilus-hosts.yml
- group: other
  href: https://artifacts.apis.io/nautilus/vendors/nautilus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nautilus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nautilus.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nautilus.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nautilus.co/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nautilusengineering
- group: company
  title: ''
  type: Blog
  url: https://www.nautilus.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nautilus.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nautilus.co/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/nautilus/authentication/nautilus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nautilus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nautilus/security/nautilus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nautilus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nautilus.co
created: '2026-12-23'
description: 'Nautilus is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.nautilus.co/og/nautilus-og.png
json_schemas:
- name: Case
  property_count: 15
  slug: nautilus-case
- name: Form
  property_count: 26
  slug: nautilus-form
- name: PosCustomer
  property_count: 14
  slug: nautilus-pos-customer
- name: PosRecurringAccountDetail
  property_count: 16
  slug: nautilus-pos-recurring-account-detail
- name: PosTransaction
  property_count: 18
  slug: nautilus-pos-transaction
- name: Purchase
  property_count: 27
  slug: nautilus-purchase
jsonld:
- class_count: 43
  name: Nautilus Context
  property_count: 301
  slug: nautilus-context
layout: provider
modified: '2026-12-23'
name: Nautilus
nav: Providers
network: true
overview: 'Nautilus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Analytics API, Automations API, Cancellations API, and 19 more. Tagged areas include Car Wash Software, CRM, Marketing Automation, POS Integration, and AI Analytics.


  The Nautilus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nautilus'' developer surface includes pricing, engineering blog, documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: Nautilus Plans Pricing
  plan_count: 1
  slug: nautilus-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nautilus API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 13
  slug: nautilus-rules
score:
  band: developing
  composite: 42.4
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
    base: 42.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 11.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nautilus Authentication
  slug: nautilus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nautilus Domain Security
  slug: nautilus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nautilus
tags:
- Car Wash Software
- CRM
- Marketing Automation
- POS Integration
- AI Analytics
website: https://nautilus.co
---
