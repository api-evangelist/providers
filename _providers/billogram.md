---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful JSON API for managing invoices (billograms), customers, items, credit invoices, payment sources, offers, billing tabs, reports, and webhooks. Authenticated with HTTP Basic Auth (API User ID + '
  name: Billogram v2 API
  slug: billogram-v2-api
artifact_total: 5
asyncapis:
- description: ''
  name: Billogram Webhooks
  slug: billogram-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://billogram.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.billogram.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.billogram.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.billogram.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.billogram.com/guides/getting-started
- group: company
  title: ''
  type: Blog
  url: https://billogram.com/blog
- group: start
  title: ''
  type: Login
  url: https://billogram.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billogram.com/privacy
- group: build
  href: https://artifacts.apis.io/billogram/packages/billogram-packages.yml
  title: ''
  type: Packages
  url: packages/billogram-packages.yml
- group: build
  href: https://artifacts.apis.io/billogram/packages/billogram-packages.yml
  title: ''
  type: SDKs
  url: packages/billogram-packages.yml
- group: agent
  href: https://artifacts.apis.io/billogram/llms/billogram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billogram-llms.txt
- group: auth
  href: https://artifacts.apis.io/billogram/security/billogram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billogram-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/billogram/security/billogram-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/billogram-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/billogram/security/billogram-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/billogram-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/billogram/privacy/billogram-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billogram-privacy-policy.yml
created: '2026-07-17'
description: Billogram is a Swedish (Billogram AB) Invoice-to-Cash orchestration platform that automates the full invoicing and payment lifecycle for businesses with recurring revenue - invoice creation and distribution, digital payment collection, customer communication, reminders and dunning, e-invoice registration, and financial reporting. It serves the insurance, telecom, mobility/parking, and energy sectors. The Billogram v2 API is a RESTful JSON API (HTTP Basic Auth) covering customers, billograms/invoices, items, credit invoices, payment sources, offers, billing tabs, reports, and HMAC-signed webhooks, with separate sandbox and production environments and an official Python client library.
image: https://billogram.com/static/images/billogram-og_@2X.png
layout: provider
modified: '2026-07-18'
name: Billogram
nav: Providers
network: true
overview: 'Billogram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Invoicing, Billing, and Payments.


  The Billogram catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Billogram''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 19.5
      score: 26.9
      weight: 0.15
    base: 37.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 38.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billogram/billogram-2026-07-25T202950.png
security:
- kind: authentication
  name: Billogram Authentication
  slug: billogram-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Billogram Domain Security
  slug: billogram-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Billogram Vulnerability Disclosure
  slug: billogram-vulnerability-disclosure
  summary_line: Hackerone
slug: billogram
tags:
- Company
- Applicative Saas
- Invoicing
- Billing
- Payments
- Invoice-to-Cash
- E-Invoicing
- Fintech
- Webhook
website: https://billogram.com/
---
