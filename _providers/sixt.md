---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Sixt mobility services, providing endpoints for rentals, reservations, and fleet management.
  name: Sixt API
  slug: sixt-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sixt/security/sixt-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sixt-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sixt/well-known/sixt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sixt-well-known.yml
- group: other
  href: https://artifacts.apis.io/sixt/hosts/sixt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sixt-hosts.yml
- group: other
  href: https://artifacts.apis.io/sixt/vendors/sixt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sixt-vendors.yml
- group: build
  href: https://artifacts.apis.io/sixt/packages/sixt-packages.yml
  title: ''
  type: SDKs
  url: packages/sixt-packages.yml
- group: build
  href: https://artifacts.apis.io/sixt/packages/sixt-packages.yml
  title: ''
  type: Packages
  url: packages/sixt-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sixt.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.sixt.com/help-center/
- group: start
  title: ''
  type: SignUp
  url: https://www.sixt.com/business/register/?register_type=signup&product_type=undefined
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sixt.com/pages/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://about.sixt.com/en/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sixt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sixt
- group: auth
  href: https://artifacts.apis.io/sixt/security/sixt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sixt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sixt/security/sixt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sixt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sixt.com/
- group: other
  href: https://artifacts.apis.io/sixt/privacy/sixt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sixt-privacy-policy.yml
coverage:
  checked: 2026-09-23
  detail: Developer documentation page returns empty content, likely JS-rendered without a machine-readable spec.
  evidence:
  - status: 200
    url: https://developers.sixt.com/app/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-23'
description: Sixt is a global mobility services provider offering car rental, ride‑hailing, and subscription services. With a heritage spanning over a century, Sixt operates in more than 110 countries, delivering premium vehicles and flexible booking options through its website and mobile apps. The company emphasizes digital transformation, providing customers with online reservations, fleet management, and a range of mobility solutions tailored to business and leisure travelers.
image: https://img.sixt.com/1200/506112ab-1eaf-40fd-b7ab-ef2dfef01cd5.jpg
layout: provider
modified: '2026-09-23'
name: Sixt
nav: Providers
network: true
overview: 'Sixt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Car Rental, Ride Hailing, and Subscription.


  Sixt''s developer surface includes support, signup flow, documentation, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 19.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sixt/sixt-2026-10-11T125943.png
security:
- kind: domain-security
  name: Sixt Domain Security
  slug: sixt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sixt Vulnerability Disclosure
  slug: sixt-vulnerability-disclosure
  summary_line: Bugcrowd
slug: sixt
tags:
- Company
- Mobility
- Car Rental
- Ride Hailing
- Subscription
website: https://sixt.com/
---
