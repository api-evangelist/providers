---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
- description: Machine Control Protocol (MCP) providing tool definitions for useSignal utilities.
  name: usesignal MCP
  slug: usesignal-mcp
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/usesignal-dev/mcp/usesignal-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usesignal-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/usesignal-dev/hosts/usesignal-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usesignal-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/usesignal-dev/vendors/usesignal-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usesignal-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usesignal-dev/security/usesignal-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usesignal-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesignal.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.usesignal.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.usesignal.dev/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.usesignal.dev/
- group: operate
  title: ''
  type: Support
  url: https://www.usesignal.dev/support
- group: company
  title: ''
  type: Blog
  url: https://www.usesignal.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usesignal.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usesignal.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usesignal.dev/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://www.usesignal.dev/roadmap
- group: build
  title: ''
  type: Postman
  url: https://www.usesignal.dev/postman
- group: start
  title: ''
  type: SignUp
  url: https://www.usesignal.dev/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.usesignal.dev/
- group: other
  href: https://artifacts.apis.io/usesignal-dev/privacy/usesignal-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usesignal-dev-privacy-policy.yml
created: '2026-10-31'
description: useSignal offers a suite of free, browser‑based tools that require no registration. Users can download video or audio from URLs, record screen or voice, compress and merge PDF files, generate QR codes, and format or beautify JSON data. All tools run client‑side, ensuring privacy and quick results, and are accessible via a clean web interface at usesignal.dev.
image: https://www.usesignal.dev/og/usesignal.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.usesignal.dev.
  name: usesignal-dev MCP Server
  slug: usesignal-dev-mcp-yml
modified: '2026-10-31'
name: usesignal-dev
nav: Providers
network: true
overview: 'usesignal-dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Audio, PDF, QR Codes, and JSON.


  usesignal-dev''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: usesignal-dev Authentication
  slug: usesignal-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: usesignal-dev Domain Security
  slug: usesignal-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: usesignal-dev
tags:
- Video
- Audio
- PDF
- QR Codes
- JSON
website: https://usesignal.dev/
---
