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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/concentric-analgesics/security/concentric-analgesics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concentric-analgesics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://concentricanalgesics.com
coverage:
  checked: '2026-08-09'
  detail: Concentric Analgesics is a clinical-stage biopharmaceutical company whose product is a drug (vocacapsaicin/CA-008), not software; there is no developer surface to find, and its corporate site at www.concentricanalgesics.com is now an expired Squarespace account that returns 404 for the homepage and every archived press-release path.
  evidence:
  - status: 404
    url: https://www.concentricanalgesics.com/
  - status: 404
    url: https://www.concentricanalgesics.com/pipeline
  - status: 404
    url: https://www.concentricanalgesics.com/.well-known/agent-card.json
  - status: 404
    url: https://www.concentricanalgesics.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/concentric-analgesics
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: 'Concentric Analgesics, Inc. is a San Francisco based clinical-stage biopharmaceutical company developing non-opioid pain therapeutics. Its lead candidate, vocacapsaicin (CA-008), is a first-in-class prodrug that converts to capsaicin, a TRPV1 agonist that selectively desensitizes pain-conducting nerve fibers without sensory numbness or motor weakness, given as a single local injection during surgery. The program holds FDA Fast Track designation (2017) and Breakthrough Therapy designation (2018), and has been evaluated in Phase 2 trials in bunionectomy, total knee arthroplasty and open ventral hernia repair. The company is a drug developer, not a software vendor: it publishes no API, SDK, developer portal or other machine-readable surface, and as of this check its corporate website is an expired Squarespace account that returns HTTP 404 for every path.'
layout: provider
modified: '2026-08-09'
name: Concentric Analgesics
nav: Providers
network: true
overview: Concentric Analgesics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Trials.
random_paper: 39
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concentric-analgesics/concentric-analgesics-2026-10-11T184337.png
security:
- kind: domain-security
  name: Concentric Analgesics Domain Security
  slug: concentric-analgesics-domain-security
  summary_line: TLSv1.3
slug: concentric-analgesics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Drug Development
- Healthcare
- Pain Management
website: https://concentricanalgesics.com
---
