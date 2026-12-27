---
access_model:
  confidence: high
  label: Sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/push-plans-pricing.yml
  - authentication/push-authentication.yml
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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Push Agentic Access
  operation_count: 67
  slug: push-agentic-access
  summary_line: 67 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Account API from Push — 1 operation(s) for account.
  name: Push Account API
  slug: push-account-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Audience List API from Push — 2 operation(s) for audience list.
  name: Push Audience List API
  slug: push-audience-list-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Campaigns API from Push — 3 operation(s) for campaigns.
  name: Push Campaigns API
  slug: push-campaigns-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Company API from Push — 2 operation(s) for company.
  name: Push Company API
  slug: push-company-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Company custom fields API from Push — 2 operation(s) for company custom fields.
  name: Push Company custom fields API
  slug: push-company-custom-fields-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Contact API from Push — 5 operation(s) for contact.
  name: Push Contact API
  slug: push-contact-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Contact Custom fields API from Push — 2 operation(s) for contact custom fields.
  name: Push Contact Custom fields API
  slug: push-contact-custom-fields-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Coupon lists API from Push — 3 operation(s) for coupon lists.
  name: Push Coupon lists API
  slug: push-coupon-lists-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Deliveries API from Push — 5 operation(s) for deliveries.
  name: Push Deliveries API
  slug: push-deliveries-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Hotel Data API from Push — 4 operation(s) for hotel data.
  name: Push Hotel Data API
  slug: push-hotel-data-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Hotel Data custom fields API from Push — 2 operation(s) for hotel data custom fields.
  name: Push Hotel Data custom fields API
  slug: push-hotel-data-custom-fields-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Product API from Push — 2 operation(s) for product.
  name: Push Product API
  slug: push-product-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Product custom fields API from Push — 2 operation(s) for product custom fields.
  name: Push Product custom fields API
  slug: push-product-custom-fields-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Purchase API from Push — 4 operation(s) for purchase.
  name: Push Purchase API
  slug: push-purchase-api
- baseURL: https://api.eu.cendyncrm.com
  baseurl_source: declared
  description: The Sync Data API from Push — 2 operation(s) for sync data.
  name: Push Sync Data API
  slug: push-sync-data-api
arazzos:
- description: Discover account-specific product custom fields, create a product, record a purchase against an existing guest contact, and read the purchase back to confirm it landed — the flow that turns the Cendyn
  name: Load a product catalog and attach guest purchase history
  slug: push-load-catalog-and-purchase-history
- description: Check the account has credit, create a guest contact in Cendyn CRM (PUSHTech) with GDPR consent recorded, subscribe them to an audience list, send a welcome email, and confirm the delivery reached a t
  name: Onboard a guest and send a welcome message
  slug: push-onboard-and-welcome-guest
artifact_total: 28
asyncapis:
- description: 'Event surface of the Cendyn CRM (formerly PUSHTech) hospitality CRM / CDP platform. The platform makes an HTTP POST to subscriber-configured callback URLs when activities, message deliveries, contact '
  name: Cendyn CRM (PUSHTech) Webhooks
  slug: push-webhooks-asyncapi
- description: ''
  name: Push Webhooks
  slug: push-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://pushtech.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cendyncrm.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cendyncrm.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cendyncrm.com/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cendyncrm.com/api/authentication
- group: operate
  title: ''
  type: Support
  url: https://pushtech.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.cendyn.com/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pushtech
- group: start
  title: ''
  type: Login
  url: https://www.pushtech.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pushtech.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pushtech.com/privacy_policy
- group: docs
  href: https://artifacts.apis.io/push/openapi/_original/push-cendyn-crm-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/push-cendyn-crm-openapi.yml
- group: other
  href: https://artifacts.apis.io/push/overlays/push-cendyn-crm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/push-cendyn-crm-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/push/asyncapi/push-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/push-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/push/asyncapi/push-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/push-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/push/authentication/push-authentication.yml
  title: ''
  type: Authentication
  url: authentication/push-authentication.yml
- group: design
  href: https://artifacts.apis.io/push/conventions/push-conventions.yml
  title: ''
  type: Conventions
  url: conventions/push-conventions.yml
- group: design
  href: https://artifacts.apis.io/push/errors/push-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/push-problem-types.yml
