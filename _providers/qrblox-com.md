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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qrblox-com/llms/qrblox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrblox-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrblox-com/mcp/qrblox-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qrblox-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qrblox-com/well-known/qrblox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrblox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrblox-com/hosts/qrblox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrblox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrblox-com/vendors/qrblox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrblox-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qrblox-com/security/qrblox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrblox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrblox.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qrblox.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qrblox.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qrblox.com/mcp.html
- group: operate
  title: ''
  type: Support
  url: https://qrblox.com/support
- group: company
  title: ''
  type: Blog
  url: https://qrblox.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://qrblox.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrblox.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrblox.com/privacy
created: '2026-11-22'
description: Qrblox is a QR code app that hides freebies inside QR codes, enabling users to create round, collectible codes that open claim pages in a browser without requiring an app install, account, or payment. It serves deal‑hunters, small businesses, marketers, and developers, offering iOS/Android apps, a web portal, and a public MCP server for programmatic QR generation.
layout: provider
mcp_servers:
- description: Remote MCP server at app.qrblox.com requiring an API key.
  name: Qrblox MCP Server
  slug: qrblox-com-mcp-yml
modified: '2026-11-22'
name: Qrblox
nav: Providers
network: true
overview: 'Qrblox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Freebies, Mobile App, AI Integration, and Marketing.


  Qrblox''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qrblox Domain Security
  slug: qrblox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qrblox-com
tags:
- QR Codes
- Freebies
- Mobile App
- AI Integration
- Marketing
website: https://qrblox.com/
---
