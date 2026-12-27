---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CastPitch Agentic Access
  operation_count: 4
  slug: castpitch-dev-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: Streamable HTTP MCP server exposing the CastPitch tools (castpitch_quote, search_podcast_transcripts, discover_beat_journalists, enrich_verified_booking_contact), listed in the official MCP Registry a
  name: CastPitch MCP Server
  slug: castpitch-mcp-server
- baseURL: https://castpitch.dev
  baseurl_source: declared
  description: The Tools API from CastPitch, for tools.
  name: CastPitch Tools API
  slug: castpitch-dev-tools-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/castpitch-dev/agentic-access/castpitch-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/castpitch-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/castpitch-dev/plans/castpitch-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/castpitch-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/castpitch-dev/rules/castpitch-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/castpitch-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/castpitch-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/castpitch-dev/conventions/castpitch-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/castpitch-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/castpitch-dev/conventions/castpitch-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/castpitch-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/castpitch-dev/errors/castpitch-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/castpitch-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/castpitch-dev/conformance/castpitch-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/castpitch-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/castpitch-dev/llms/castpitch-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/castpitch-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/castpitch-dev/a2a/castpitch-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/castpitch-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/castpitch-dev/mcp/castpitch-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/castpitch-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/castpitch-dev/mcp/castpitch-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/castpitch-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/castpitch-dev/well-known/castpitch-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/castpitch-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/castpitch-dev/hosts/castpitch-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/castpitch-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/castpitch-dev/integrations/castpitch-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/castpitch-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/castpitch-dev/vendors/castpitch-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/castpitch-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/castpitch-dev/packages/castpitch-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/castpitch-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/castpitch-dev/packages/castpitch-dev-packages.yml
  title: ''
  type: Packages
  url: packages/castpitch-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/castpitch-dev/authentication/castpitch-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/castpitch-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/castpitch-dev/security/castpitch-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/castpitch-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://castpitch.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://castpitch.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://castpitch.dev/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://castpitch.dev/templates
- group: commercial
  title: ''
  type: Pricing
  url: https://castpitch.dev/ai-info
- group: start
  title: ''
  type: SignUp
  url: https://castpitch.dev/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://castpitch.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://castpitch.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anthonymorey
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/anthonymorey/castpitch-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://castpitch.dev/privacy
created: '2026-12-23'
description: 'CastPitch is an independent podcast guest and PR research platform operated by Aussie-AI Ltd (England & Wales, Companies House 17193460). It searches indexed podcast episode transcripts for a topic or guest and returns the exact spoken quote, discovers beat journalists writing about an industry or competitor, and verifies producer or reporter booking emails with zero credits charged on misses. It is agent-first: the same prepaid credit wallet drives a web app, a REST API described by a published OpenAPI 3.1 document, a Streamable HTTP MCP server, an A2A agent card and a provider-published SKILL.md, with x402 USDC payments accepted as an accountless alternative.'
image: https://castpitch.dev/static/media/castpitch-hero-poster.jpg?v=25
layout: provider
mcp_servers:
- description: Remote MCP server at castpitch.dev requiring an API key; 4 tools listed.
  name: CastPitch MCP Server
  slug: castpitch-mcp
modified: '2026-12-23'
name: CastPitch
nav: Providers
network: true
overview: 'CastPitch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Tools API, and 1 more. Tagged areas include Company, Podcasts, Public Relations, Journalists, and Email Verification.


  The CastPitch catalog on APIs.io includes 1 Spectral governance ruleset.


  CastPitch''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 26 more developer resources.'
plans:
- name: CastPitch Plans Pricing
  plan_count: 3
  slug: castpitch-dev-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: CastPitch Rate Limits
  slug: castpitch-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: CastPitch API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: castpitch-dev-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CastPitch Authentication
  slug: castpitch-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CastPitch Domain Security
  slug: castpitch-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: castpitch
  slug: castpitch-dev-castpitch-provider-skill
  url: https://artifacts.apis.io/castpitch-dev/skills/castpitch-dev-castpitch-provider-skill.md
slug: castpitch-dev
tags:
- Company
- Podcasts
- Public Relations
- Journalists
- Email Verification
- MCP
- Agents
- Media Research
website: https://castpitch.dev/
---