- group: design
  href: https://artifacts.apis.io/push/data-model/push-data-model.yml
  title: ''
  type: DataModel
  url: data-model/push-data-model.yml
- group: design
  href: https://artifacts.apis.io/push/lifecycle/push-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/push-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/push/conformance/push-conformance.yml
  title: ''
  type: Conformance
  url: conformance/push-conformance.yml
- group: build
  href: https://artifacts.apis.io/push/packages/push-packages.yml
  title: ''
  type: Packages
  url: packages/push-packages.yml
- group: build
  href: https://artifacts.apis.io/push/packages/push-packages.yml
  title: ''
  type: SDKs
  url: packages/push-packages.yml
- group: commercial
  href: https://artifacts.apis.io/push/plans/push-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/push-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/push/rate-limits/push-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/push-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/push/agentic-access/push-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/push-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/push/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/push/llms/push-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/push-llms.txt
- group: design
  href: https://artifacts.apis.io/push/arazzo/push-onboard-and-welcome-guest.yml
  title: Onboard a guest and send a welcome message
  type: Arazzo
  url: arazzo/push-onboard-and-welcome-guest.yml
- group: design
  href: https://artifacts.apis.io/push/arazzo/push-load-catalog-and-purchase-history.yml
  title: Load a product catalog and attach guest purchase history
  type: Arazzo
  url: arazzo/push-load-catalog-and-purchase-history.yml
- group: auth
  href: https://artifacts.apis.io/push/security/push-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/push-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/push/terms/push-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/push-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/push/privacy/push-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/push-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/push/eligibility/push-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/push-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/push/data-license/push-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/push-data-license.yml
created: '2026-07-17'
description: Push (PUSHTech, now operating as Cendyn CRM after its acquisition by Cendyn) is a CRM and customer data platform specialised in hospitality — the guest journey for hotels — with additional use in retail, ecommerce and marketplace. The platform unifies the guest database and orchestrates pre-stay, during-stay and post-stay communication across email, SMS and web/app push. Its token-authenticated REST API exposes 67 operations across 15 resources (contacts and contact custom fields, companies, products, purchases, coupon lists, hotel data, audience lists, campaigns, deliveries, account balance and a bulk sync-data ingest) from two independent data centers, api.eu.cendyncrm.com and api.us.cendyncrm.com. An HMAC-signed webhook surface publishes five event groups — activities, deliveries, contacts, bulk contacts and incoming SMS — and a first-party JavaScript Web SDK handles browser tracking and web push. The developer portal moved from developers.pushtech.com to developers.cendyncrm.com
  without a redirect; the old hostnames no longer resolve. Cendyn CRM publishes no OpenAPI, no AsyncAPI, no MCP server, no agent card and no /.well-known/ documents; the machine-readable artifacts in this repo are derived by API Evangelist from the provider's own published HTML reference.
image: https://pushtech.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: Push
nav: Providers
network: true
overview: 'Push publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Audience List API, Campaigns API, and 12 more. Tagged areas include Company, CRM, Customer Data Platform, Marketing Automation, and Hospitality.


  The Push catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Push''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: Push Plans Pricing
  plan_count: 0
  slug: push-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Push Rate Limits
  slug: push-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Push API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: push-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.24
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 22.3
    developer_ergonomics: 27.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 15
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/push/push-2026-08-17T081405.png
security:
- kind: authentication
  name: Push Authentication
  slug: push-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Push Domain Security
  slug: push-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Onboard a guest as a Cendyn CRM contact
  slug: push-onboard-guest-contact
  url: https://artifacts.apis.io/push/skills/push-onboard-guest-contact.md
- name: Send a guest message and track its delivery
  slug: push-send-guest-message
  url: https://artifacts.apis.io/push/skills/push-send-guest-message.md
- name: Sync products and guest purchases into Cendyn CRM
  slug: push-sync-purchases-and-catalog
  url: https://artifacts.apis.io/push/skills/push-sync-purchases-and-catalog.md
slug: push
tags:
- Company
- CRM
- Customer Data Platform
- Marketing Automation
- Hospitality
- Hotels
- Guest Experience
- Email
- SMS
- Push Notifications
- Webhook
- Segmentation
website: https://pushtech.com
---
