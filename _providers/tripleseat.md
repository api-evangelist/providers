---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Tripleseat Agentic Access
  operation_count: 15
  slug: tripleseat-agentic-access
  summary_line: 15 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Retrieve and update accounts.
  name: Tripleseat Accounts API
  slug: tripleseat-accounts-api
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Create and associate contacts with accounts.
  name: Tripleseat Contacts API
  slug: tripleseat-contacts-api
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Retrieve events and their bookings.
  name: Tripleseat Events API
  slug: tripleseat-events-api
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Capture and retrieve leads, including the public lead form.
  name: Tripleseat Leads API
  slug: tripleseat-leads-api
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Retrieve locations within a site.
  name: Tripleseat Locations API
  slug: tripleseat-locations-api
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Retrieve sites that group locations.
  name: Tripleseat Sites API
  slug: tripleseat-sites-api
- baseURL: https://api.tripleseat.com
  baseurl_source: declared
  description: Retrieve Tripleseat users.
  name: Tripleseat Users API
  slug: tripleseat-users-api
artifact_total: 85
asyncapis:
- description: Tripleseat webhooks POST a JSON package to a subscriber URL when a lead or booking lifecycle event occurs. Each request carries an X-Signature header computed with SHA256-HMAC using the webhook endpoi
  name: Tripleseat Webhooks
  slug: tripleseat-webhooks-asyncapi
collections:
- collection_type: postman
  name: Tripleseat Accounts API
  slug: postman-tripleseat-accounts-api
- collection_type: postman
  name: Tripleseat Accounts Contacts API
  slug: postman-tripleseat-contacts-api
- collection_type: postman
  name: Tripleseat Accounts Events API
  slug: postman-tripleseat-events-api
- collection_type: postman
  name: Tripleseat Accounts Leads API
  slug: postman-tripleseat-leads-api
- collection_type: postman
  name: Tripleseat Accounts Locations API
  slug: postman-tripleseat-locations-api
- collection_type: postman
  name: Tripleseat Accounts Sites API
  slug: postman-tripleseat-sites-api
- collection_type: postman
  name: Tripleseat Accounts Users API
  slug: postman-tripleseat-users-api
- collection_type: open
  name: Tripleseat Accounts API
  slug: open-tripleseat-accounts-api
- collection_type: open
  name: Tripleseat Accounts Contacts API
  slug: open-tripleseat-contacts-api
- collection_type: open
  name: Tripleseat Accounts Events API
  slug: open-tripleseat-events-api
- collection_type: open
  name: Tripleseat Accounts Leads API
  slug: open-tripleseat-leads-api
- collection_type: open
  name: Tripleseat Accounts Locations API
  slug: open-tripleseat-locations-api
- collection_type: open
  name: Tripleseat Accounts Sites API
  slug: open-tripleseat-sites-api
- collection_type: open
  name: Tripleseat Accounts Users API
  slug: open-tripleseat-users-api
- collection_type: open
  name: Tripleseat API
  slug: open-tripleseat
common:
- group: other
  href: https://artifacts.apis.io/tripleseat/capabilities/tripleseat-capability-edges.yml
  title: Tripleseat Business Capability Map
  type: CapabilityMap
  url: capabilities/tripleseat-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tripleseat/overview
- group: agent
  href: https://artifacts.apis.io/tripleseat/agentic-access/tripleseat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tripleseat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tripleseat/security/tripleseat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tripleseat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tripleseat/security/tripleseat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripleseat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tripleseat/authentication/tripleseat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tripleseat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tripleseat/scopes/tripleseat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tripleseat-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://tripleseat.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.tripleseat.com/hc/en-us/sections/200821727-Tripleseat-API
- group: operate
  title: ''
  type: Support
  url: https://support.tripleseat.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tripleseat
- group: company
  title: ''
  type: Blog
  url: https://tripleseat.com/blog/
- group: other
  title: ''
  type: Marketplace
  url: https://tripleseat.com/partnermarketplace/
- group: company
  title: ''
  type: Partners
  url: https://tripleseat.com/partner-types/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://support.tripleseat.com/hc/en-us/sections/24155934375191-Registration-and-Pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tripleseat-software/
