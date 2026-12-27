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
  href: https://artifacts.apis.io/regcell/hosts/regcell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/regcell-hosts.yml
- group: other
  href: https://artifacts.apis.io/regcell/vendors/regcell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/regcell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/regcell/security/regcell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regcell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regcellbio.com/
- group: company
  title: ''
  type: Newsroom
  url: https://regcellbio.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://regcellbio.com/feed/
coverage:
  checked: '2026-12-23'
  detail: regcellbio.com is a WordPress brochure site for a Treg cell-therapy drug developer (mission, leadership, board, news only); its sitemap lists just the home and news pages, there is no llms.txt or security.txt, and api.regcellbio.com does not resolve.
  evidence:
  - status: 200
    url: https://regcellbio.com/
  - status: 200
    url: https://regcellbio.com/page-sitemap.xml
  - status: 404
    url: https://regcellbio.com/llms.txt
  - status: 0
    url: https://api.regcellbio.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: RegCell, Inc. is a cell-therapy biotechnology company working to restore self tolerance to the immune system to transform the treatment of autoimmune diseases. Built on the regulatory T cell (Treg) research of its scientific founder, Nobel laureate Dr. Shimon Sakaguchi, it is developing an epigenetic reprogramming platform for antigen-specific Treg therapies. It is a drug developer, not a software company, and publishes no public API or developer program.
image: https://regcellbio.com/wp-content/uploads/2025/03/placeholder.png
layout: provider
modified: '2026-12-23'
name: RegCell
nav: Providers
network: true
overview: RegCell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Autoimmune Diseases, and Immunology.
random_paper: 14
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RegCell Domain Security
  slug: regcell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: regcell
tags:
- Company
- Biotechnology
- Cell Therapy
- Autoimmune Diseases
- Immunology
- Regulatory T Cells
website: https://regcellbio.com/
---
