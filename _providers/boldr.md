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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://shopboldr.com/
- group: company
  title: ''
  type: Blog
  url: https://shopboldr.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://shopboldr.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopboldr.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopboldr.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/boldr/well-known/boldr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boldr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/boldr/security/boldr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boldr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/boldr/terms/boldr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boldr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boldr/privacy/boldr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boldr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boldr/eligibility/boldr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boldr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/boldr/data-license/boldr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boldr-data-license.yml
created: '2026-07-17'
description: Boldr is a Techstars-backed consumer hardware company building energy-saving smart home climate control devices. Its two products are Kelvin, a smart infrared heater, and Klima, a smart thermostat controller for mini-split air conditioners that also monitors appliance health so units last longer with fewer issues. Both devices are managed through the Boldr mobile app, which lets homeowners control climate settings remotely and track energy usage to lower utility bills. Boldr also runs Boldr Pro, a program for HVAC contractors. The company sells direct to consumers through a Shopify-hosted online store at shopboldr.com and does not currently publish a first-party developer API; its only public machine-readable surface is the Shopify Customer Account OIDC discovery served at the storefront host.
image: https://shopboldr.com/cdn/shop/files/Shopify_1200x1200.jpg?v=1726039985
layout: provider
modified: '2026-07-18'
name: Boldr
nav: Providers
network: true
overview: 'Boldr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, Energy, Climate Control, and IoT.


  Boldr''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 13.2
      score: 12.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boldr/boldr-2026-08-07T162705.png
security:
- kind: domain-security
  name: Boldr Domain Security
  slug: boldr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boldr
tags:
- Company
- Smart Home
- Energy
- Climate Control
- IoT
- Consumer Hardware
- Thermostat
- HVAC
- E-Commerce
website: https://shopboldr.com/
---
