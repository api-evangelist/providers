---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Signed webhook events Triply POSTs to a partner platform's HTTPS endpoint when a payer has paid a connected travel agency through its Triply checkout. The payment.succeeded event carries eventId, tran
  name: Triply Partner Webhooks
  slug: triply-partner-webhooks
- description: 'Hosted pages Triply runs for each travel agency, opened by URL: the per-booking checkout at /c/<slug> (amount, currency, ref, returnUrl and payer fields as query parameters), the reservation form at /'
  name: Triply Checkout Links and Embeds
  slug: triply-checkout-links-and-embeds
artifact_total: 8
asyncapis:
- description: ''
  name: Triply Webhooks
  slug: triply-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/triply/rate-limits/triply-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/triply-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/triply/plans/triply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triply-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/triply/asyncapi/triply-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/triply-webhooks.yml
- group: design
  href: https://artifacts.apis.io/triply/components/triply-components.yml
  title: ''
  type: Components
  url: components/triply-components.yml
- group: design
  href: https://artifacts.apis.io/triply/conventions/triply-conventions.yml
  title: ''
  type: Conventions
  url: conventions/triply-conventions.yml
- group: start
  href: https://artifacts.apis.io/triply/sandbox/triply-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/triply-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://triply.co/developers/security
- group: auth
  href: https://artifacts.apis.io/triply/security/triply-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/triply-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/triply/authentication/triply-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triply-authentication.yml
- group: design
  href: https://artifacts.apis.io/triply/conformance/triply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triply-conformance.yml
- group: other
  href: https://artifacts.apis.io/triply/hosts/triply-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/triply-hosts.yml
- group: build
  href: https://artifacts.apis.io/triply/integrations/triply-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/triply-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/triply/vendors/triply-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/triply-vendors.yml
- group: auth
  href: https://artifacts.apis.io/triply/security/triply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triply-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triply.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.triply.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.triply.co/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.triply.co/guide/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://triply.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://triply.co/start
- group: start
  title: ''
  type: Login
  url: https://triply.co/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledgebase.triply.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triply.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triply.co/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triplybusiness
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Triply_co
- group: company
  title: ''
  type: Twitter
  url: https://x.com/TriplyCo
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://triply.co/privacy
created: '2026-12-24'
description: Triply (Triply LTD, Nairobi; Tripitaca Inc, Delaware; Triply Pay LTD, London) is a Y Combinator-backed travel payments and operations platform for African travel agencies, tour operators, DMCs, OTAs, airlines and hotels. It combines multicurrency collections, checkout and payment links, wallets, FX, payouts and virtual cards with a sales hub, AI itineraries, invoicing and a flights, hotels and packages marketplace. Developers integrate through hosted checkout and reservation links, embeddable embed.js/pay.js/reserve.js widgets, and signed payment.succeeded webhooks managed in the Triply developer portal; a public REST API reference is not yet published and API access is sold on the Orbit and Signature plans.
image: https://triply.co/assets/favicon/favicon-192.png
layout: provider
modified: '2026-12-24'
name: Triply
nav: Providers
network: true
overview: 'Triply is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Payments, Fintech, and Webhook.


  The Triply catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Triply''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, signup flow, YouTube channel, and 21 more developer resources.'
plans:
- name: Triply Plans Pricing
  plan_count: 4
  slug: triply-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Triply Rate Limits
  slug: triply-rate-limits
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    base: 46.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 57.1
    operational_transparency: 26.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Triply Authentication
  slug: triply-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Triply Domain Security
  slug: triply-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Triply Trust Center
  slug: triply-trust-center
  summary_line: PCI DSS Level 1, GDPR
slug: triply
tags:
- Company
- Travel
- Payments
- Fintech
- Webhook
- Africa
- MultiCurrency Wallets
- Checkout
- Travel Agencies
website: https://triply.co/
---
