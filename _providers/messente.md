---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Messente Agentic Access
  operation_count: 28
  slug: messente-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Retrieve the current account balance.
  name: Messente Account Balance API
  slug: messente-account-balance-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Manage the phone number blacklist.
  name: Messente Blacklist API
  slug: messente-blacklist-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Send an Omnimessage to many recipients in a single request.
  name: Messente Bulk Messaging API
  slug: messente-bulk-messaging-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Manage contacts in the Messente Phonebook.
  name: Messente Contacts API
  slug: messente-contacts-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Retrieve delivery status for a sent Omnimessage.
  name: Messente Delivery Report API
  slug: messente-delivery-report-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Manage contact groups in the Messente Phonebook.
  name: Messente Groups API
  slug: messente-groups-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Fetch HLR / network information about phone numbers.
  name: Messente Number Lookup API
  slug: messente-number-lookup-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: PIN-based phone number verification (2FA / one-time passwords).
  name: Messente Number Verification API
  slug: messente-number-verification-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Send SMS, Viber, WhatsApp, and Telegram messages with an automatic fallback chain.
  name: Messente Omnimessage API
  slug: messente-omnimessage-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Retrieve account pricelist and per-country prices.
  name: Messente Pricing API
  slug: messente-pricing-api
- baseURL: https://api.messente.com/v1
  baseurl_source: declared
  description: Request messaging statistics reports by country.
  name: Messente Statistics API
  slug: messente-statistics-api
artifact_total: 31
collections:
- collection_type: open
  name: Messente Account Balance API
  slug: open-messente-account-balance-api
- collection_type: open
  name: Messente Account Balance Blacklist API
  slug: open-messente-blacklist-api
- collection_type: open
  name: Messente Account Balance Bulk Messaging API
  slug: open-messente-bulk-messaging-api
- collection_type: open
  name: Messente Account Balance Contacts API
  slug: open-messente-contacts-api
- collection_type: open
  name: Messente Account Balance Delivery Report API
  slug: open-messente-delivery-report-api
- collection_type: open
  name: Messente Account Balance Groups API
  slug: open-messente-groups-api
- collection_type: open
  name: Messente Account Balance Number Lookup API
  slug: open-messente-number-lookup-api
- collection_type: open
  name: Messente Account Balance Number Verification API
  slug: open-messente-number-verification-api
- collection_type: open
  name: Messente Account Balance Omnimessage API
  slug: open-messente-omnimessage-api
- collection_type: open
  name: Messente Account Balance Pricing API
  slug: open-messente-pricing-api
- collection_type: open
  name: Messente Account Balance Statistics API
  slug: open-messente-statistics-api
- collection_type: open
  name: Messente API
  slug: open-messente
common:
- group: agent
  href: https://artifacts.apis.io/messente/agentic-access/messente-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/messente-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/messente/security/messente-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/messente-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/messente/security/messente-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/messente-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/messente/authentication/messente-authentication.yml
  title: ''
  type: Authentication
  url: authentication/messente-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/messente
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/messente
- group: company
  title: ''
  type: Website
  url: https://messente.com/
- group: docs
  title: ''
  type: Documentation
  url: https://messente.com/documentation
- group: commercial
  href: https://artifacts.apis.io/messente/plans/messente-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/messente-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/messente/rate-limits/messente-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/messente-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/messente/finops/messente-finops.yml
  title: ''
  type: FinOps
  url: finops/messente-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://messente.com/blog
- group: other
  href: https://artifacts.apis.io/messente/compliance/messente-compliance.yml
  title: ''
  type: Attestations
  url: compliance/messente-compliance.yml
created: '2026-07-01'
description: Messente is an Estonian CPaaS provider of global messaging and user verification services. A single Omnimessage endpoint sends SMS, Viber, WhatsApp, and Telegram with an automatic fallback chain, backed by contacts and groups in the Phonebook, phone number (HLR) lookup, PIN-based number verification / 2FA, delivery reports, and messaging statistics over an HTTP Basic authenticated REST API at api.messente.com/v1.
finops:
- has_sources: true
  method: generated
  name: Messente Finops
  primary_unit: ''
  service_category: Communication and Messaging
  slug: messente-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/messente.png
layout: provider
modified: '2026-07-01'
name: Messente
nav: Providers
network: true
overview: 'Messente publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account Balance API, Blacklist API, Bulk Messaging API, and 8 more. Tagged areas include CPaaS, Messaging, SMS, Viber, and WhatsApp.


  The Messente catalog on APIs.io includes 1 Spectral governance ruleset.


  Messente''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Messente Plans Pricing
  plan_count: 2
  slug: messente-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Messente Rate Limits
  slug: messente-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Messente API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: messente-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/messente/messente-2026-08-07T172635.png
security:
- kind: authentication
  name: Messente Authentication
  slug: messente-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Messente Domain Security
  slug: messente-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Messente Trust Center
  slug: messente-trust-center
  summary_line: ISO 27001, GDPR
slug: messente
tags:
- CPaaS
- Messaging
- SMS
- Viber
- WhatsApp
- Verification
- 2FA
website: https://messente.com/
---
