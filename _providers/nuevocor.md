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
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nuevocor/llms/nuevocor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuevocor-llms.txt
- group: agent
  href: https://artifacts.apis.io/nuevocor/mcp/nuevocor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nuevocor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nuevocor/well-known/nuevocor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuevocor-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuevocor/hosts/nuevocor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuevocor-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuevocor/vendors/nuevocor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuevocor-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nuevocor.com/privacynotice
- group: company
  title: ''
  type: Newsroom
  url: https://www.nuevocor.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.nuevocor.com/team/cheryl-lee
- group: auth
  href: https://artifacts.apis.io/nuevocor/security/nuevocor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuevocor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuevocor.com
coverage:
  checked: '2026-12-17'
  detail: Nuevocor provides no public API and has no developer program.
  evidence:
  - status: 200
    url: https://www.nuevocor.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Nuevocor is a biopharmaceutical company focused on developing novel, life‑saving medicines for untreatable cardiomyopathies. Leveraging a mechanobiology‑centered approach, the company aims to transform treatment options for patients with genetic heart muscle diseases by advancing gene‑therapy and protein‑based therapeutics. With global operations in the United States, Europe, and Singapore, Nuevocor collaborates with leading academic and industry partners to accelerate drug development and bring innovative therapies to market.
layout: provider
mcp_servers:
- description: Remote MCP server at www.nuevocor.com.
  name: Nuevocor MCP Server
  slug: nuevocor-mcp-yml
modified: '2026-12-17'
name: Nuevocor
nav: Providers
network: true
overview: Nuevocor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Cardiomyopathy, Gene Therapy, and Singapore.
random_paper: 1
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nuevocor Domain Security
  slug: nuevocor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuevocor
tags:
- Company
- Biopharma
- Cardiomyopathy
- Gene Therapy
- Singapore
website: https://www.nuevocor.com
---
