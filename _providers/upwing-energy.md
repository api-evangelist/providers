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
  href: https://artifacts.apis.io/upwing-energy/security/upwing-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upwing-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upwingenergy.com/
- group: company
  title: ''
  type: About
  url: https://www.upwingenergy.com/company/what-were-about
- group: operate
  title: ''
  type: Support
  url: https://www.upwingenergy.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.upwingenergy.com/news-and-events
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upwingenergy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upwingenergy.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.upwingenergy.com/company/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upwing-energy/
- group: agent
  href: https://artifacts.apis.io/upwing-energy/well-known/upwing-energy-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/upwing-energy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/upwing-energy/llms/upwing-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upwing-energy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/upwing-energy/terms/upwing-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upwing-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upwing-energy/privacy/upwing-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upwing-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upwing-energy/eligibility/upwing-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upwing-energy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/upwing-energy/data-license/upwing-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upwing-energy-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: Upwing Energy manufactures downhole gas-compression hardware and sells a field service around it; its own sitemap enumerates 90 pages of products, impact, careers and press with no developer, docs or API page, api./developer./docs.upwingenergy.com do not resolve in DNS, and its GitHub organization Upwing-Energy has zero public repositories.
  evidence:
  - status: 200
    url: https://www.upwingenergy.com/sitemap.xml
  - status: 404
    url: https://www.upwingenergy.com/openapi.json
  - status: 404
    url: https://www.upwingenergy.com/.well-known/agent-card.json
  - status: 0
    url: https://api.upwingenergy.com/
  - status: 200
    url: https://api.github.com/orgs/Upwing-Energy/repos
  reason: not-a-software-company
  state: none
created: '2026-09-02'
description: Upwing Energy is an energy technology company founded in 2016 and headquartered in Cerritos, California, with service operations near Houston, Texas, operating as an affiliate of Calnetix Technologies. It designs, manufactures and deploys the Subsurface Compressor System (SCS) — a downhole gas compressor installed up to two miles inside a natural gas well — along with Magnetic Drive Systems and the supporting high-speed permanent magnet motors, passive magnetic radial bearings, active magnetic thrust bearings, magnetic couplings and sensorless long-step-out variable speed drives that make it work. The company sells hardware and an end-to-end field service (planning and completions, deployment and startup, operations and monitoring, analysis and predictions) to natural gas operators worldwide, including deployments with Equinor, ENAP and operators across MENA and Central Asia. It publishes no developer program, public API, SDK or machine-readable specification.
image: https://www.upwingenergy.com/logo.svg
layout: provider
modified: '2026-09-02'
name: Upwing Energy
nav: Providers
network: true
overview: 'Upwing Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Natural Gas, and Artificial Lift.


  Upwing Energy''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upwing-energy/upwing-energy-2026-10-11T131540.png
security:
- kind: domain-security
  name: Upwing Energy Domain Security
  slug: upwing-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upwing-energy
tags:
- Company
- Energy
- Oil and Gas
- Natural Gas
- Artificial Lift
- Gas Compression
- Industrial Hardware
- Manufacturing
- Turbomachinery
- Field Service Management
website: https://www.upwingenergy.com/
---
