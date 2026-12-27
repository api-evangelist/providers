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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Interactive guides and tools for boat buyers provided by MyBoatGuru.
  name: MyBoatGuru Guides
  slug: myboatguru-guides
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/myboatguru-com/llms/myboatguru-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myboatguru-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/myboatguru-com/mcp/myboatguru-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/myboatguru-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/myboatguru-com/hosts/myboatguru-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myboatguru-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://myboatguru.com/guides
- group: auth
  href: https://artifacts.apis.io/myboatguru-com/security/myboatguru-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myboatguru-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myboatguru.com/
- group: company
  title: ''
  type: About
  url: https://myboatguru.com/about
- group: operate
  title: ''
  type: Contact
  url: https://myboatguru.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myboatguru.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myboatguru.com/terms
created: '2026-11-18'
description: MyBoatGuru provides free, interactive tools to help first‑time boat buyers discover the right type of boat, estimate ownership costs, and create a personalized checklist. Founded by software engineer Hooman, the site offers a quiz, affordability calculator, gear list, and inspection guide, all aimed at simplifying the often confusing boat‑buying process. All tools remain free and are supported by affiliate commissions.
layout: provider
mcp_servers:
- description: Remote MCP server at myboatguru.com.
  name: MyBoatGuru MCP Server
  slug: myboatguru-com-mcp-yml
modified: '2026-11-18'
name: MyBoatGuru
nav: Providers
network: true
overview: 'MyBoatGuru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Boat Buying, Tools, Free, and Affiliates.


  MyBoatGuru''s developer surface includes documentation and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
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
  name: MyBoatGuru Domain Security
  slug: myboatguru-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myboatguru-com
tags:
- Company
- Boat Buying
- Tools
- Free
- Affiliates
website: https://myboatguru.com/
---
