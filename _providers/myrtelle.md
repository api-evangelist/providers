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
- group: company
  title: ''
  type: BlogRSS
  url: https://myrtellegtx.com/feed/
- group: auth
  href: https://artifacts.apis.io/myrtelle/security/myrtelle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myrtelle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myrtellegtx.com/
coverage:
  checked: '2026-08-26'
  detail: Myrtelle is a clinical-stage gene therapy developer (lead program MYR-101 / rAAV-Olig001-ASPA for Canavan disease) with no developer program of any kind — its reachable property canavantreatment.com 404s on every OpenAPI, GraphQL, llms.txt, agent-card and /.well-known/ path and exposes only stock WordPress core routes at /wp-json, no GitHub organization exists (api.github.com/orgs/myrtelle returns 404), and no first-party package is published to npm or PyPI.
  evidence:
  - status: 404
    url: https://canavantreatment.com/openapi.json
  - status: 404
    url: https://canavantreatment.com/.well-known/agent-card.json
  - status: 404
    url: https://canavantreatment.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/myrtelle
  - status: 404
    url: https://pypi.org/pypi/myrtelle/json
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Myrtelle, Inc. is a clinical-stage biotechnology company headquartered in Wakefield, Massachusetts, developing gene therapies for myelin-based disorders of the central nervous system. Its lead program, MYR-101 (rAAV-Olig001-ASPA), is a first-in-class oligotrophic recombinant adeno-associated virus gene therapy for Canavan disease, a rare and fatal childhood genetic brain disease caused by mutations in the ASPA gene. The program is licensed exclusively worldwide from Pfizer Inc., holds Orphan Drug, Fast Track and Rare Pediatric Disease designations in the US with similar designations in Europe, and has reported Phase 1/2 interim results in Nature Medicine. Myrtelle is a therapeutics developer, not a software company: it publishes no developer program, API, SDK or machine-readable API contract, and is profiled here for network completeness only.'
layout: provider
modified: '2026-10-06'
name: Myrtelle
nav: Providers
network: true
overview: Myrtelle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Therapy, Life Sciences, and Pharmaceuticals.
random_paper: 38
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myrtelle/myrtelle-2026-09-02T150708.png
security:
- kind: domain-security
  name: Myrtelle Domain Security
  slug: myrtelle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myrtelle
tags:
- Company
- Biotechnology
- Gene Therapy
- Life Sciences
- Pharmaceuticals
- Clinical Trials
- Rare Disease
- Healthcare
website: https://myrtellegtx.com/
---