- group: design
  href: https://artifacts.apis.io/tripleseat/rules/tripleseat-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tripleseat-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tripleseat/vocabulary/tripleseat-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/tripleseat-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/tripleseat/plans/tripleseat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripleseat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tripleseat/rate-limits/tripleseat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tripleseat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tripleseat/finops/tripleseat-finops.yml
  title: ''
  type: FinOps
  url: finops/tripleseat-finops.yml
created: '2026-06-02'
description: Tripleseat is event management and catering sales software for restaurants, hotels, and unique venues, helping operators capture leads, book events, and manage the sales lifecycle. Tripleseat provides a public REST API and webhooks for partners and customers to integrate event and lead data with external systems. The API exposes endpoints for leads, events, accounts, contacts, locations, sites, and users, and supports a public lead form for capturing inquiries directly into Tripleseat. Webhooks emit trigger events such as CREATE_LEAD, CONVERT_LEAD, and CONVERT_LEAD_TO_BOOKING, signed with a SHA256-HMAC X-Signature header. Authentication moved from OAuth 1.0 to OAuth 2.0, with OAuth 1.0 discontinued on July 1, 2026, and v1 endpoints served from api.tripleseat.com.
examples:
- key_count: 10
  name: Tripleseat Api Account Example
  slug: tripleseat-api-account-example
- key_count: 7
  name: Tripleseat Api Account Update Example
  slug: tripleseat-api-account-update-example
- key_count: 5
  name: Tripleseat Api Contact Create Example
  slug: tripleseat-api-contact-create-example
- key_count: 8
  name: Tripleseat Api Contact Example
  slug: tripleseat-api-contact-example
- key_count: 11
  name: Tripleseat Api Event Example
  slug: tripleseat-api-event-example
- key_count: 12
  name: Tripleseat Api Lead Create Example
  slug: tripleseat-api-lead-create-example
- key_count: 16
  name: Tripleseat Api Lead Example
  slug: tripleseat-api-lead-example
- key_count: 7
  name: Tripleseat Api Location Example
  slug: tripleseat-api-location-example
- key_count: 2
  name: Tripleseat Api Site Example
  slug: tripleseat-api-site-example
- key_count: 5
  name: Tripleseat Api User Example
  slug: tripleseat-api-user-example
- key_count: 1
  name: Tripleseat Webhooks Webhook Headers Example
  slug: tripleseat-webhooks-webhook-headers-example
- key_count: 3
  name: Tripleseat Webhooks Webhook Payload Example
  slug: tripleseat-webhooks-webhook-payload-example
features:
- description: Capture inquiries through the public lead form API and the leads endpoints, routing leads to the correct location.
  name: Lead Capture
- description: Retrieve and manage events and bookings across the sales lifecycle.
  name: Event And Booking Management
- description: Maintain accounts and their associated contacts for customer records.
  name: Account And Contact CRM
- description: Subscribe to lead and booking lifecycle events, verified with a SHA256-HMAC X-Signature header.
  name: Webhooks
- description: Model sites that group multiple locations and target leads and events at specific locations.
  name: Multi-Location Support
finops:
- has_sources: true
  method: generated
  name: Tripleseat Finops
  primary_unit: ''
  service_category: Event Management
  slug: tripleseat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tripleseat.png
integrations:
- description: Reservation, seating, and guest management platform that shares reservation and event details with Tripleseat.
  name: SevenRooms
- description: Connect Tripleseat events to OpenTable guest center bookings to avoid double bookings.
  name: OpenTable Guest Center
- description: Collect private event leads from Tock and transfer them into Tripleseat.
  name: Tock
- description: Tripleseat integration available through the Square App Marketplace.
  name: Square
json_schemas:
- name: Account
  property_count: 10
  slug: tripleseat-api-account
- name: AccountUpdate
  property_count: 7
  slug: tripleseat-api-account-update
- name: ContactCreate
  property_count: 5
  slug: tripleseat-api-contact-create
- name: Contact
  property_count: 8
  slug: tripleseat-api-contact
