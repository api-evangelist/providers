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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Ukraine Border services (details not publicly documented)
  name: Ukraine Border API
  slug: ukraine-border-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ukraineborder-com/llms/ukraineborder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ukraineborder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ukraineborder-com/mcp/ukraineborder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ukraineborder-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ukraineborder-com/hosts/ukraineborder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ukraineborder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ukraineborder-com/vendors/ukraineborder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ukraineborder-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ukraineborder-com/security/ukraineborder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukraineborder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ukraineborder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ukraineborder.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ukraineborder.com/en/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ukraineborder.com/en/legal/cookies
coverage:
  checked: '2026-11-27'
  detail: Main site returns HTML but no machine‑readable API spec; attempts to fetch OpenAPI at typical paths returned 404.
  evidence:
  - status: 404
    url: https://api.ukraineborder.com/openapi.json
  - status: 404
    url: https://www.ukraineborder.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UkraineBorder provides comprehensive travel guidance, border crossing information, customs regulations, safety advisories, and war‑risk travel insurance for visitors to Ukraine. The service offers up‑to‑date guides on border checkpoints, customs allowances, regional safety conditions, and insurance options, all curated by editors based in Kyiv and regularly reviewed to ensure accuracy during evolving circumstances.
image: https://www.ukraineborder.com/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.ukraineborder.com.
  name: UkraineBorder MCP Server
  slug: ukraineborder-com-mcp-yml
modified: '2026-11-27'
name: UkraineBorder
nav: Providers
network: true
overview: 'UkraineBorder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Border, Safety, Insurance, and Ukraine.


  UkraineBorder''s developer surface includes documentation and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UkraineBorder Domain Security
  slug: ukraineborder-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ukraineborder-com
tags:
- Travel
- Border
- Safety
- Insurance
- Ukraine
- guide
website: https://ukraineborder.com/
---
