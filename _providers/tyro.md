---
access_model:
  confidence: medium
  label: Paid · Partner onboarding (sandbox available)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - authentication
  - documentation
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Tyro Payments Agentic Access
  operation_count: 57
  slug: tyro-agentic-access
  summary_line: 57 operations · 25 acting
api_count: 13
apis:
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Bookings API from Tyro Payments — 2 operation(s) for bookings.
  name: Tyro Payments Bookings API
  slug: tyro-bookings-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Connections API from Tyro Payments — 1 operation(s) for connections.
  name: Tyro Payments Connections API
  slug: tyro-connections-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Locations API from Tyro Payments — 2 operation(s) for locations.
  name: Tyro Payments Locations API
  slug: tyro-locations-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Loyalty API from Tyro Payments — 1 operation(s) for loyalty.
  name: Tyro Payments Loyalty API
  slug: tyro-loyalty-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Member API from Tyro Payments — 1 operation(s) for member.
  name: Tyro Payments Member API
  slug: tyro-member-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Menus API from Tyro Payments — 2 operation(s) for menus.
  name: Tyro Payments Menus API
  slug: tyro-menus-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Merchants API from Tyro Payments — 7 operation(s) for merchants.
  name: Tyro Payments Merchants API
  slug: tyro-merchants-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Onboarding API from Tyro Payments — 1 operation(s) for onboarding.
  name: Tyro Payments Onboarding API
  slug: tyro-onboarding-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Orders API from Tyro Payments — 2 operation(s) for orders.
  name: Tyro Payments Orders API
  slug: tyro-orders-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Pay Methods API from Tyro Payments — 2 operation(s) for pay methods.
  name: Tyro Payments Pay Methods API
  slug: tyro-pay-methods-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Pay Refunds API from Tyro Payments — 2 operation(s) for pay refunds.
  name: Tyro Payments Pay Refunds API
  slug: tyro-pay-refunds-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Pay Requests API from Tyro Payments — 4 operation(s) for pay requests.
  name: Tyro Payments Pay Requests API
  slug: tyro-pay-requests-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Payments API from Tyro Payments — 1 operation(s) for payments.
  name: Tyro Payments API
  slug: tyro-payments-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Readers API from Tyro Payments — 2 operation(s) for readers.
  name: Tyro Payments Readers API
  slug: tyro-readers-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Referrals API from Tyro Payments — 2 operation(s) for referrals.
  name: Tyro Payments Referrals API
  slug: tyro-referrals-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Refunds API from Tyro Payments — 1 operation(s) for refunds.
  name: Tyro Payments Refunds API
  slug: tyro-refunds-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Registered Card API from Tyro Payments — 1 operation(s) for registered card.
  name: Tyro Payments Registered Card API
  slug: tyro-registered-card-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Reporting API from Tyro Payments — 2 operation(s) for reporting.
  name: Tyro Payments Reporting API
  slug: tyro-reporting-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Sales API from Tyro Payments — 2 operation(s) for sales.
  name: Tyro Payments Sales API
  slug: tyro-sales-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Tables API from Tyro Payments — 2 operation(s) for tables.
  name: Tyro Payments Tables API
  slug: tyro-tables-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Transactions API from Tyro Payments — 2 operation(s) for transactions.
  name: Tyro Payments Transactions API
  slug: tyro-transactions-api
artifact_total: 46
asyncapis:
- description: ''
  name: Tyro Webhooks
  slug: tyro-webhooks
collections:
- collection_type: open
  name: Booking API
  slug: open-tyro-connect-booking
- collection_type: open
  name: Location API
  slug: open-tyro-connect-locations
- collection_type: open
  name: Loyalty Data API
  slug: open-tyro-connect-loyalty
- collection_type: open
  name: Menu API
  slug: open-tyro-connect-menu
- collection_type: open
  name: Ordering API for App Partners
  slug: open-tyro-connect-ordering
- collection_type: open
  name: Pay API
  slug: open-tyro-connect-pay
- collection_type: open
  name: Referrals API
  slug: open-tyro-connect-referrals
- collection_type: open
  name: Refunds API
  slug: open-tyro-connect-refunds
- collection_type: open
  name: Reporting API
  slug: open-tyro-connect-reporting
- collection_type: open
  name: Sales Data API
  slug: open-tyro-connect-sales
- collection_type: open
  name: Table API
  slug: open-tyro-connect-tables
- collection_type: open
  name: Embedded Payments API
  slug: open-tyro-pos-embedded-payments
- collection_type: open
  name: Pay Terminal API
  slug: open-tyro-pos-pay-terminal
