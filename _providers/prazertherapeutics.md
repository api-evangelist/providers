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
- group: other
  href: https://artifacts.apis.io/prazertherapeutics/hosts/prazertherapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prazertherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/prazertherapeutics/security/prazertherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prazertherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prazertx.com
- group: operate
  title: ''
  type: Contact
  url: https://prazertx.com/?menu_code=467
- group: company
  title: ''
  type: Careers
  url: https://prazertx.com/?menu_code=466
- group: start
  title: ''
  type: Login
  url: https://prazertx.com/?menu_code=206
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prazertx
coverage:
  checked: '2026-12-24'
  detail: Prazer Therapeutics is a Seoul targeted-protein-degradation biotech whose prazertx.com corporate site links no developer docs, API reference or spec, and probes of /openapi.json and /swagger.json on it return 404.
  evidence:
  - status: 200
    url: https://prazertx.com
  - status: 404
    url: https://prazertx.com/openapi.json
  - status: 404
    url: https://prazertx.com/swagger.json
  reason: not-a-software-company
  state: none
created: '2026-12-19'
description: Prazer Therapeutics (프레이저테라퓨틱스) is a Seoul, South Korea based biotechnology company developing targeted protein degradation (TPD) therapeutics on its SPiDEM® platform, with a mission of making undruggable targets druggable and providing novel therapeutic strategies for refractory diseases; its pipeline targets viral infections and associated disease states. The company publishes a corporate website with science, pipeline, investor and careers information, and no public developer API was found.
image: https://prazertx.com/pages/layout/prazer/kor/images/og_thumb.png
layout: provider
modified: '2026-12-24'
name: Prazer Therapeutics
nav: Providers
network: true
overview: Prazer Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Targeted Protein Degradation.
random_paper: 37
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prazer Therapeutics Domain Security
  slug: prazertherapeutics-domain-security
  summary_line: TLSv1.2
slug: prazertherapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Targeted Protein Degradation
- Life Sciences
- South Korea
website: https://prazertx.com
---
