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
- group: company
  title: ''
  type: BlogRSS
  url: https://remoracarbon.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.remoracarbon.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://remoracarbon.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remoracarbon.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/remora/security/remora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remora-domain-security.yml
- group: other
  href: https://artifacts.apis.io/remora/privacy/remora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remora-privacy-policy.yml
created: '2026-07-17'
description: Remora is a carbon-capture startup (legally Echeneidae Inc.) founded in 2020 and based in Wixom, Michigan, that retrofits semi-trucks and locomotives with zero-backpressure devices which extract and purify up to 90 percent of the CO2 from vehicle exhaust while cutting other pollutants. The company then sells the captured, purified carbon dioxide and shares the resulting revenue with the transportation operators it partners with. Remora is a hardware and climate-technology business with no public API or developer platform; this profile tracks it as an API Evangelist network company for portfolio and discovery purposes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remora.png
layout: provider
modified: '2026-10-06'
name: Remora
nav: Providers
network: true
overview: Remora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Capture, Climate Tech, Transportation, and Emissions.
random_paper: 6
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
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
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remora/remora-2026-09-02T153402.png
security:
- kind: domain-security
  name: Remora Domain Security
  slug: remora-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: remora
tags:
- Company
- Carbon Capture
- Climate Tech
- Transportation
- Emissions
- Sustainability
- Hardware
website: https://www.remoracarbon.com
---
