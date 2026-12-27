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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 1
  name: foundplay-io Agentic Access
  operation_count: 130
  slug: foundplay-io-agentic-access
  summary_line: 130 operations · 89 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://foundplay.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Games API from foundplay-io — 1 operation(s) for games.
  name: foundplay-io Games API
  slug: foundplay-io-games-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/foundplay-io/capabilities/foundplay-io-capability-edges.yml
  title: foundplay-io Business Capability Map
  type: CapabilityMap
  url: capabilities/foundplay-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/foundplay-io/agentic-access/foundplay-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foundplay-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foundplay-io/rules/foundplay-io-rules.yml
  title: ''
  type: Spectral
  url: rules/foundplay-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/foundplay-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foundplay-io/conformance/foundplay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foundplay-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foundplay-io/llms/foundplay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundplay-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/foundplay-io/mcp/foundplay-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foundplay-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/foundplay-io/hosts/foundplay-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundplay-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundplay-io/vendors/foundplay-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundplay-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundplay.io/terms
- group: start
  title: ''
  type: Sandbox
  url: https://foundplay.io/tags/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundplay.io/privacy
- group: start
  title: ''
  type: Login
  url: https://foundplay.io/signin
- group: auth
  href: https://artifacts.apis.io/foundplay-io/security/foundplay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundplay-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foundplay.io/
- group: company
  title: ''
  type: Blog
  url: https://foundplay.io/drops/feed.xml
- group: commercial
  href: https://artifacts.apis.io/foundplay-io/terms/foundplay-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/foundplay-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/foundplay-io/privacy/foundplay-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foundplay-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/foundplay-io/eligibility/foundplay-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/foundplay-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/foundplay-io/ai-preferences/foundplay-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/foundplay-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/foundplay-io/data-license/foundplay-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/foundplay-io-data-license.yml
created: '2026-10-30'
description: Foundplay is a platform that aggregates free browser games, including indie and AI‑generated titles. It offers a catalog of over 2,300 games that can be played directly in the browser without downloads. New games are added twice daily, and the site provides an RSS feed for drops. The service is accessible via web at foundplay.io.
image: https://foundplay.io/opengraph-image.jpg?v=2
json_schemas:
- name: RollAttackRequest
  property_count: 5
  slug: foundplay-io-roll-attack-request
- name: RollDamageRequest
  property_count: 4
  slug: foundplay-io-roll-damage-request
- name: RollSkillRequest
  property_count: 5
  slug: foundplay-io-roll-skill-request
- name: SendChatMessageRequest
  property_count: 6
  slug: foundplay-io-send-chat-message-request
- name: UpdateMacroRequest
  property_count: 7
  slug: foundplay-io-update-macro-request
- name: UpdateSceneRequest
  property_count: 15
  slug: foundplay-io-update-scene-request
jsonld:
- class_count: 120
  name: Foundplay Io Context
  property_count: 169
  slug: foundplay-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at foundplay.io.
  name: foundplay-io MCP Server
  slug: foundplay-io-mcp-yml
modified: '2026-10-30'
name: foundplay-io
nav: Providers
network: true
overview: 'foundplay-io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Games API. Tagged areas include Games, Browser, Indie, AI-generated, and Free.


  The foundplay-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  foundplay-io''s developer surface includes sandbox, engineering blog, and 19 more developer resources.'
plans:
- name: foundplay-io Plans Pricing
  plan_count: 0
  slug: foundplay-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: foundplay-io Rate Limits
  slug: foundplay-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: foundplay-io API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: foundplay-io-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/foundplay-io/foundplay-io-2026-11-03T132308.png
security:
- kind: authentication
  name: foundplay-io Authentication
  slug: foundplay-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: foundplay-io Domain Security
  slug: foundplay-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: foundplay-io-create-and-broadcast-journal
  slug: foundplay-io-create-and-broadcast-journal
  url: https://artifacts.apis.io/foundplay-io/skills/foundplay-io-create-and-broadcast-journal.md
- name: foundplay-io-create-combat-with-combatants
  slug: foundplay-io-create-combat-with-combatants
  url: https://artifacts.apis.io/foundplay-io/skills/foundplay-io-create-combat-with-combatants.md
- name: search-games
  slug: foundplay-io-search-games
  url: https://artifacts.apis.io/foundplay-io/skills/foundplay-io-search-games.md
- name: foundplay-io-send-chat-message
  slug: foundplay-io-send-chat-message
  url: https://artifacts.apis.io/foundplay-io/skills/foundplay-io-send-chat-message.md
slug: foundplay-io
tags:
- Games
- Browser
- Indie
- AI-generated
- Free
website: https://foundplay.io/
---
