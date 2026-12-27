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
    mcp_registry_listing: listed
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol (MCP) API for EZ Annuity providing tools and state transfer rules.
  name: EZ Annuity MCP
  slug: ez-annuity-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ezannuity-org/llms/ezannuity-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezannuity-org-llms.txt
- group: build
  href: https://artifacts.apis.io/ezannuity-org/mcp/ezannuity-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ezannuity-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ezannuity-org/mcp/ezannuity-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ezannuity-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/ezannuity-org/hosts/ezannuity-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezannuity-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezannuity-org/vendors/ezannuity-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezannuity-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ezannuity.org/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.ezannuity.org/blog
- group: auth
  href: https://artifacts.apis.io/ezannuity-org/security/ezannuity-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezannuity-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ezannuity.org/
created: '2026-11-07'
description: EZ Annuity helps you understand, value, and sell all or part of your annuity or structured settlement. It offers free valuations, clear guidance, and no‑obligation quotes, connecting you with specialists to discuss options and get cash now. The service aims to simplify the complex process of annuity sales for consumers across the United States.
image: https://www.ezannuity.org/images/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.ezannuity.org.
  name: EZ Annuity MCP Server
  slug: ezannuity-org-mcp-yml
modified: '2026-11-07'
name: EZ Annuity
nav: Providers
network: true
overview: 'EZ Annuity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Annuities, Structured Settlements, Financial Services, and EZ Annuity.


  EZ Annuity''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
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
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EZ Annuity Domain Security
  slug: ezannuity-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ezannuity-org
tags:
- Finance
- Annuities
- Structured Settlements
- Financial Services
- EZ Annuity
website: https://www.ezannuity.org/
---
