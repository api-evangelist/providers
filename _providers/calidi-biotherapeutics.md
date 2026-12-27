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
api_count: 1
apis:
- description: API documentation not publicly available; no machine-readable contract found.
  name: Calidi Biotherapeutics API
  slug: calidi-biotherapeutics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/calidi-biotherapeutics/hosts/calidi-biotherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calidi-biotherapeutics-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ir.calidibio.com/news/default.aspx
- group: other
  title: ''
  type: Leadership
  url: https://www.calidibio.com/company/team/
- group: company
  title: ''
  type: Blog
  url: https://www.calidibio.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/calidi-biotherapeutics/security/calidi-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calidi-biotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.calidibio.com/
coverage:
  checked: '2026-10-06'
  detail: No public API documentation or machine‑readable spec was found on the company’s website or API host.
  evidence:
  - status: 0
    url: https://api.calidibio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Calidi Biotherapeutics is a biotechnology company focused on developing genetically engineered cell therapies for cancer and other complex diseases. Based in the United States, Calidi leverages its proprietary platform to deliver precise genetic medicines to disease sites, advancing pipelines in oncology and beyond. The company provides detailed scientific information, pipeline updates, and investor relations through its corporate website.
layout: provider
modified: '2026-10-06'
name: Calidi Biotherapeutics
nav: Providers
network: true
overview: 'Calidi Biotherapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Calidi Biotherapeutics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calidi-biotherapeutics/calidi-biotherapeutics-2026-11-03T123012.png
security:
- kind: domain-security
  name: Calidi Biotherapeutics Domain Security
  slug: calidi-biotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: calidi-biotherapeutics
tags:
- Company
website: https://www.calidibio.com/
---
