---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server that lets AI coding agents (Cursor, Claude Desktop, VS Code and other MCP clients) generate and edit hand-drawn CodePic diagrams. Authenticated with a Bearer API key '
  name: CodePic MCP Server
  slug: codepic-mcp-server
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/codepic-cc/plans/codepic-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codepic-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codepic-cc/conventions/codepic-cc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codepic-cc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codepic-cc/authentication/codepic-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codepic-cc-authentication.yml
- group: agent
  href: https://artifacts.apis.io/codepic-cc/llms/codepic-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codepic-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/codepic-cc/mcp/codepic-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codepic-cc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codepic-cc/well-known/codepic-cc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codepic-cc-security.txt
- group: agent
  href: https://artifacts.apis.io/codepic-cc/well-known/codepic-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codepic-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/codepic-cc/hosts/codepic-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codepic-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/codepic-cc/vendors/codepic-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codepic-cc-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://codepic.cc/blog/pricing-feature-comparison-table
- group: auth
  href: https://artifacts.apis.io/codepic-cc/security/codepic-cc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codepic-cc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codepic-cc/security/codepic-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codepic-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codepic.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://codepic.cc/tools/mcp
- group: company
  title: ''
  type: Blog
  url: https://codepic.cc/blog
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/abelce/codepic-mcp
- group: operate
  title: ''
  type: Support
  url: https://codepic.cc/contact
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/AKdfSQda5P
- group: company
  title: ''
  type: About
  url: https://codepic.cc/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codepic.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codepic.cc/privacy
- group: auth
  title: ''
  type: Security
  url: https://codepic.cc/security
- group: commercial
  href: https://artifacts.apis.io/codepic-cc/terms/codepic-cc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codepic-cc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codepic-cc/privacy/codepic-cc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codepic-cc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codepic-cc/eligibility/codepic-cc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codepic-cc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codepic-cc/ai-preferences/codepic-cc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codepic-cc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codepic-cc/data-license/codepic-cc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codepic-cc-data-license.yml
created: '2026-11-04'
description: CodePic (codepic.cc) is a free, hand-drawn style online whiteboard with an infinite canvas for sketching flowcharts, ER diagrams, wireframes, timelines and system architecture diagrams, usable without sign-up and exporting to PNG, SVG and JSON. It offers a remote MCP server (Streamable HTTP, API-key based) so AI coding agents such as Cursor and Claude Desktop can generate editable diagrams from natural-language prompts, plus a template library and diagramming guides.
image: https://cdn.codepic.cc/images/445a3827-14f4-48db-8c79-69d310af17c5/a3ec0b16-7091-4205-b596-e9af4b455727.webp
json_schemas:
- name: create_diagram input
  property_count: 4
  slug: codepic-cc-create-diagram-input
- name: create_from_template input
  property_count: 3
  slug: codepic-cc-create-from-template-input
- name: get_diagram input
  property_count: 1
  slug: codepic-cc-get-diagram-input
- name: get_shape_catalog input
  property_count: 3
  slug: codepic-cc-get-shape-catalog-input
- name: get_shape_docs input
  property_count: 0
  slug: codepic-cc-get-shape-docs-input
- name: list_templates input
  property_count: 1
  slug: codepic-cc-list-templates-input
- name: Codepic Cc Mcp Tools List
  property_count: 0
  slug: codepic-cc-mcp-tools-list
- name: update_diagram input
  property_count: 9
  slug: codepic-cc-update-diagram-input
layout: provider
mcp_servers:
- description: Official hosted CodePic MCP server (Streamable HTTP) that lets AI coding agents (Cursor, Claude Code/Desktop, VS Code, Codex, Windsurf, Cline) create and edit editable hand-drawn CodePic diagrams. Wri
  name: CodePic MCP Server
  slug: codepic-mcp-server
modified: '2026-11-04'
name: CodePic
nav: Providers
network: true
overview: 'CodePic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Whiteboard, Diagramming, Flowcharts, and MCP.


  CodePic''s developer surface includes authentication, pricing, documentation, engineering blog, support, and 22 more developer resources.'
plans:
- name: CodePic Plans Pricing
  plan_count: 1
  slug: codepic-cc-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: CodePic Rate Limits
  slug: codepic-cc-rate-limits
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodePic Authentication
  slug: codepic-cc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CodePic Domain Security
  slug: codepic-cc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CodePic Vulnerability Disclosure
  slug: codepic-cc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: codepic-cc
tags:
- Company
- Whiteboard
- Diagramming
- Flowcharts
- MCP
- AI Agents
- Visual Collaboration
website: https://codepic.cc/
---
