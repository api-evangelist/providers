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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer resources for YZ CPA services, though no public machine‑readable API specification was found.
  name: YZ CPA API
  slug: yz-cpa-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/yz-cpa-com/llms/yz-cpa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yz-cpa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/yz-cpa-com/mcp/yz-cpa-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yz-cpa-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yz-cpa-com/well-known/yz-cpa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yz-cpa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yz-cpa-com/hosts/yz-cpa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yz-cpa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yz-cpa-com/vendors/yz-cpa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yz-cpa-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yz-cpa-com/security/yz-cpa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yz-cpa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yz-cpa.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yz-cpa.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yz-cpa.com/terms/
coverage:
  checked: '2026-11-29'
  detail: The provider's website and docs contain no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://yz-cpa.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YZ CPA LLC is a bilingual Certified Public Accountant firm based in Austin, Texas, serving Chinese‑speaking individuals, families, and small businesses. They offer tax filing, RSU/ESPP handling, FBAR reporting, and other IRS tools, both locally and nationwide via remote services. The firm provides free community tax filing promotions and bilingual support throughout the tax season.
image: https://yz-cpa.com/assets/hero-banner.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at my.yz-cpa.com.
  name: YZ CPA LLC MCP Server
  slug: yz-cpa-com-mcp-yml
modified: '2026-11-28'
name: YZ CPA LLC
nav: Providers
network: true
overview: YZ CPA LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tax Preparation, Bilingual Services, Cross‑Border Tax, Small Business Accounting, and Individual Tax.
random_paper: 0
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 10.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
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
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YZ CPA LLC Domain Security
  slug: yz-cpa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: yz-cpa-com
tags:
- Tax Preparation
- Bilingual Services
- Cross‑Border Tax
- Small Business Accounting
- Individual Tax
- Remote Tax Services
website: https://yz-cpa.com/
---
