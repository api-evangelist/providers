---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: YouGame Agentic Access
  operation_count: 15
  slug: yougame-co-agentic-access
  summary_line: 15 operations · 12 acting
api_count: 1
apis:
- baseURL: https://yougame.co
  baseurl_source: declared
  description: The Agent API from YouGame, for agent.
  name: YouGame Agent API
  slug: yougame-co-agent-api
- baseURL: https://yougame.co
  baseurl_source: declared
  description: The Check Build API from YouGame, for check build.
  name: YouGame Check Build API
  slug: yougame-co-check-build-api
- baseURL: https://yougame.co
  baseurl_source: declared
  description: The Publish.md API from YouGame, for publish.md.
  name: YouGame Publish.md API
  slug: yougame-co-publish-md-api
- baseURL: https://yougame.co
  baseurl_source: declared
  description: The Sdk.md API from YouGame, for sdk.md.
  name: YouGame Sdk.md API
  slug: yougame-co-sdk-md-api
- baseURL: https://yougame.co
  baseurl_source: declared
  description: The Upload API from YouGame, for upload.
  name: YouGame Upload API
  slug: yougame-co-upload-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/yougame-co/capabilities/yougame-co-capability-edges.yml
  title: YouGame Business Capability Map
  type: CapabilityMap
  url: capabilities/yougame-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yougame-co/agentic-access/yougame-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yougame-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yougame-co/rules/yougame-co-rules.yml
  title: ''
  type: Spectral
  url: rules/yougame-co-rules.yml
- group: agent
  href: https://artifacts.apis.io/yougame-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yougame-co/errors/yougame-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yougame-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yougame-co/conformance/yougame-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yougame-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yougame-co/llms/yougame-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yougame-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/yougame-co/mcp/yougame-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yougame-co-mcp.yml
- group: auth
  href: https://artifacts.apis.io/yougame-co/well-known/yougame-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yougame-co-security.txt
- group: auth
  href: https://artifacts.apis.io/yougame-co/well-known/yougame-co-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yougame-co-api-security.txt
- group: agent
  href: https://artifacts.apis.io/yougame-co/well-known/yougame-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yougame-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/yougame-co/hosts/yougame-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yougame-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/yougame-co/vendors/yougame-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yougame-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yougame.co/terms
- group: operate
  title: ''
  type: Support
  url: https://yougame.co/help
- group: auth
  title: ''
  type: Security
  url: https://yougame.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yougame.co/privacy
- group: start
  title: ''
  type: Login
  url: https://yougame.co/login
- group: auth
  href: https://artifacts.apis.io/yougame-co/authentication/yougame-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yougame-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yougame-co/security/yougame-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yougame-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yougame-co/security/yougame-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yougame-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yougame.co/
created: '2026-11-28'
description: YouGame is an online platform operated by Fluo Inc. that allows users to play, upload, and share browser-based games. The service hosts a variety of community‑created mods and games, offering features such as live multiplayer, friend lists, and game‑hosting for creators. It emphasizes a sandboxed environment, user‑generated content, and a social experience for gamers worldwide. YouGame is not affiliated with any major game publishers and provides tools for developers to publish their games directly on the web.
image: https://yougame.co/opengraph-image?ab8d72c00c7c6939
layout: provider
mcp_servers:
- description: Remote MCP server at yougame.co.
  name: YouGame MCP Server
  slug: yougame-co-mcp-yml
modified: '2026-11-28'
name: YouGame
nav: Providers
network: true
overview: 'YouGame publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Check Build API, Publish.md API, and 2 more. Tagged areas include Company, Gaming, Browser Games, Community, and User Generated Content.


  The YouGame catalog on APIs.io includes 1 Spectral governance ruleset.


  YouGame''s developer surface includes support, authentication, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: YouGame API Rules
  rule_count: 45
  severity_counts:
    error: 35
    hint: 0
    info: 7
    warn: 3
  slug: yougame-co-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 18.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: YouGame Authentication
  slug: yougame-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: YouGame Domain Security
  slug: yougame-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: YouGame Vulnerability Disclosure
  slug: yougame-co-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: upload
  slug: yougame-co-upload
  url: https://artifacts.apis.io/yougame-co/skills/yougame-co-upload.md
slug: yougame-co
tags:
- Company
- Gaming
- Browser Games
- Community
- User Generated Content
website: https://yougame.co/
---
