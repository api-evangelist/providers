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
- group: company
  title: ''
  type: Website
  url: https://www.dexory.com
- group: company
  title: ''
  type: Blog
  url: https://www.dexory.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dexory.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dexory/security/dexory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dexory-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dexory.com/security-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/dexory/security/dexory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexory-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dexory/llms/dexory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dexory-llms.txt
- group: other
  href: https://artifacts.apis.io/dexory/privacy/dexory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dexory-privacy-policy.yml
created: '2026-07-17'
description: Dexory is a UK-based warehouse intelligence and robotics company whose DexoryView platform pairs fleets of autonomous mobile scanning robots with physical AI to deliver real-time "ground truth" visibility across warehouses and distribution centers. The robots autonomously scan more than 10,000 pallet locations per hour and up to 18 meters of racking height, building a live digital twin that feeds AI-driven analytics for inventory accuracy, space and slotting optimization, damage/compliance detection, and operational performance. DexoryView is organized into modules (Integrity for stock accuracy and automated cycle counts, Optimise for space and productivity analytics, and Adapt for real-time operational response) and connects into existing warehouse and ERP systems such as SAP EWM, Manhattan, Blue Yonder, and Körber through pre-built connectors. Dexory serves 3PL logistics, manufacturing, food & beverage, retail, pharma, and air cargo operators. Added to the API Evangelist network
  from Atomico's portfolio and enriched via the pipeline; Dexory does not currently publish a public developer portal or OpenAPI.
image: https://cdn.prod.website-files.com/672df24a07935ada864724fb/6752b8af9edc014ecbf7d77e_Dexory_logo_white_footer.png
layout: provider
modified: '2026-07-18'
name: Dexory
nav: Providers
network: true
overview: 'Dexory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse, Logistics, and Supply Chain.


  Dexory''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dexory/dexory-2026-07-25T211834.png
security:
- kind: domain-security
  name: Dexory Domain Security
  slug: dexory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dexory Vulnerability Disclosure
  slug: dexory-vulnerability-disclosure
  summary_line: contact published
slug: dexory
tags:
- Company
- Robotics
- Warehouse
- Logistics
- Supply Chain
- Inventory
- Warehouse Automation
- Digital Twin
- Physical AI
- Computer Vision
website: https://www.dexory.com
---
