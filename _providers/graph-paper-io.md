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
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Check a Graph Paper plot document and get the link that opens it as an editable draft.
  name: Graph Paper Plot Link Service
  slug: graph-paper-plot-link-service
artifact_total: 4
common:
- group: operate
  title: ''
  type: Support
  url: https://graph-paper.io/support
- group: auth
  href: https://artifacts.apis.io/graph-paper-io/security/graph-paper-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/graph-paper-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/graph-paper-io/llms/graph-paper-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graph-paper-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/graph-paper-io/mcp/graph-paper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/graph-paper-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/graph-paper-io/well-known/graph-paper-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/graph-paper-io-security.txt
- group: agent
  href: https://artifacts.apis.io/graph-paper-io/well-known/graph-paper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graph-paper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/graph-paper-io/hosts/graph-paper-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graph-paper-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/graph-paper-io/vendors/graph-paper-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graph-paper-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graph-paper.io/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://graph-paper.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graph-paper.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/graph-paper-io/security/graph-paper-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/graph-paper-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/graph-paper-io/security/graph-paper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graph-paper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graph-paper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://graph-paper.io/landing.md
- group: docs
  title: ''
  type: APIReference
  url: https://graph-paper.io/for-agents/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://graph-paper.io/plotting-guide/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://graph-paper.io/?pricing=1
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://graph-paper.io/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Graph Paper provides an interactive web platform for plotting functions, exploring equations, and visualizing data with 2D and 3D graphs. Users can create mathematical visualizations, access a plotting guide, tips and tricks, and a showcase of examples. The service supports AI agents via a simple link and offers a custom plot document format for programmatic use.
image: https://graph-paper.io/og-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at graph-paper.io.
  name: Graph Paper MCP Server
  slug: graph-paper-io-mcp-yml
modified: '2026-11-10'
name: Graph Paper
nav: Providers
network: true
overview: 'Graph Paper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Visualization, Math, Plotting, Interactive, and Web App.


  Graph Paper''s developer surface includes support, documentation, API reference, getting-started guide, pricing, and 14 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 22.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.6
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 38.8
    discoverability: 85.0
    operational_transparency: 23.8
  previous_composite: 24.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graph-paper-io/graph-paper-io-2026-12-08T213125.png
security:
- kind: domain-security
  name: Graph Paper Domain Security
  slug: graph-paper-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Graph Paper Vulnerability Disclosure
  slug: graph-paper-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: graph-paper-io
tags:
- Visualization
- Math
- Plotting
- Interactive
- Web App
website: https://graph-paper.io/
---
