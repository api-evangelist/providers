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
    agentic_commerce: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jolt-charge/security/jolt-charge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jolt-charge-domain-security.yml
- group: design
  href: https://artifacts.apis.io/jolt-charge/conformance/jolt-charge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jolt-charge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jolt-charge/llms/jolt-charge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jolt-charge-llms.txt
- group: company
  title: ''
  type: Website
  url: https://joltcharge.com/au/
- group: company
  title: ''
  type: Blog
  url: https://joltcharge.com/au/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://joltcharge.com/au/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jolt-charge
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jolt-charge
- group: operate
  title: ''
  type: Support
  url: https://joltcharge.com/au/contact/
- group: operate
  title: ''
  type: ContactForm
  url: https://joltcharge.com/au/contact/
- group: start
  title: ''
  type: SignUp
  url: https://joltcharge.com/au/start/
- group: commercial
  title: ''
  type: Pricing
  url: https://joltcharge.com/au/jolt-plus/
- group: company
  title: ''
  type: Careers
  url: https://joltcharge.com/au/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joltcharge.com/au/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joltcharge.com/au/privacy/
- group: other
  title: ''
  type: FairUsePolicy
  url: https://joltcharge.com/au/fair-use-policy/
- group: commercial
  href: https://artifacts.apis.io/jolt-charge/terms/jolt-charge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jolt-charge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jolt-charge/privacy/jolt-charge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jolt-charge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jolt-charge/eligibility/jolt-charge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jolt-charge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jolt-charge/ai-preferences/jolt-charge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jolt-charge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jolt-charge/data-license/jolt-charge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jolt-charge-data-license.yml
created: '2026-07-27'
description: 'JOLT is a Sydney-headquartered electric vehicle charging network operator that builds and runs free-to-start kerbside DC fast chargers across Australia, and has since extended the same model into New Zealand, Canada, the United Kingdom and the United States. Its charge points deliver the first 7kWh of each day''s charging at no cost — around 45km of range in roughly 15 minutes over CCS2 or CHAdeMO — funded not by the driver but by the digital out-of-home advertising screens mounted on the charger itself, which makes JOLT simultaneously a charge point operator and a media network selling audience reach to advertisers. It sits in the energy value chain as a downstream infrastructure and demand-side player: it buys electricity (claiming 100% GreenPower green-certified wind and solar), owns and operates the charging assets on public and retail land in partnership with governments and hosts such as Transport for NSW, Ausgrid and major grocery retailers, and monetises the dwell time
  rather than the kilowatt-hour. Its API posture is honestly closed. JOLT publishes no developer programme, no API documentation, no OpenAPI or other machine-readable contract, and no open data feed; the only public HTTP surfaces on its domains are a marketing WordPress install (whose custom jolt/v1 REST namespace exposes a single VAT form endpoint) and an api.joltcharge.com host that serves a static redirect to the mobile app rather than any API. It is not a designated data holder under the Australian Consumer Data Right for energy — it does not appear in the CDR Register''s energy data holder brands — so the CDR energy mandate that compels Australian electricity retailers to expose standardised usage and tariff data does not reach it, and no OCPP, OCPI, ISO 15118 or Green Button/ESPI conformance is published. All customer charging data, session history and audience analytics are reachable only through the JOLT consumer app or a sales conversation.'
image: https://joltcharge.com/au/wp-content/uploads/sites/10/2023/05/jolt-logo.svg
layout: provider
modified: '2026-07-27'
name: JOLT
nav: Providers
network: true
overview: 'JOLT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Australia, EV Charging, Electricity, and Utilities.


  JOLT''s developer surface includes engineering blog, support, signup flow, pricing, and 17 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 16.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jolt-charge/jolt-charge-2026-08-07T171029.png
security:
- kind: domain-security
  name: JOLT Domain Security
  slug: jolt-charge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jolt-charge
tags:
- Energy
- Australia
- EV Charging
- Electricity
- Utilities
- Renewables
- Advertising
- Mobility
- Carbon
- Infrastructure
website: https://joltcharge.com/au/
---
