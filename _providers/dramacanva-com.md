---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DramaCanvas Agentic Access
  operation_count: 6
  slug: dramacanva-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://dramacanva.com/api/v1
  baseurl_source: declared
  description: REST API v1 for generating video, images and audio with DramaCanvas Access keys; submit a generation with an Idempotency-Key, poll or long-wait on it, cancel it, read the account balance and list publ
  name: DramaCanvas REST API
  slug: dramacanvas-rest-api
- description: Remote streamable-HTTP MCP server that lets agents create projects and canvases, import scripts, build storyboards, edit canvas nodes and generate media in the DramaCanvas workspace, authenticated wit
  name: DramaCanvas MCP Server
  slug: dramacanvas-mcp
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/dramacanva-com/agentic-access/dramacanva-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dramacanva-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dramacanva-com/rate-limits/dramacanva-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dramacanva-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dramacanva-com/plans/dramacanva-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dramacanva-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dramacanva-com/rules/dramacanva-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dramacanva-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/dramacanva-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dramacanva-com/changelog/dramacanva-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dramacanva-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/dramacanva-com/conventions/dramacanva-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dramacanva-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/dramacanva-com/conventions/dramacanva-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dramacanva-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dramacanva-com/security/dramacanva-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dramacanva-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dramacanva-com/scopes/dramacanva-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dramacanva-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/dramacanva-com/errors/dramacanva-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dramacanva-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dramacanva-com/conformance/dramacanva-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dramacanva-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dramacanva-com/llms/dramacanva-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dramacanva-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dramacanva-com/mcp/dramacanva-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dramacanva-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dramacanva-com/mcp/dramacanva-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dramacanva-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dramacanva-com/well-known/dramacanva-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dramacanva-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dramacanva-com/well-known/dramacanva-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dramacanva-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dramacanva-com/hosts/dramacanva-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dramacanva-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dramacanva-com/vendors/dramacanva-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dramacanva-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dramacanva-com/authentication/dramacanva-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dramacanva-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dramacanva-com/security/dramacanva-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dramacanva-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dramacanva-com/security/dramacanva-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dramacanva-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dramacanva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dramacanva.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dramacanva.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dramacanva.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dramacanva.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://dramacanva.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://dramacanva.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/echoD886
- group: commercial
  title: ''
  type: Pricing
  url: https://dramacanva.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dramacanva.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dramacanva.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://dramacanva.com/help
created: '2026-12-17'
description: 'DramaCanvas (formerly Say Action at isayaction.com, renamed 2026-10-12) is an AI filmmaking workspace for short dramas, films, music videos and commercials: scripts, storyboards on an infinite canvas, and AI image, video and audio generation paid with credits. It is agent-operable through a remote MCP server (OAuth or Access key bearer) advertised by an MCP server card at /.well-known/mcp/server-card.json, and exposes a REST API v1 with an OpenAPI 3.1 contract for submitting, polling and cancelling generations, reading the account and listing models.'
image: https://dramacanva.com/brand/say-action/og-default-en-v5.png
layout: provider
mcp_servers:
- description: Remote MCP server at dramacanva.com over streamable HTTP requiring OAuth; 22 tools listed.
  name: DramaCanvas MCP Server
  slug: dramacanvas-mcp-server
modified: '2026-12-17'
name: DramaCanvas
nav: Providers
network: true
overview: 'DramaCanvas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include Company, AI Video Generation, Filmmaking, Generative AI, and MCP.


  The DramaCanvas catalog on APIs.io includes 1 Spectral governance ruleset.


  DramaCanvas'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: DramaCanvas Plans Pricing
  plan_count: 7
  slug: dramacanva-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: DramaCanvas Rate Limits
  slug: dramacanva-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: DramaCanvas API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 7
    warn: 2
  slug: dramacanva-com-rules
scopes:
- name: DramaCanvas Scopes
  scope_count: 12
  slug: dramacanva-com-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.0
      facet: regulatory
      mean: 17.9
      score: 37.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DramaCanvas Authentication
  slug: dramacanva-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DramaCanvas Domain Security
  slug: dramacanva-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DramaCanvas Vulnerability Disclosure
  slug: dramacanva-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dramacanva-generate-media
  slug: dramacanva-com-generate-media
  url: https://artifacts.apis.io/dramacanva-com/skills/dramacanva-com-generate-media.md
slug: dramacanva-com
tags:
- Company
- AI Video Generation
- Filmmaking
- Generative AI
- MCP
- Storyboards
- Creative Tools
website: https://dramacanva.com/
---
