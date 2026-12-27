---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
api_count: 5
apis:
- description: Remote MCP server that finds recent public posts where someone asks for a product like yours or complains about a rival, on Hacker News, Bluesky and Lemmy, and reads the results of a paid daily watch.
  name: Find Buyers MCP
  slug: find-buyers
- description: Remote MCP server that returns direct MP3 links for CC0 video sound effects in one matching style and builds a ready ffmpeg command that places them at exact times in a short video. No key.
  name: Video Sound Effects MCP
  slug: video-sound-effects
- description: Remote MCP server that returns one matching set of CC0 sound effects for a game and searches the sound library by keyword. No key.
  name: Game Sound Effects MCP
  slug: game-sound-effects
- description: Remote MCP server that returns textured CC0 glTF/GLB 3D models for every object a scene needs and searches the model library by name. No key.
  name: Real 3D Models MCP
  slug: real-3d-models
- description: Remote MCP server that checks a live remote MCP server, connector or ChatGPT app and reports why AI agents may not find, choose or use it; a paid report key unlocks the full report and a one-tool resu
  name: MCP Server Check (Agent check) MCP
  slug: mcp-server-check
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/anvolworks-com/plans/anvolworks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anvolworks-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/anvolworks-com/authentication/anvolworks-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anvolworks-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/anvolworks-com/conformance/anvolworks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anvolworks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anvolworks-com/llms/anvolworks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anvolworks-com-llms.txt
- group: other
  href: https://artifacts.apis.io/anvolworks-com/hosts/anvolworks-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/anvolworks-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/anvolworks-com/integrations/anvolworks-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/anvolworks-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anvolworks-com/vendors/anvolworks-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/anvolworks-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/anvolworks-com/packages/anvolworks-com-packages.yml
  title: ''
  type: SDKs
  url: packages/anvolworks-com-packages.yml
- group: build
  href: https://artifacts.apis.io/anvolworks-com/packages/anvolworks-com-packages.yml
  title: ''
  type: Packages
  url: packages/anvolworks-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/anvolworks-com/security/anvolworks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anvolworks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anvolworks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://anvolworks.com/guides/remotion-sound-effects
- group: operate
  title: ''
  type: Support
  url: https://anvolworks.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anvolworks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anvolworks.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChrisWu132
- group: commercial
  title: ''
  type: Pricing
  url: https://anvolworks.com/find/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://anvolworks.com/find/privacy
created: '2026-12-24'
description: Anvol Works (anvolworks.com) is a set of free, agent-first tools run by Anvol, Inc., each served as a keyless remote MCP server over streamable HTTP. Find Buyers finds public posts on Hacker News, Bluesky and Lemmy where people ask for a product like yours or complain about a rival, with the quote, date and link; a paid daily watch checks every day for 30 days. Sibling servers return CC0 sound effects for videos and games, CC0 glTF 3D models, and a check of why AI agents do or do not use a given MCP server. A video-sound-effects npm CLI and installable agent skills are also published.
image: https://anvolworks.com/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at anvolworks.com; 2 tools listed.
  name: Anvol Works MCP Server
  slug: find-buyers
- description: ''
  name: Anvol Works MCP Server
  slug: anvolworks-com-video-sound-effects-tools-list-json
- description: ''
  name: MCP endpoint (provider-hosted)
  slug: mcp-endpoint-provider-hosted
- description: ''
  name: Anvol Works MCP Server
  slug: anvolworks-com-game-sound-effects-tools-list-json
- description: ''
  name: MCP endpoint (provider-hosted)
  slug: mcp-endpoint-provider-hosted-2
- description: ''
  name: Anvol Works MCP Server
  slug: anvolworks-com-real-3d-models-tools-list-json
- description: ''
  name: MCP endpoint (provider-hosted)
  slug: mcp-endpoint-provider-hosted-3
- description: ''
  name: Anvol Works MCP Server
  slug: anvolworks-com-mcp-server-check-tools-list-json
- description: ''
  name: MCP endpoint (provider-hosted)
  slug: mcp-endpoint-provider-hosted-4
modified: '2026-12-24'
name: Anvol Works
nav: Providers
network: true
overview: 'Anvol Works is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Social Listening, Lead Generation, and Sound Effects.


  Anvol Works'' developer surface includes authentication, documentation, support, pricing, and 14 more developer resources.'
plans:
- name: Anvol Works Plans Pricing
  plan_count: 2
  slug: anvolworks-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Anvol Works Rate Limits
  slug: anvolworks-com-rate-limits
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 25.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 80.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Anvol Works Authentication
  slug: anvolworks-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Anvol Works Domain Security
  slug: anvolworks-com-domain-security
  summary_line: TLSv1.3
slug: anvolworks-com
tags:
- Company
- MCP
- Social Listening
- Lead Generation
- Sound Effects
- 3D Models
- AI Agents
- Developer Tools
website: https://anvolworks.com/
---
