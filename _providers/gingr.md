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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 1
  name: Gingr Agentic Access
  operation_count: 208
  slug: gingr-agentic-access
  summary_line: 208 operations · 83 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: Invoices and charges.
  name: Gingr Invoices API
  slug: gingr-invoices-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: Charging and refunding cards on file, invoices, and deposits.
  name: Gingr Payments API
  slug: gingr-payments-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: Pet profiles belonging to an owner.
  name: Gingr Pets API
  slug: gingr-pets-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: Booking Type Rates
  name: Gingr Booking Type Rates API
  slug: gingr-booking-type-rates-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Bookings** group is the core of the Gingr API. A **Booking** (also called a Reservation internally) represents a scheduled service for one or more animals at a specific location and time. The ty
  name: Gingr Bookings API
  slug: gingr-bookings-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Card On File** group manages saved payment methods for a parent. Gingr stores tokenized card details through its payment gateway integration — raw card numbers are never stored or transmitted th
  name: Gingr Card On File API
  slug: gingr-card-on-file-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Config** group exposes read and write endpoints for all organization-level configuration data in Gingr. This includes the lookup tables and settings that everything else depends on — species, br
  name: Gingr Config API
  slug: gingr-config-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Group Classes** group manages enrollment in structured group training and activity sessions. Unlike individual bookings, group classes have a fixed schedule, a capacity limit, and a roster of en
  name: Gingr Group Classes API
  slug: gingr-group-classes-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Parents** group covers everything related to the pet owner — referred to as a **Parent** in Gingr. A Parent is the primary account holder who owns one or more animals and makes bookings. Use thi
  name: Gingr Parents API
  slug: gingr-parents-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: Payment
  name: Gingr Payment API
  slug: gingr-payment-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Precheck** group handles the digital pre-check-in process for bookings. A pre-check collects animal care instructions — feeding, medications, behavioral notes, and custom form answers — before t
  name: Gingr Precheck API
  slug: gingr-precheck-api
- baseURL: https://api.gingr.io/v1
  baseurl_source: declared
  description: The **Upload** group provides endpoints for attaching files to parent and pet records. Supported file types include images (profile photos) and documents (vaccination certificates, signed waivers, etc
  name: Gingr Upload API
  slug: gingr-upload-api
artifact_total: 32
asyncapis:
- description: ''
  name: Gingr Webhooks
  slug: gingr-webhooks
collections:
- collection_type: open
  name: Gingr Partner Invoices API
  slug: open-gingr-invoices-api
- collection_type: open
  name: Gingr Partner Invoices Owners API
  slug: open-gingr-owners-api
- collection_type: open
  name: Gingr Partner Invoices Payments API
  slug: open-gingr-payments-api
- collection_type: open
  name: Gingr Partner Invoices Pets API
  slug: open-gingr-pets-api
- collection_type: open
  name: Gingr Partner Invoices Report Cards API
  slug: open-gingr-report-cards-api
- collection_type: open
  name: Gingr Partner Invoices Reservations API
  slug: open-gingr-reservations-api
- collection_type: open
  name: Gingr Partner Invoices Services API
  slug: open-gingr-services-api
- collection_type: open
  name: Gingr Partner Invoices Vaccinations API
  slug: open-gingr-vaccinations-api
- collection_type: open
  name: Gingr Partner Invoices Waitlist API
  slug: open-gingr-waitlist-api
- collection_type: open
  name: Gingr Partner API
  slug: open-gingr
common:
- group: design
  href: https://artifacts.apis.io/gingr/asyncapi/gingr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gingr-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/gingr/changelog/gingr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gingr-changelog.yml
- group: design
  href: https://artifacts.apis.io/gingr/rules/gingr-rules.yml
  title: ''
  type: Spectral
  url: rules/gingr-rules.yml
- group: design
  href: https://artifacts.apis.io/gingr/vocabulary/gingr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gingr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gingr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gingr/errors/gingr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gingr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gingr/conformance/gingr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gingr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gingr/llms/gingr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gingr-llms.txt
- group: agent
  href: https://artifacts.apis.io/gingr/llms/ginger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ginger-llms.txt
- group: agent
  href: https://artifacts.apis.io/gingr/well-known/gingr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gingr-well-known.yml
- group: other
  href: https://artifacts.apis.io/gingr/hosts/gingr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gingr-hosts.yml
- group: build
  href: https://artifacts.apis.io/gingr/integrations/gingr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gingr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gingr/vendors/gingr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gingr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gingrapp.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gingrapp.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gingrapp.com/pricing
- group: other
  href: https://artifacts.apis.io/gingr/capabilities/gingr-capability-edges.yml
  title: Gingr Business Capability Map
  type: CapabilityMap
  url: capabilities/gingr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gingr/agentic-access/gingr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gingr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gingr/security/gingr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gingr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gingr/authentication/gingr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gingr-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gingr-llc
- group: company
  title: ''
  type: Website
  url: https://www.gingrapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.gingrapp.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/gingr/plans/gingr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gingr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gingr/rate-limits/gingr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gingr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gingr/finops/gingr-finops.yml
  title: ''
  type: FinOps
  url: finops/gingr-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gingrapp.com/blog
created: '2026-07-04'
description: Gingr is pet-care business management software for dog daycare, boarding, training, and grooming facilities, covering reservations, check-in/checkout, client and pet records, feeding and medication schedules, immunizations, report cards, point of sale, and payments. Gingr publishes a JSON:API-style Partner API (api.gingr.io, X-Api-Key header, live OpenAPI/Swagger and Postman collection at docs.gingr.io) covering owners (parents), pets, bookings/reservations, invoices and payments, immunizations, and report cards, alongside an older subdomain-scoped legacy reporting API used for read-only pulls of owners and reservations.
finops:
- has_sources: true
  method: generated
  name: Gingr Finops
  primary_unit: ''
  service_category: Vertical SaaS - Pet Care Business Management
  slug: gingr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gingr.png
layout: provider
modified: '2026-07-04'
name: Gingr
nav: Providers
network: true
overview: 'Gingr publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Invoices API, Payments API, Pets API, and 9 more. Tagged areas include Pet Care, Pet Daycare, Boarding, Grooming, and Vertical SaaS.


  The Gingr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gingr''s developer surface includes changelog, pricing, authentication, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Gingr Plans Pricing
  plan_count: 4
  slug: gingr-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Gingr Rate Limits
  slug: gingr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Gingr API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: gingr-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.77
  coverage:
    artifact_dirs: 30
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 59.1
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gingr/gingr-2026-07-25T215825.png
security:
- kind: authentication
  name: Gingr Authentication
  slug: gingr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gingr Domain Security
  slug: gingr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: gingr-create-and-list-booking-type-rates
  slug: gingr-create-and-list-booking-type-rates
  url: https://artifacts.apis.io/gingr/skills/gingr-create-and-list-booking-type-rates.md
- name: gingr-invoice-refund-workflow
  slug: gingr-invoice-refund-workflow
  url: https://artifacts.apis.io/gingr/skills/gingr-invoice-refund-workflow.md
slug: gingr
tags:
- Pet Care
- Pet Daycare
- Boarding
- Grooming
- Vertical SaaS
- Scheduling
- Payments
website: https://www.gingrapp.com
---
