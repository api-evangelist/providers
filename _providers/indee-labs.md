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
- description: Indee Labs does not expose a public API. Their platform is hardware-focused for cell therapy research.
  name: Indee Labs API
  slug: indee-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/indee-labs/hosts/indee-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indee-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/indee-labs/vendors/indee-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indee-labs-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.indeelabs.com/media
- group: company
  title: ''
  type: Blog
  url: https://www.indeelabs.com/blog
- group: auth
  href: https://artifacts.apis.io/indee-labs/security/indee-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indee-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.indeelabs.com
created: '2026-12-17'
description: Indee Labs develops patented non‑viral microfluidic technology for engineered cell therapies. Their Hydropore™ platform rapidly delivers small molecules, nucleic acids, proteins and gene‑editing complexes into immune cells, enabling scalable research and manufacturing of T‑cell immunotherapies. The company offers solutions for high‑throughput screening, knockout/knock‑in genome editing, and clinical‑grade cell production, supporting biotech R&D with ISO‑13485‑compliant systems.
image: http://static1.squarespace.com/static/6008862cd4535b44c9031c71/t/6064b105de17a817b4261928/1617211656134/IL-FINISHED-LOGO-HORIZONTAL%2B%25281%2529.jpg?format=1500w
layout: provider
modified: '2026-12-17'
name: Indee Labs
nav: Providers
network: true
overview: 'Indee Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Microfluidics, and Non-viral Delivery.


  Indee Labs'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    mcp: derived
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
  name: Indee Labs Domain Security
  slug: indee-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: indee-labs
tags:
- Company
- Biotechnology
- Cell Therapy
- Microfluidics
- Non-viral Delivery
website: https://www.indeelabs.com
---
