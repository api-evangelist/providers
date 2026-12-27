---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
- description: Talk to Ensemble Scientific about autonomous irrigation for your farm. Get in touch to book a demo or ask about PulseLogic and RadSum deployments.
  name: Ensemble Scientific API
  slug: ensemble-scientific-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/ensemble-scientific/hosts/ensemble-scientific-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ensemble-scientific-hosts.yml
- group: other
  href: https://artifacts.apis.io/ensemble-scientific/vendors/ensemble-scientific-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ensemble-scientific-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.esci.io/
- group: auth
  href: https://artifacts.apis.io/ensemble-scientific/security/ensemble-scientific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensemble-scientific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esci.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.esci.io/
- group: operate
  title: ''
  type: Support
  url: https://www.esci.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.esci.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esci.io/privacy
- group: other
  href: https://artifacts.apis.io/ensemble-scientific/privacy/ensemble-scientific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ensemble-scientific-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Spec URLs on app.esci.io return HTML pages, not machine‑readable OpenAPI documents.
  evidence:
  - status: 200
    url: https://app.esci.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Ensemble Scientific combines real-time sensors, forecasting, and autonomous irrigation systems for efficient water management. Based in British Columbia, they provide smart irrigation control for modern farms, offering hardware and a cloud platform to monitor, optimize, and automate watering across zones, reducing water use and improving yields for crops such as berries, strawberries, and other field produce.
image: https://www.esci.io/og/og-default.jpg
layout: provider
modified: '2026-10-28'
name: Ensemble Scientific (ESCI)
nav: Providers
network: true
overview: 'Ensemble Scientific (ESCI) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Irrigation, Smart Agriculture, IoT, and Water Management.


  Ensemble Scientific (ESCI)''s developer surface includes support, signup flow, and 8 more developer resources.'
plans:
- name: Ensemble Scientific (ESCI) Plans Pricing
  plan_count: 0
  slug: ensemble-scientific-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Ensemble Scientific (ESCI) Rate Limits
  slug: ensemble-scientific-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ensemble-scientific/ensemble-scientific-2026-11-03T131533.png
security:
- kind: authentication
  name: Ensemble Scientific (ESCI) Authentication
  slug: ensemble-scientific-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ensemble Scientific (ESCI) Domain Security
  slug: ensemble-scientific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ensemble-scientific
tags:
- Agriculture
- Irrigation
- Smart Agriculture
- IoT
- Water Management
- Canada
website: https://esci.io/
---
