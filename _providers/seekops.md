---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The authenticated backend behind Celsius, SeekOps' cloud analytics and emissions-reconciliation dashboard. Observed as a Django REST Framework service at https://celsius.seekops.com/api/ — every probe
  name: SeekOps Celsius Platform API
  slug: celsius
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://seekops.com/feed/
- group: company
  title: ''
  type: Website
  url: https://seekops.com/
- group: company
  title: ''
  type: About
  url: https://seekops.com/about/
- group: company
  title: ''
  type: Blog
  url: https://seekops.com/news/
- group: operate
  title: ''
  type: Support
  url: https://seekops.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://seekops.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seekops.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://seekops.com/iso-9001-certification/
- group: design
  href: https://artifacts.apis.io/seekops/conformance/seekops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seekops-conformance.yml
- group: auth
  href: https://artifacts.apis.io/seekops/security/seekops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seekops-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/seekops/llms/seekops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seekops-llms.txt
- group: commercial
  href: https://artifacts.apis.io/seekops/plans/seekops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seekops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seekops/rate-limits/seekops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seekops-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/seekops/privacy/seekops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seekops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seekops/compliance/seekops-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seekops-compliance.yml
coverage:
  checked: '2026-08-26'
  detail: SeekOps runs a real Django REST Framework API behind its Celsius analytics product at https://celsius.seekops.com/api/, but every collection answers HTTP 401 with no anonymous schema endpoint, and the documentation host docs.seekops.com redirects straight to a Microsoft Entra ID sign-in — so the contract is readable only by an operator who has already signed a survey contract and been issued a tenant account.
  evidence:
  - status: 401
    url: https://celsius.seekops.com/api/
  - status: 401
    url: https://celsius.seekops.com/api/sites/
  - status: 200
    url: https://docs.seekops.com/
  - status: 200
    url: https://fastr.seekops.com/
  - status: 404
    url: https://celsius.seekops.com/api/schema/
  - status: 404
    url: https://seekops.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: 'SeekOps Inc. is an Austin, Texas emissions-measurement company that detects and quantifies methane and carbon dioxide from industrial facilities using drone-mounted laser spectroscopy. Its SeekIR sensor suite applies tunable diode laser absorption spectroscopy (TDLAS) originally developed at NASA''s Jet Propulsion Laboratory to search for methane on Mars, hardened for terrestrial energy operations. SeekOps sells measurement as a service — Leak Detection and Quantification (LDAQ) surveys flown over upstream and midstream oil and gas sites, offshore platforms, landfills, biogas digesters and renewable natural gas facilities — and delivers the results through two software surfaces: Celsius, a cloud analytics and reconciliation-reporting dashboard, and FASTR, a real-time telemetry view. Founded in 2017, the company has surveyed facilities across six continents and is backed by Equinor Ventures and OGCI Climate Investments. Its software is customer-only: both Celsius and FASTR sit
  behind authentication and SeekOps publishes no public developer program, API documentation or machine-readable contract.'
image: https://seekops.com/wp-content/themes/seekops-theme/assets/img/logo-nav.svg
layout: provider
modified: '2026-10-06'
name: SeekOps
nav: Providers
network: true
overview: 'SeekOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Emissions, and Methane.


  SeekOps'' developer surface includes engineering blog, support, FAQ, and 12 more developer resources.'
plans:
- name: SeekOps Plans Pricing
  plan_count: 0
  slug: seekops-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: SeekOps Rate Limits
  slug: seekops-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.2
      score: 16.6
      weight: 0.15
    base: 17.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 17.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seekops/seekops-2026-09-02T154745.png
security:
- kind: authentication
  name: SeekOps Authentication
  slug: seekops-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SeekOps Domain Security
  slug: seekops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seekops
tags:
- Company
- Energy
- Oil and Gas
- Emissions
- Methane
- Environmental Monitoring
- Sensors
- Drones
- Remote Sensing
- Climate
- ESG
- Sustainability
- Analytics
- Measurements
website: https://seekops.com/
---
