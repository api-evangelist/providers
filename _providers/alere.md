---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.alere.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.globalpointofcare.abbott/us/en/index.html?ao=1 — a different registrable domain (alere.com -> globalpointofcare.abbott), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 1
apis:
- description: The RALS (Remote Automated Laboratory Systems) platform provides point-of-care device management and data integration capabilities. RALS connects point-of-care testing devices to laboratory informatio
  name: RALS Point-of-Care Data Management API
  slug: rals-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/alere/security/alere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alere-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alere/well-known/alere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alere-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alere/llms/alere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alere-llms.txt
- group: design
  href: https://artifacts.apis.io/alere/conformance/alere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alere-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.alere.com
- group: company
  title: ''
  type: Website
  url: https://www.globalpointofcare.abbott/us/en/index.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alere-informatics-inc.
description: Alere Inc. was a global manufacturer of rapid point-of-care diagnostic tests, founded in 1991 and headquartered in Waltham, Massachusetts. The company operated three business units focused on cardiometabolic, infectious disease, and toxicology testing. Alere's product portfolio included the Alere i platform for rapid molecular diagnostics, the Alere CD4 analyser for HIV management, and the RALS point-of-care data management system for laboratory connectivity. Alere Informatics offered web-based solutions including RALS-Freedom, AegisPOC, and RALS-Web3 for point-of-care device management and data integration with laboratory information systems. Abbott Laboratories acquired Alere on October 3, 2017 for $5.3 billion, and the company now operates as Abbott Rapid Diagnostics.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alere.png
layout: provider
modified: '2026-06-20'
name: Alere
nav: Providers
network: true
overview: Alere is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Point of Care, Healthcare, Laboratory, and Medical Devices.
random_paper: 1
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 9.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alere/alere-2026-07-25T195556.png
security:
- kind: domain-security
  name: Alere Domain Security
  slug: alere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alere
tags:
- Diagnostics
- Point of Care
- Healthcare
- Laboratory
- Medical Devices
- HL7
website: https://www.alere.com
---
