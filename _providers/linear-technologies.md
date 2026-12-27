---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/linear-technologies/security/linear-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linear-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linear.com
- group: other
  title: Analog Devices
  type: Successor
  url: https://www.analog.com
- group: other
  title: ADI + Linear Technology (combined company landing page)
  type: Product
  url: https://www.analog.com/en/landing-pages/001/adi-linear-combine/index.html
created: '2026-07-17'
description: 'Linear Technology Corporation (listed as "Linear Technologies" in the Mayfield portfolio harvest) was an American analog semiconductor company founded in 1981 and headquartered in Milpitas, California, designing and manufacturing high-performance analog integrated circuits — power management, data converters, amplifiers, voltage references, interface and RF products — for industrial, automotive, communications, computing, and military/aerospace markets. Backed early by Mayfield and Kleiner Perkins, it went public on NASDAQ in 1986 under the ticker LLTC and was acquired by Analog Devices in March 2017. The company no longer operates independently: its linear.com domain 301-redirects to www.analog.com, and its product lines, datasheets, and design tools (including LTspice) are now distributed through Analog Devices. As an analog component manufacturer it never operated a web/developer API program, and no public API surface exists to enrich. This profile is retained as an acquired-company
  lead; the successor developer surface is catalogued in the API Evangelist network under analog-devices.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linear-technologies.png
layout: provider
modified: '2026-07-19'
name: Linear Technology Corporation
nav: Providers
network: true
overview: Linear Technology Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Analog, Integrated Circuits, and Power Management.
random_paper: 4
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linear-technologies/linear-technologies-2026-08-07T171709.png
security:
- kind: domain-security
  name: Linear Technology Corporation Domain Security
  slug: linear-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linear-technologies
tags:
- Company
- Semiconductors
- Analog
- Integrated Circuits
- Power Management
- Electronic Components
- Hardtech
- Acquired
website: https://www.linear.com
---
