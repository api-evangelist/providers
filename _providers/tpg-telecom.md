---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Contacts Management API for the Vodafone Business Messaging Hub, providing CRUD over contacts, lists and custom fields for SMS/MMS campaigns. Documented as an Apiary API Blueprint (project subdomain c
  name: TPG Telecom Messaging Hub Contacts API
  slug: tpg-telecom-messaging-hub-contacts-api
- description: The SMS/MMS REST API of the Vodafone Business Messaging Hub, listed on the product page as "Access to our REST API" on every plan tier. The API is live on the TPG-branded host https://api.messaging.tp
  name: TPG Telecom Messaging Hub REST API
  slug: tpg-telecom-messaging-hub-rest-api
artifact_total: 13
asyncapis:
- description: ''
  name: Tpg Telecom Messaging Webhooks
  slug: tpg-telecom-messaging-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/tpg-telecom/finops/tpg-telecom-finops.yml
  title: ''
  type: FinOps
  url: finops/tpg-telecom-finops.yml
- group: operate
  href: https://artifacts.apis.io/tpg-telecom/lifecycle/tpg-telecom-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tpg-telecom-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/tpg-telecom/hosts/tpg-telecom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tpg-telecom-hosts.yml
- group: build
  href: https://artifacts.apis.io/tpg-telecom/integrations/tpg-telecom-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tpg-telecom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tpg-telecom/vendors/tpg-telecom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tpg-telecom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tpg-telecom/security/tpg-telecom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tpg-telecom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tpg-telecom/security/tpg-telecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tpg-telecom-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tpgtelecom.com.au/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/tpg-telecom/well-known/tpg-telecom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tpg-telecom-security.txt
- group: agent
  href: https://artifacts.apis.io/tpg-telecom/well-known/tpg-telecom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tpg-telecom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tpg-telecom/authentication/tpg-telecom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tpg-telecom-authentication.yml
- group: design
  href: https://artifacts.apis.io/tpg-telecom/conventions/tpg-telecom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tpg-telecom-conventions.yml
- group: design
  href: https://artifacts.apis.io/tpg-telecom/errors/tpg-telecom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tpg-telecom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tpg-telecom/errors/tpg-telecom-delivery-status-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/tpg-telecom-delivery-status-codes.yml
- group: design
  href: https://artifacts.apis.io/tpg-telecom/data-model/tpg-telecom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tpg-telecom-data-model.yml
- group: design
  href: https://artifacts.apis.io/tpg-telecom/lifecycle/tpg-telecom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tpg-telecom-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.messaging.tpgtelecom.com.au
- group: design
  href: https://artifacts.apis.io/tpg-telecom/asyncapi/tpg-telecom-messaging-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tpg-telecom-messaging-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tpg-telecom/mcp/tpg-telecom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tpg-telecom-mcp.yml
- group: design
  href: https://artifacts.apis.io/tpg-telecom/conformance/tpg-telecom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tpg-telecom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tpg-telecom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tpg-telecom/plans/tpg-telecom-plans.yml
  title: ''
  type: Plans
  url: plans/tpg-telecom-plans.yml
- group: operate
  href: https://artifacts.apis.io/tpg-telecom/rate-limits/tpg-telecom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tpg-telecom-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.tpgtelecom.com.au/
- group: company
  title: ''
  type: About
  url: https://www.tpgtelecom.com.au/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.tpgtelecom.com.au/contact
- group: docs
  title: ''
  type: Documentation
  url: https://support.messaging.tpgtelecom.com.au/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://support.messaging.tpgtelecom.com.au/hc/en-us/sections/4656402628367-Quick-Start-Guides
- group: operate
  title: ''
  type: Support
  url: https://support.messaging.tpgtelecom.com.au/hc/en-us/articles/4783185128847-Contacting-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vodafone.com.au/business/messaging-hub
- group: start
  title: ''
  type: Login
  url: https://messaging.tpgtelecom.com.au/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tpgtelecom.com.au/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tpgtelecom.com.au/about-us/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://www.tpgtelecom.com.au/legal
- group: company
  title: ''
  type: Press
  url: https://www.tpgtelecom.com.au/media_release
- group: company
  title: ''
  type: Careers
  url: https://www.tpgtelecom.com.au/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tpgtelecom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tpg-telecom/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.tpgtelecom.com.au/investor-relations
- group: other
  href: https://artifacts.apis.io/tpg-telecom/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/tpg-telecom/terms/tpg-telecom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tpg-telecom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tpg-telecom/privacy/tpg-telecom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tpg-telecom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tpg-telecom/eligibility/tpg-telecom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tpg-telecom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tpg-telecom/data-license/tpg-telecom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tpg-telecom-data-license.yml
created: '2026-07-25'
description: 'TPG Telecom Limited is Australia''s second-largest telecommunications company and an ASX-listed mobile network operator and fixed broadband carrier, formed by the 2020 merger of Vodafone Hutchison Australia and TPG Corporation. It runs its own mobile network reaching 98.4% of the Australian population and sells under the Vodafone, TPG, iiNet, Internode, Lebara and felix brands, with business, enterprise, government and wholesale services consolidated under Vodafone Business. In the telecom API value chain TPG Telecom sits squarely on the network side and not the developer side: it publishes no first-party developer portal, no downloadable OpenAPI, and no network APIs. Its only public, callable developer surface is the Vodafone Business Messaging Hub — a white-labelled Sinch MessageMedia (Sinch Engage) CPaaS platform running on TPG-branded hosts at messaging.tpgtelecom.com.au and api.messaging.tpgtelecom.com.au, with documentation served from a Zendesk help centre and an Apiary
  API Blueprint owned by MessageMedia. On the sector''s defining signal, CAMARA and GSMA Open Gateway, TPG Telecom is a stated non-participant: while Telstra went live with Number Verification and SIM Swap through Aduna and Optus signalled it would follow, TPG''s public position is that it is "closely watching developments like GSMA Open Gateway" while prioritising local scam prevention — a watching brief, not an implementation. TPG Telecom is therefore partner-gated and aggregator-mediated: developers reach its network through a CPaaS supplier, not through TPG.'
finops:
- has_sources: true
  method: derived
  name: TPG Telecom Finops
  primary_unit: subscription
  service_category: ''
  slug: tpg-telecom-finops
  template: false
image: https://www.tpgtelecom.com.au/themes/custom/tpg/TPG_Telecom_Logo_RGB.png
layout: provider
modified: '2026-10-20'
name: TPG Telecom
nav: Providers
network: true
overview: 'TPG Telecom is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Australia, Mobile Network Operator, Broadband, and Messaging.


  The TPG Telecom catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TPG Telecom''s developer surface includes authentication, documentation, getting-started guide, support, pricing, legal docs, and 38 more developer resources.'
plans:
- name: TPG Telecom Plans
  plan_count: 5
  slug: tpg-telecom-plans
- name: TPG Telecom Price Estimates
  plan_count: 0
  slug: tpg-telecom-price-estimates
random_paper: 1
rate_limits:
- limit_count: 3
  name: TPG Telecom Rate Limits
  slug: tpg-telecom-rate-limits
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 20.4
      score: 25.6
      weight: 0.15
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.75
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 45.9
    discoverability: 67.9
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 49.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tpg-telecom/tpg-telecom-2026-08-17T082417.png
security:
- kind: authentication
  name: TPG Telecom Authentication
  slug: tpg-telecom-authentication
  summary_line: http/hmac · 3 schemes
- kind: domain-security
  name: TPG Telecom Domain Security
  slug: tpg-telecom-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: TPG Telecom Vulnerability Disclosure
  slug: tpg-telecom-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: tpg-telecom-build-campaign-list
  slug: tpg-telecom-build-campaign-list
  url: https://artifacts.apis.io/tpg-telecom/skills/tpg-telecom-build-campaign-list.md
- name: tpg-telecom-manage-contacts
  slug: tpg-telecom-manage-contacts
  url: https://artifacts.apis.io/tpg-telecom/skills/tpg-telecom-manage-contacts.md
- name: tpg-telecom-personalise-with-custom-fields
  slug: tpg-telecom-personalise-with-custom-fields
  url: https://artifacts.apis.io/tpg-telecom/skills/tpg-telecom-personalise-with-custom-fields.md
slug: tpg-telecom
tags:
- Telecommunications
- Australia
- Mobile Network Operator
- Broadband
- Messaging
- SMS
- IoT
- 5G
website: https://www.tpgtelecom.com.au/
---
