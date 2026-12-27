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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nanocellect-biomedical/llms/nanocellect-biomedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanocellect-biomedical-llms.txt
- group: agent
  href: https://artifacts.apis.io/nanocellect-biomedical/well-known/nanocellect-biomedical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nanocellect-biomedical-well-known.yml
- group: other
  href: https://artifacts.apis.io/nanocellect-biomedical/hosts/nanocellect-biomedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanocellect-biomedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanocellect-biomedical/vendors/nanocellect-biomedical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanocellect-biomedical-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://nanocellect.com/login/
- group: auth
  href: https://artifacts.apis.io/nanocellect-biomedical/security/nanocellect-biomedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanocellect-biomedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanocellect.com
- group: company
  title: ''
  type: Blog
  url: https://nanocellect.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanocellect.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanocellect.com/terms-and-conditions
coverage:
  checked: '2026-12-16'
  detail: No public API documentation or machine‑readable contract was found on the company website.
  evidence:
  - status: 404
    url: https://nanocellect.com/api
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: NanoCellect Biomedical develops microfluidic cell sorting technologies for gentle, high‑throughput single‑cell analysis. Their products, including the WOLF G2 cell sorter and N1 single‑cell dispenser, serve applications in stem‑cell research, plant biology, genomics, antibody discovery, cell‑line development, and gene editing. The company provides resources such as scientific publications, webinars, and a blog, and offers a shop for consumables and accessories.
layout: provider
modified: '2026-12-16'
name: NanoCellect Biomedical
nav: Providers
network: true
overview: 'NanoCellect Biomedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Sorting, Single Cell Analysis, and Research Tools.


  NanoCellect Biomedical''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NanoCellect Biomedical Domain Security
  slug: nanocellect-biomedical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nanocellect-biomedical
tags:
- Company
- Biotechnology
- Cell Sorting
- Single Cell Analysis
- Research Tools
website: https://nanocellect.com
---
