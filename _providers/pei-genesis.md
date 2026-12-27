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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pei-genesis/security/pei-genesis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pei-genesis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pei-genesis/security/pei-genesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pei-genesis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peigenesis.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pei-genesis
created: '2026-05-23'
description: PEI-Genesis is a privately held, Philadelphia-headquartered global authorized distributor and value-added assembler of interconnect components (cable and circular connectors), founded in 1946. The company self-describes on LinkedIn as providing "Engineered Solutions for Connectors and Cables" in the Appliances, Electrical, and Electronics Manufacturing industry, with 501-1,000 employees. The public-facing peigenesis.com web property is a product catalog and quote-request portal protected by an interstitial JavaScript challenge; no public REST API, OpenAPI specification, developer portal, EDI integration documentation, PunchOut catalog, or GitHub organization could be located. Public API documentation has not yet been catalogued in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pei-genesis.png
layout: provider
modified: '2026-05-23'
name: PEI-Genesis
nav: Providers
network: true
overview: PEI-Genesis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Distribution, Electronics, Connectors, Cable Assembly, and Manufacturing.
random_paper: 33
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 5.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.42
  coverage:
    artifact_dirs: 3
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pei-genesis/pei-genesis-2026-06-20T191533.png
security:
- kind: domain-security
  name: PEI-Genesis Domain Security
  slug: pei-genesis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PEI-Genesis Vulnerability Disclosure
  slug: pei-genesis-vulnerability-disclosure
  summary_line: no policy recorded
slug: pei-genesis
tags:
- Distribution
- Electronics
- Connectors
- Cable Assembly
- Manufacturing
website: https://www.peigenesis.com/
---
