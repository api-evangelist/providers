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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/zhukovskyi-space/security/zhukovskyi-space-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zhukovskyi-space-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/zhukovskyi-space/llms/zhukovskyi-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zhukovskyi-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/zhukovskyi-space/mcp/zhukovskyi-space-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zhukovskyi-space-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zhukovskyi-space/well-known/zhukovskyi-space-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zhukovskyi-space-security.txt
- group: agent
  href: https://artifacts.apis.io/zhukovskyi-space/well-known/zhukovskyi-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zhukovskyi-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/zhukovskyi-space/hosts/zhukovskyi-space-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zhukovskyi-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/zhukovskyi-space/vendors/zhukovskyi-space-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zhukovskyi-space-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zhukovskyi.space/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://zhukovskyi.space/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/andronaft
- group: company
  title: ''
  type: Blog
  url: https://zhukovskyi.space/blog/
- group: auth
  href: https://artifacts.apis.io/zhukovskyi-space/security/zhukovskyi-space-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zhukovskyi-space-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zhukovskyi-space/security/zhukovskyi-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zhukovskyi-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zhukovskyi.space/
- group: docs
  title: ''
  type: Documentation
  url: https://zhukovskyi.space/mcp/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://zhukovskyi.space/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Dre Dev is the personal brand of Andrii Zhukovskyi, a platform engineer with over 7 years experience in Kubernetes, AWS, and cloud‑native backends. He publishes mobile apps and free web calculators, open‑source tools such as k8s‑guardian, Logbeam, and FileForge, and builds AI tooling on the Model Context Protocol. The one‑person project offers dozens of Android and iOS apps, plus web calculators for trades, cooking, and everyday tasks, all documented on his site.
image: https://zhukovskyi.space/img/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zhukovskyi.space.
  name: Dre Dev MCP Server
  slug: zhukovskyi-space-mcp-yml
modified: '2026-12-23'
name: Dre Dev
nav: Providers
network: true
overview: 'Dre Dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Dre Dev''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 61.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dre Dev Domain Security
  slug: zhukovskyi-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dre Dev Vulnerability Disclosure
  slug: zhukovskyi-space-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zhukovskyi-space
tags:
- Company
website: https://zhukovskyi.space/
---
