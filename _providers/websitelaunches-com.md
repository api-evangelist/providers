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
- description: 'Fast domain enrichment API. Get authority scores, domain age, launch detection, and industry classification. Batch lookups up to 50k domains. Free tier: 3k lookups/month.'
  name: Domain Intelligence API
  slug: domain-intelligence-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/websitelaunches-com/llms/websitelaunches-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/websitelaunches-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/websitelaunches-com/mcp/websitelaunches-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/websitelaunches-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/websitelaunches-com/hosts/websitelaunches-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/websitelaunches-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/websitelaunches-com/security/websitelaunches-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/websitelaunches-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://websitelaunches.com/
- group: company
  title: ''
  type: Blog
  url: https://websitelaunches.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TaylorHawkes
- group: start
  title: ''
  type: Login
  url: https://websitelaunches.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://websitelaunches.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://websitelaunches.com/register.php?redirect_uri=%2F
- group: operate
  title: ''
  type: Support
  url: https://websitelaunches.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://websitelaunches.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://websitelaunches.com/api
created: '2026-11-28'
description: Website Launches is a public directory of newly launched websites. It provides a launch record for each site, showing when it was first detected, key registration details, and an immutable snapshot at launch. Over time, listings accumulate observable trust signals as sites establish ownership and presence across the web, helping understand what is real. The service is built to offer reliable information about new website launches.
image: https://websitelaunches.com/images/wl_logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at websitelaunches.com.
  name: Website Launches MCP Server
  slug: websitelaunches-com-mcp-yml
modified: '2026-11-28'
name: Website Launches
nav: Providers
network: true
overview: 'Website Launches is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Data, Public, Websites, and Launches.


  Website Launches'' developer surface includes engineering blog, signup flow, support, API reference, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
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
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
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
security:
- kind: domain-security
  name: Website Launches Domain Security
  slug: websitelaunches-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: websitelaunches-com
tags:
- Directory
- Data
- Public
- Websites
- Launches
website: https://websitelaunches.com/
---
