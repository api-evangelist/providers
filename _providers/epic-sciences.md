---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://epicsciences.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.stylekitchennashville.com/ — a different registrable domain (epicsciences.com -> stylekitchennashville.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/epic-sciences/security/epic-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epic-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epicsciences.com
coverage:
  checked: '2026-08-12'
  detail: epicsciences.com — the site every third-party record still lists as the company website — serves a blanket HTTP 301 to an unrelated third-party domain (awaji-musicisland.com) on every path including /robots.txt and every /.well-known/ location, and the domain publishes no MX, SPF, DMARC, CAA or DNSSEC records, so there is no live Epic Sciences web presence left to profile, let alone a developer surface.
  evidence:
  - status: 301
    url: https://www.epicsciences.com/
  - status: 301
    url: https://www.epicsciences.com/.well-known/agent-card.json
  - status: 301
    url: https://www.epicsciences.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/epic-sciences
  reason: defunct
  state: none
created: '2026-08-12'
description: Epic Sciences is a San Diego, California clinical diagnostics company founded in 2008 that develops blood-based "liquid biopsy" tests for oncology. Its platform, licensed from the Peter Kuhn laboratory at Scripps Research, isolates and characterizes rare circulating tumor cells (CTCs) from whole blood using specialized assays and digital pathology algorithms, and is paired with circulating tumor DNA (ctDNA) sequencing to inform treatment selection and track how a tumor evolves. Its lead product, DefineMBC, is a comprehensive blood biopsy for metastatic breast cancer whose 56-gene ctDNA panel received Medicare coverage in April 2023. The company also runs its platform as a service for pharmaceutical partners measuring outcomes in clinical trials, and in 2020 partnered with Predicine to combine CTC and ctDNA analysis in a single offering. Epic Sciences is privately held and has raised roughly $204M across seven rounds through a Series G in April 2023. It is a laboratory diagnostics
  provider, not a software vendor, and publishes no public API, developer program, SDK or machine-readable specification.
layout: provider
modified: '2026-08-12'
name: Epic Sciences
nav: Providers
network: true
overview: Epic Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Oncology, and Life Sciences.
random_paper: 27
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.65
  coverage:
    artifact_dirs: 4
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
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epic-sciences/epic-sciences-2026-09-02T145413.png
security:
- kind: domain-security
  name: Epic Sciences Domain Security
  slug: epic-sciences-domain-security
  summary_line: TLSv1.3
slug: epic-sciences
tags:
- Company
- Healthcare
- Diagnostics
- Oncology
- Life Sciences
- Biotechnology
- Laboratory
- Precision Medicine
website: https://epicsciences.com
---
