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
  href: https://artifacts.apis.io/ubiquisys/security/ubiquisys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubiquisys-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ubiquisys/llms/ubiquisys-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/ubiquisys-llms.txt
- group: company
  title: Website
  type: Website
  url: http://www.ubiquisys.com
created: '2026-07-17'
description: 'Ubiquisys was a UK-based developer of intelligent 3G/LTE/Wi-Fi small cells and femtocells for mobile operators, with products like ActiveRadio, ActiveSON, CloudBase, and EdgeCloud deployed by carriers such as SFR and SoftBank, and was ranked #1 in ABI Research''s Small Cell Vendor Matrix. Backed by Accel, Cisco announced its intent to acquire Ubiquisys on April 3, 2013, and the company was absorbed into Cisco''s small cell portfolio; ubiquisys.com is now Cisco-owned and redirects to Cisco''s acquisitions page. Ubiquisys published no public API or developer surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ubiquisys.png
layout: provider
modified: '2026-07-21'
name: Ubiquisys
nav: Providers
network: true
overview: Ubiquisys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Femtocells, Small Cells, and Telecommunications.
random_paper: 6
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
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
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubiquisys/ubiquisys-2026-09-02T164718.png
security:
- kind: domain-security
  name: Ubiquisys Domain Security
  slug: ubiquisys-domain-security
  summary_line: TLSv1.3
slug: ubiquisys
tags:
- Company
- Mobile
- Femtocells
- Small Cells
- Telecommunications
- Wireless
- Networking
website: http://www.ubiquisys.com
---
