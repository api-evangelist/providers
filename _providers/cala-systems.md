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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: No public developer API documented; only a Shopify storefront GraphQL endpoint was discovered, which belongs to Shopify, not Cala Systems.
  name: Cala Systems API
  slug: cala-systems-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cala-systems/llms/cala-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cala-systems-llms.txt
- group: agent
  href: https://artifacts.apis.io/cala-systems/well-known/cala-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cala-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/cala-systems/hosts/cala-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cala-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/cala-systems/vendors/cala-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cala-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.calasystems.com/terms-of-sale
- group: operate
  title: ''
  type: Support
  url: https://www.calasystems.com/mobile-app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.calasystems.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.calasystems.com/news/were-shipping-cala
- group: start
  title: ''
  type: Login
  url: https://www.calasystems.com/log-in
- group: company
  title: ''
  type: Blog
  url: https://www.calasystems.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.calasystems.com/news/the-ira-may-be-ending-but-the-future-of-heat-pump-water-heaters-is-just-getting-started
- group: auth
  href: https://artifacts.apis.io/cala-systems/security/cala-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cala-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.calasystems.com/
- group: other
  title: ''
  type: Image
  url: https://cdn.prod.website-files.com/66ab6ecca15b64cceee53ca0/66c8477e956e0699ad18307d_cala-og-preview.png
- group: commercial
  href: https://artifacts.apis.io/cala-systems/terms/cala-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cala-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cala-systems/privacy/cala-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cala-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cala-systems/eligibility/cala-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cala-systems-eligibility.yml
created: '2026-10-06'
description: Cala Systems designs and manufactures intelligent heat pump water heaters that customize heating for each home daily, delivering reliable hot water while significantly reducing energy costs. Proudly designed and assembled in the USA, the company focuses on innovative, energy‑efficient solutions for residential water heating, backed by extensive technical specifications, savings calculators, and a network of professional installers.
image: https://cdn.prod.website-files.com/66ab6ecca15b64cceee53ca0/66c8477e956e0699ad18307d_cala-og-preview.png
layout: provider
modified: '2026-10-06'
name: Cala Systems
nav: Providers
network: true
overview: 'Cala Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Heat Pump, Water Heater, Energy Efficiency, and USA.


  Cala Systems'' developer surface includes support, engineering blog, getting-started guide, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 17.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cala-systems/cala-systems-2026-11-03T123005.png
security:
- kind: domain-security
  name: Cala Systems Domain Security
  slug: cala-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cala-systems
tags:
- Company
- Heat Pump
- Water Heater
- Energy Efficiency
- USA
website: https://www.calasystems.com/
---
