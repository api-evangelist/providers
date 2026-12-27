---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.eeye.com/'', ''status'': 302, ''note'': ''declared website redirects to https://www.beyondtrust.com/ — a different registrable domain (eeye.com -> beyondtrust.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/eeye-digital/security/eeye-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eeye-digital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.eeye.com/
created: '2026-07-17'
description: eEye Digital Security was an American cybersecurity company and an early pioneer of commercial vulnerability management and vulnerability research. BeyondTrust acquired eEye Digital Security in May 2012, and the company no longer operates as an independent entity or brand. Its former domain, eeye.com, now resolves to BeyondTrust infrastructure — the www host no longer presents a valid TLS certificate, and the domain's DMARC reporting addresses point at beyondtrust.com. eEye publishes no developer portal, documentation, API, SDK, package, or discovery surface of its own; the successor product surface, including the BeyondTrust Password Safe API, is catalogued in the API Evangelist network under the beyondtrust profile. This record is retained as a historical company entry and an acquisition pointer rather than as an active API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eeye-digital.png
layout: provider
modified: '2026-07-20'
name: eEye Digital Security
nav: Providers
network: true
overview: eEye Digital Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Vulnerability Management, Security, and Acquired.
random_paper: 3
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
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
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eEye Digital Security Domain Security
  slug: eeye-digital-domain-security
  summary_line: DMARC
slug: eeye-digital
tags:
- Company
- Cybersecurity
- Vulnerability Management
- Security
- Acquired
- Historical
website: http://www.eeye.com/
---
