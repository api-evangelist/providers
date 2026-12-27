---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The HTTP API behind the Percepto AIM (Autonomous Inspection and Monitoring) console at drones.percepto.co. The application is a Django/Django-REST-Framework deployment: /api/schema/ and /api/docs/ are'
  name: Percepto AIM API
  slug: percepto-aim-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/percepto/security/percepto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percepto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://percepto.co/
- group: company
  title: ''
  type: Blog
  url: https://percepto.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perceptoDrones
- group: operate
  title: ''
  type: Support
  url: https://percepto.co/contact/
- group: start
  title: ''
  type: SignUp
  url: https://drones.percepto.co/loginview/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://percepto.co/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://percepto.co/your-drone-inspection-data-is-secure/
- group: build
  href: https://artifacts.apis.io/percepto/packages/percepto-packages.yml
  title: ''
  type: Packages
  url: packages/percepto-packages.yml
- group: design
  href: https://artifacts.apis.io/percepto/conformance/percepto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/percepto-conformance.yml
- group: design
  href: https://artifacts.apis.io/percepto/lifecycle/percepto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/percepto-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/percepto/plans/percepto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/percepto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/percepto/rate-limits/percepto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/percepto-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/percepto/llms/percepto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/percepto-llms.txt
- group: other
  href: https://artifacts.apis.io/percepto/privacy/percepto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/percepto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/percepto/compliance/percepto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/percepto-compliance.yml
coverage:
  checked: '2026-08-26'
  detail: The Percepto AIM console at drones.percepto.co serves a Django-REST-Framework API whose own schema and docs routes are live but customer-only — GET /api/schema/ and GET /api/docs/ each return 302 to /loginview/?next=..., so the machine-readable contract exists and is simply not readable without a Percepto tenant login.
  evidence:
  - status: 302
    url: https://drones.percepto.co/api/schema/
  - status: 302
    url: https://drones.percepto.co/api/docs/
  - status: 404
    url: https://percepto.co/llms.txt
  - status: 404
    url: https://percepto.co/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: 'Percepto is an Israeli-founded industrial autonomy company (founded 2014, offices in Modi''in, Israel and the United States) that builds drone-in-a-box hardware and the software that runs it. Its hardware line includes the Percepto Air Max and Air Mobile drones and the Percepto Base docking station, and its software product is Percepto AIM (Autonomous Inspection and Monitoring), a platform that plans and launches autonomous missions, ingests visual, thermal, optical-gas-imaging and 3D data from Percepto drones as well as third-party DJI drones and fixed cameras, and applies AI-driven analytics to produce inspection, monitoring, emergency-response and security insights for oil and gas, mining, electric utilities, solar, ports and heavy industry sites. Percepto holds FAA beyond-visual-line-of-sight (BVLOS) authorizations for automated industrial inspections and has raised approximately $138.6M. The Percepto AIM console is served at drones.percepto.co and exposes an HTTP API under
  /api/, but the API schema and API documentation routes both redirect anonymous callers to a customer login: Percepto publishes no public developer portal, no OpenAPI document and no public API reference.'
image: https://percepto.co/wp-content/uploads/2020/11/Percepto-AIM-robotics-illustration.png
layout: provider
modified: '2026-08-26'
name: Percepto
nav: Providers
network: true
overview: 'Percepto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Drones, Robotics, Industrial Inspection, Autonomous Systems, and Computer Vision.


  Percepto''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Percepto Plans Pricing
  plan_count: 0
  slug: percepto-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Percepto Rate Limits
  slug: percepto-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.3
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
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 16.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/percepto/percepto-2026-09-02T151035.png
security:
- kind: domain-security
  name: Percepto Domain Security
  slug: percepto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: percepto
tags:
- Drones
- Robotics
- Industrial Inspection
- Autonomous Systems
- Computer Vision
- Asset Monitoring
- Energy
- Oil and Gas
- Mining
- Utilities
- Israel
website: https://percepto.co/
---
