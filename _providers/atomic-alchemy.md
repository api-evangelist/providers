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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/atomic-alchemy/security/atomic-alchemy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-alchemy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomicalchemy.us/
- group: other
  title: ''
  type: Technology
  url: https://www.atomicalchemy.us/technology
created: '2026-07-17'
description: 'Atomic Alchemy is a deep-tech nuclear company that designs, builds, and operates non-power research reactors to manufacture high-value radioisotopes for medical, research, industrial, defense, and space applications. Its proprietary Versatile Isotope Production Reactor (VIPR) technology and Meitner-1 facility are intended to create a scalable, onshore supply of isotopes such as molybdenum-99 (for cancer diagnostics and treatment), strontium-90, and americium-241, reducing US dependence on foreign isotope production. Founded by CEO Thomas Eiden and headquartered in Idaho Falls, Idaho, the company was backed by DCVC and Y Combinator and was acquired by advanced-fission company Oklo (NYSE: OKLO) in early 2025, operating as a wholly owned subsidiary. In 2026 the US Nuclear Regulatory Commission granted Atomic Alchemy a materials license to handle, process, and distribute isotopes. As a physical radioisotope manufacturer, Atomic Alchemy publishes no public API, developer portal,
  or machine-readable specification; this profile captures company identity only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atomic-alchemy.png
layout: provider
modified: '2026-07-18'
name: Atomic Alchemy
nav: Providers
network: true
overview: Atomic Alchemy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nuclear, Radioisotopes, Nuclear Medicine, and Deep Tech.
random_paper: 21
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/atomic-alchemy/atomic-alchemy-2026-07-25T201606.png
security:
- kind: domain-security
  name: Atomic Alchemy Domain Security
  slug: atomic-alchemy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomic-alchemy
tags:
- Company
- Nuclear
- Radioisotopes
- Nuclear Medicine
- Deep Tech
- Energy
- Manufacturing
- Space
website: https://www.atomicalchemy.us/
---
