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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wisemango-io/security/wisemango-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wisemango-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wisemango-io/llms/wisemango-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wisemango-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wisemango-io/mcp/wisemango-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wisemango-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wisemango-io/well-known/wisemango-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wisemango-io-security.txt
- group: agent
  href: https://artifacts.apis.io/wisemango-io/well-known/wisemango-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wisemango-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wisemango-io/hosts/wisemango-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wisemango-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wisemango-io/vendors/wisemango-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wisemango-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wisemango-io/security/wisemango-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wisemango-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wisemango-io/security/wisemango-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wisemango-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wisemango.io/
- group: company
  title: ''
  type: Blog
  url: https://wisemango.io/blog/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://wisemango.io/ghostwriting/
- group: commercial
  title: ''
  type: Pricing
  url: https://wisemango.io/ghostwriting/
created: '2026-11-28'
description: Wise Mango, Inc. is a founder‑led B2B content agency that helps SaaS and AI founders amplify their voice on LinkedIn, Reddit, and AI search. Since 2015 the team has produced thousands of LinkedIn posts, ghostwriting, video, and research assets, offering strategy, distribution, and lead‑magnet creation. They provide free guides, a LinkedIn profile grader, and bespoke ghostwriting services to scale founder‑driven marketing.
image: https://wisemango.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at wisemango.io.
  name: Wise Mango, Inc. MCP Server
  slug: wisemango-io-mcp-yml
modified: '2026-11-28'
name: Wise Mango, Inc.
nav: Providers
network: true
overview: 'Wise Mango, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Content Marketing, Ghostwriting, Software-as-a-Service, and Artificial Intelligence.


  Wise Mango, Inc.''s developer surface includes engineering blog, documentation, pricing, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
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
  name: Wise Mango, Inc. Domain Security
  slug: wisemango-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wise Mango, Inc. Vulnerability Disclosure
  slug: wisemango-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wisemango-io
tags:
- B2B
- Content Marketing
- Ghostwriting
- Software-as-a-Service
- Artificial Intelligence
website: https://wisemango.io/
---
