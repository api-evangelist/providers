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
- description: API for IMERGEA's cross‑border M&A advisory platform. Documentation is not publicly machine‑readable.
  name: IMERGEA API
  slug: imergea-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/imergea-com/llms/imergea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imergea-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/imergea-com/mcp/imergea-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imergea-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/imergea-com/hosts/imergea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imergea-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.imergea.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.imergea.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.imergea.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Imergea-com
- group: auth
  href: https://artifacts.apis.io/imergea-com/security/imergea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imergea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imergea.com/
created: '2026-11-12'
description: IMERGEA provides independent cross‑border M&A advisory for SMEs, offering valuation, capital‑raising, export‑strategy guidance and a self‑service deal portal with free digital tools. It serves worldwide clients, combining expert consulting with an online platform to streamline cross‑border transactions and growth initiatives.
image: https://imergea.com/assets/images/og-imergea.png
layout: provider
mcp_servers:
- description: Remote MCP server at imergea.com.
  name: IMERGEA MCP Server
  slug: imergea-com-mcp-yml
modified: '2026-11-12'
name: IMERGEA
nav: Providers
network: true
overview: IMERGEA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cross-Border, M&A, Advisory, Deal-Portal, and Small Business.
random_paper: 14
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imergea-com/imergea-com-2026-12-08T220111.png
security:
- kind: domain-security
  name: IMERGEA Domain Security
  slug: imergea-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imergea-com
tags:
- Cross-Border
- M&A
- Advisory
- Deal-Portal
- Small Business
website: https://imergea.com/
---
