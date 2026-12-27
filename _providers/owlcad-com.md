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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OwlCAD Agentic Access
  operation_count: 1
  slug: owlcad-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: API & MCP endpoints for parametric 3D CAD modeling, mesh evaluation, print checks, and file export.
  name: OwlCAD API
  slug: owlcad-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/owlcad-com/agentic-access/owlcad-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/owlcad-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/owlcad-com/rules/owlcad-com-rules.yml
  title: ''
  type: Spectral
  url: rules/owlcad-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/owlcad-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/owlcad-com/changelog/owlcad-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/owlcad-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/owlcad-com/errors/owlcad-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/owlcad-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/owlcad-com/conformance/owlcad-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/owlcad-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/owlcad-com/llms/owlcad-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owlcad-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/owlcad-com/mcp/owlcad-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/owlcad-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/owlcad-com/well-known/owlcad-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owlcad-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/owlcad-com/hosts/owlcad-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/owlcad-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/owlcad-com/vendors/owlcad-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/owlcad-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://owlcad.com/changelog
- group: auth
  href: https://artifacts.apis.io/owlcad-com/authentication/owlcad-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/owlcad-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/owlcad-com/security/owlcad-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owlcad-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://owlcad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://owlcad.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://owlcad.com/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://owlcad.com/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://owlcad.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://owlcad.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://owlcad.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://owlcad.com/terms
created: '2026-11-20'
description: OwlCAD provides a free, browser‑based parametric CAD platform for designing 3D‑printable parts. Users can create and edit solid models with dimensions that can be changed at any time, export to STL, 3MF, STEP, DXF and many other formats, and preview models directly in the web app. The service runs entirely in the browser, requires no account, and is aimed at hobbyists, educators and professionals seeking quick, iterative design without installing heavy CAD software.
image: https://owlcad.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.owlcad.com.
  name: OwlCAD MCP Server
  slug: owlcad-com-mcp-yml
modified: '2026-11-20'
name: OwlCAD
nav: Providers
network: true
overview: 'OwlCAD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CAD, 3D Printing, Browser, Parametric, and Free.


  The OwlCAD catalog on APIs.io includes 1 Spectral governance ruleset.


  OwlCAD''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 15 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OwlCAD API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: owlcad-com-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OwlCAD Authentication
  slug: owlcad-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OwlCAD Domain Security
  slug: owlcad-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: execute-mcp-request
  slug: owlcad-com-execute-mcp-request
  url: https://artifacts.apis.io/owlcad-com/skills/owlcad-com-execute-mcp-request.md
slug: owlcad-com
tags:
- CAD
- 3D Printing
- Browser
- Parametric
- Free
website: https://owlcad.com/
---
