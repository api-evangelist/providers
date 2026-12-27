---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Favicon Generator Agentic Access
  operation_count: 7
  slug: favicongenerator-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, POST only, JSON responses, stateless, no auth) exposing the same read-only favicon tools as the REST API: generate_text_favicon, search_icons, get_icon_svg, get_ins'
  name: Favicon Generator MCP Server
  slug: favicon-generator-mcp-server
- baseURL: https://favicongenerator.io
  baseurl_source: declared
  description: The Icons API from Favicon Generator, for icons.
  name: Favicon Generator Icons API
  slug: favicongenerator-io-icons-api
- baseURL: https://favicongenerator.io
  baseurl_source: declared
  description: The Install Code API from Favicon Generator, for install code.
  name: Favicon Generator Install Code API
  slug: favicongenerator-io-install-code-api
- baseURL: https://favicongenerator.io
  baseurl_source: declared
  description: The Platforms API from Favicon Generator, for platforms.
  name: Favicon Generator Platforms API
  slug: favicongenerator-io-platforms-api
- baseURL: https://favicongenerator.io
  baseurl_source: declared
  description: The Text Favicon API from Favicon Generator, for text favicon.
  name: Favicon Generator Text Favicon API
  slug: favicongenerator-io-text-favicon-api
- baseURL: https://favicongenerator.io
  baseurl_source: declared
  description: The Text Favicon.svg API from Favicon Generator, for text favicon.svg.
  name: Favicon Generator Text Favicon.svg API
  slug: favicongenerator-io-text-favicon-svg-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/favicongenerator-io/agentic-access/favicongenerator-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/favicongenerator-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/favicongenerator-io/plans/favicongenerator-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/favicongenerator-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/favicongenerator-io/rules/favicongenerator-io-rules.yml
  title: ''
  type: Spectral
  url: rules/favicongenerator-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/favicongenerator-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/favicongenerator-io/conventions/favicongenerator-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/favicongenerator-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/favicongenerator-io/errors/favicongenerator-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/favicongenerator-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/favicongenerator-io/conformance/favicongenerator-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/favicongenerator-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/favicongenerator-io/llms/favicongenerator-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/favicongenerator-io-llms.txt
- group: build
  href: https://artifacts.apis.io/favicongenerator-io/mcp/favicongenerator-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/favicongenerator-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/favicongenerator-io/mcp/favicongenerator-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/favicongenerator-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/favicongenerator-io/well-known/favicongenerator-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/favicongenerator-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/favicongenerator-io/hosts/favicongenerator-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/favicongenerator-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/favicongenerator-io/vendors/favicongenerator-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/favicongenerator-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://favicongenerator.io/
- group: auth
  href: https://artifacts.apis.io/favicongenerator-io/security/favicongenerator-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favicongenerator-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://favicongenerator.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://favicongenerator.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://favicongenerator.io/tutorials
- group: commercial
  title: ''
  type: TermsOfService
  url: https://favicongenerator.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://favicongenerator.io/privacy
- group: other
  title: ''
  type: APICatalog
  url: https://favicongenerator.io/.well-known/api-catalog
- group: agent
  title: ''
  type: AgentSkills
  url: https://favicongenerator.io/.well-known/agent-skills/index.json
created: '2026-12-25'
description: Favicon Generator (favicongenerator.io) is a free, browser-based favicon tool that builds SVG, PNG, ICO, Apple Touch and PWA icons from text, emoji, images, SVG code or open-source icons, with no sign-up and no uploads. It also exposes its favicon logic to developers and AI agents as a free, read-only, keyless REST API described by an OpenAPI 3.1 document, a remote Streamable HTTP MCP server, WebMCP browser tools, a published Agent Skill and llms.txt discovery files.
image: https://favicongenerator.io/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at favicongenerator.io over streamable HTTP; 5 tools listed.
  name: Favicon Generator MCP Server
  slug: favicon-generator
- description: ''
  name: MCP server card
  slug: mcp-server-card
modified: '2026-12-25'
name: Favicon Generator
nav: Providers
network: true
overview: 'Favicon Generator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Icons API, Install Code API, Platforms API, and 3 more. Tagged areas include Company, Favicons, Icons, SVG, and Web Development.


  The Favicon Generator catalog on APIs.io includes 1 Spectral governance ruleset.


  Favicon Generator''s developer surface includes documentation, getting-started guide, and 20 more developer resources.'
plans:
- name: Favicon Generator Plans Pricing
  plan_count: 1
  slug: favicongenerator-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Favicon Generator Rate Limits
  slug: favicongenerator-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Favicon Generator API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: favicongenerator-io-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 39.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Favicon Generator Domain Security
  slug: favicongenerator-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: create-favicon
  slug: favicongenerator-io-create-favicon
  url: https://artifacts.apis.io/favicongenerator-io/skills/favicongenerator-io-create-favicon.md
slug: favicongenerator-io
tags:
- Company
- Favicons
- Icons
- SVG
- Web Development
- MCP
- Developer Tools
- Free APIs
website: https://favicongenerator.io/
---