common:
- group: commercial
  href: https://artifacts.apis.io/tyro/plans/tyro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tyro-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tyro/capabilities/tyro-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tyro-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-pay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-pay-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-pos-pay-terminal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-pos-pay-terminal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-pos-embedded-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-pos-embedded-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-booking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-ordering-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-ordering-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-menu-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-menu-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-tables-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-tables-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-sales-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-sales-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-loyalty-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-loyalty-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-refunds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-refunds-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-locations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-locations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-referrals-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-referrals-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tyro/agentic-access/tyro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tyro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tyro/security/tyro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tyro/authentication/tyro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tyro-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tyro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tyro.com/resources/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connect.tyro.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.connect.tyro.com/app/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connect.tyro.com/app/authentication
- group: auth
  title: ''
  type: Authentication
  url: https://docs.connect.tyro.com/app/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.connect.tyro.com/app/webhooks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tyro
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tyro.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tyro.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.tyro.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.tyro.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tyro.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tyro.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.tyro.com/security/
- group: other
  href: https://artifacts.apis.io/tyro/well-known/tyro-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/tyro-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/tyro/well-known/tyro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tyro-well-known.yml
- group: design
  href: https://artifacts.apis.io/tyro/conventions/tyro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tyro-conventions.yml
- group: design
  href: https://artifacts.apis.io/tyro/errors/tyro-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tyro-error-codes.yml
- group: build
  href: https://artifacts.apis.io/tyro/errors/tyro-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/tyro-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/tyro/sandbox/tyro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tyro-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tyro/lifecycle/tyro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tyro-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tyro/changelog/tyro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tyro-changelog.yml
- group: design
  href: https://artifacts.apis.io/tyro/components/tyro-components.yml
  title: ''
  type: Components
  url: components/tyro-components.yml
- group: design
  href: https://artifacts.apis.io/tyro/data-model/tyro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tyro-data-model.yml
- group: design
  href: https://artifacts.apis.io/tyro/conformance/tyro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tyro-conformance.yml
- group: design
  href: https://artifacts.apis.io/tyro/asyncapi/tyro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tyro-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tyro/mcp/tyro-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tyro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tyro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tyro/llms/tyro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tyro-llms.txt
- group: other
  href: https://artifacts.apis.io/tyro/privacy/tyro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyro-privacy-policy.yml
created: '2026-07-24'
description: 'Tyro Payments is an ASX-listed Australian payments company and one of the country''s largest merchant acquirers outside the major banks, holding its own banking licence. Founded in 2003, Tyro provides EFTPOS terminals, in-person and online card acceptance, and integrated payments for more than 70,000 Australian merchants across hospitality, retail and health. Its developer surface, Tyro Connect, is a genuinely API-first platform: a REST API family (served from https://api.tyro.com/connect and secured with OpenID Connect / OAuth 2.0) that links Point of Sale software, ordering, booking, loyalty and reporting apps to Tyro merchants, alongside Tyro.js, mobile SDKs and Tap to Pay (SoftPOS) for card-present and online payments. Home market is Australia.'
finops:
- has_sources: true
  method: derived
  name: Tyro Payments Finops
  primary_unit: transaction
  service_category: ''
  slug: tyro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-09-16'
name: Tyro Payments
nav: Providers
network: true
overview: 'Tyro Payments publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Bookings API, Connections API, Locations API, and 18 more. Tagged areas include Payments, Australia, Merchant Acquiring, Payment Gateway, and In-Person Payments.


  The Tyro Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tyro Payments'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 42 more developer resources.'
plans:
- name: Tyro Payments Plans Pricing
  plan_count: 11
  slug: tyro-plans-pricing
- name: Tyro Payments Price Estimates
  plan_count: 0
  slug: tyro-price-estimates
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Tyro Payments API Rules
  rule_count: 60
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 16
  slug: tyro-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 19.5
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.49
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 62.3
    developer_ergonomics: 56.5
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tyro/tyro-2026-08-17T082516.png
security:
- kind: authentication
  name: Tyro Payments Authentication
  slug: tyro-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Tyro Payments Domain Security
  slug: tyro-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Accept an online card payment and refund it
  slug: tyro-accept-online-payment
- name: Take an in-store payment on a Tyro EFTPOS terminal
  slug: tyro-pay-at-terminal
- name: Send an order into a merchant POS and track its lifecycle
  slug: tyro-send-order-to-pos
- name: Onboard a merchant device for Tap to Pay (Embedded Payments)
  slug: tyro-tap-to-pay-onboard
slug: tyro
tags:
- Payments
- Australia
- Merchant Acquiring
- Payment Gateway
- In-Person Payments
- EFTPOS
- Point-of-Sale
- Online Payments
- Tap to Pay
website: https://www.tyro.com/
---