- name: Event
  property_count: 11
  slug: tripleseat-api-event
- name: LeadCreate
  property_count: 12
  slug: tripleseat-api-lead-create
- name: Lead
  property_count: 16
  slug: tripleseat-api-lead
- name: Location
  property_count: 7
  slug: tripleseat-api-location
- name: Site
  property_count: 2
  slug: tripleseat-api-site
- name: User
  property_count: 5
  slug: tripleseat-api-user
- name: WebhookHeaders
  property_count: 1
  slug: tripleseat-webhooks-webhook-headers
- name: WebhookPayload
  property_count: 3
  slug: tripleseat-webhooks-webhook-payload
json_structures:
- name: Tripleseat Api Account Structure
  property_count: 10
  slug: tripleseat-api-account-structure
- name: Tripleseat Api Account Update Structure
  property_count: 7
  slug: tripleseat-api-account-update-structure
- name: Tripleseat Api Contact Create Structure
  property_count: 5
  slug: tripleseat-api-contact-create-structure
- name: Tripleseat Api Contact Structure
  property_count: 8
  slug: tripleseat-api-contact-structure
- name: Tripleseat Api Event Structure
  property_count: 11
  slug: tripleseat-api-event-structure
- name: Tripleseat Api Lead Create Structure
  property_count: 12
  slug: tripleseat-api-lead-create-structure
- name: Tripleseat Api Lead Structure
  property_count: 16
  slug: tripleseat-api-lead-structure
- name: Tripleseat Api Location Structure
  property_count: 7
  slug: tripleseat-api-location-structure
- name: Tripleseat Api Site Structure
  property_count: 2
  slug: tripleseat-api-site-structure
- name: Tripleseat Api User Structure
  property_count: 5
  slug: tripleseat-api-user-structure
- name: Tripleseat Webhooks Webhook Headers Structure
  property_count: 1
  slug: tripleseat-webhooks-webhook-headers-structure
- name: Tripleseat Webhooks Webhook Payload Structure
  property_count: 3
  slug: tripleseat-webhooks-webhook-payload-structure
jsonld:
- class_count: 10
  name: Tripleseat Api Context
  property_count: 25
  slug: tripleseat-api-context
- class_count: 2
  name: Tripleseat Webhooks Context
  property_count: 8
  slug: tripleseat-webhooks-context
layout: provider
modified: '2026-06-03'
name: Tripleseat
nav: Providers
network: true
overview: 'Tripleseat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Contacts API, Events API, and 4 more. Tagged areas include Restaurant, Event, Catering, Leads, and Webhook.


  The Tripleseat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Tripleseat''s developer surface includes authentication, documentation, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Tripleseat Plans Pricing
  plan_count: 5
  slug: tripleseat-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Tripleseat Rate Limits
  slug: tripleseat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Tripleseat — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: tripleseat-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tripleseat — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tripleseat-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tripleseat API Rules
  rule_count: 39
  severity_counts:
    error: 7
    hint: 0
    info: 6
    warn: 26
  slug: tripleseat-spectral-rules
scopes:
- name: Tripleseat Scopes
  scope_count: 6
  slug: tripleseat-scopes
  summary_line: 6 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 27
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 76.7
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tripleseat/tripleseat-2026-06-20T195730.png
security:
- kind: authentication
  name: Tripleseat Authentication
  slug: tripleseat-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tripleseat Domain Security
  slug: tripleseat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tripleseat Trust Center
  slug: tripleseat-trust-center
  summary_line: SOC 2, ISO 27001
slug: tripleseat
tags:
- Restaurant
- Event
- Catering
- Leads
- Webhook
- Sales
use_cases:
- description: Embed a public lead form on a website to push inquiries directly into Tripleseat via the lead form API.
  name: Website Lead Forms
- description: Synchronize accounts, contacts, and events with external CRM and email marketing platforms.
  name: CRM And Marketing Sync
- description: React to lead creation and conversion in real time using webhooks to drive downstream automation.
  name: Real-Time Integrations
- description: Extract events and leads into data warehouses and dashboards for sales reporting.
  name: Reporting And Analytics
website: https://tripleseat.com
---
