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
  href: https://artifacts.apis.io/nitroduck/hosts/nitroduck-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nitroduck-hosts.yml
- group: other
  href: https://artifacts.apis.io/nitroduck/vendors/nitroduck-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nitroduck-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nitroduck/security/nitroduck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitroduck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nitroduck.tech/
coverage:
  checked: '2026-12-24'
  detail: Nitroduck is a wet-lab biotech (YC F26) whose product is CRISPR-loaded pollen delivered physically to plant breeders; the front door nitroduck.tech is a React SPA whose only rendered text is the tagline "We make every crop editable", no developer portal or docs host exists, /api /docs /developers all 404, and api.nitroduck.tech / docs.nitroduck.tech do not resolve.
  evidence:
  - status: 200
    url: https://nitroduck.tech/
  - status: 404
    url: https://nitroduck.tech/api
  - status: 404
    url: https://nitroduck.tech/docs
  - status: 0
    url: https://api.nitroduck.tech/
  - status: 0
    url: https://docs.nitroduck.tech/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Nitroduck is a Y Combinator Fall 2026 startup, founded by Matej Zamecnik, Matúš Grieš and Miro Rosputinský, that delivers CRISPR gene-editing machinery inside a pollen grain so plant breeders can introduce new colors, flavors and disease-resistance traits into any fruit or vegetable crop without the slow tissue-culture regeneration step of conventional transformation. The team's earlier duckweed engineering method won the 2025 iGEM Grand Prize, and the pitch to breeders is to send pollen and a trait request, receive CRISPR-loaded pollen back, and pollinate as usual to obtain edited seed.
layout: provider
modified: '2026-12-24'
name: Nitroduck
nav: Providers
network: true
overview: Nitroduck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Agriculture, Gene Editing, and CRISPR.
random_paper: 19
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nitroduck Domain Security
  slug: nitroduck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nitroduck
tags:
- Company
- Biotechnology
- Agriculture
- Gene Editing
- CRISPR
- Plant Breeding
- Y Combinator
website: https://nitroduck.tech/
---
