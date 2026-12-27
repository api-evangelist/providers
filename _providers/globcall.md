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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that lets AI assistants such as ChatGPT and Claude look up any phone number, area code or country (local time, calling code and per-minute price), place a call to any mobile or landl
  name: GlobCall MCP Server
  slug: globcall-mcp-server
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/globcall/llms/globcall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globcall-llms.txt
- group: other
  href: https://artifacts.apis.io/globcall/hosts/globcall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globcall-hosts.yml
- group: other
  href: https://artifacts.apis.io/globcall/vendors/globcall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globcall-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globcall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globcall.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://globcall.com/blog
- group: auth
  href: https://artifacts.apis.io/globcall/security/globcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globcall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globcall.com
- group: docs
  title: ''
  type: Documentation
  url: https://globcall.com/mcp
created: '2026-12-05'
description: GlobCall provides cheap international VoIP calling and AI-powered voice agents that enable businesses to make and receive calls over Wi‑Fi without SIM cards or contracts. Users can purchase local numbers, set up AI agents to answer calls, book appointments, and transfer calls, all at rates as low as $0.02 per minute. The platform offers a web‑based dashboard, API access for developers, and supports multiple languages for customer support.
image: https://globcall.com/images/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at globcall.com over streamable HTTP; 5 tools listed.
  name: GlobCall MCP Server
  slug: globcall
modified: '2026-12-16'
name: GlobCall
nav: Providers
network: true
overview: 'GlobCall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include VoIP, Artificial Intelligence, Communications, International Calling, and Business.


  GlobCall''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globcall/globcall-2026-12-08T212529.png
security:
- kind: domain-security
  name: GlobCall Domain Security
  slug: globcall-domain-security
  summary_line: TLSv1.3 · DMARC
slug: globcall
tags:
- VoIP
- Artificial Intelligence
- Communications
- International Calling
- Business
website: https://globcall.com
---
