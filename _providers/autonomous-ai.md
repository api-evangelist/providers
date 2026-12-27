---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 32.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: http://{device-ip}/api/hardware
  baseurl_source: declared
  description: 'The hardware abstraction layer of the Autonomous Intern 2 device: a FastAPI app on the device that drives text-to-speech, speech-to-text, microphone, speaker, LED, scene and audio surfaces. It is reac'
  name: Autonomous Intern 2 HAL API
  slug: intern-2-hal-api
- description: 'Harness runs coding agents such as Claude Code and Codex in terminal sessions on the person''s own computers. Agents drive it through the harness CLI (every command offers --json) or through its local '
  name: Autonomous Harness
  slug: harness
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/autonomous-ai/integrations/autonomous-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autonomous-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/autonomous-ai/rate-limits/autonomous-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autonomous-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autonomous-ai/plans/autonomous-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autonomous-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/rules/autonomous-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/autonomous-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/json-ld/autonomous-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autonomous-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/autonomous-ai/vocabulary/autonomous-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autonomous-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autonomous-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/data-model/autonomous-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autonomous-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/autonomous-ai/cli/autonomous-ai-cli.yml
  title: ''
  type: CLI
  url: cli/autonomous-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/conventions/autonomous-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autonomous-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autonomous-ai/authentication/autonomous-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autonomous-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/lifecycle/autonomous-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autonomous-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/errors/autonomous-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/autonomous-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/autonomous-ai/conformance/autonomous-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autonomous-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autonomous-ai/llms/autonomous-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autonomous-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/autonomous-ai/llms/autonomous-ai-harness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autonomous-ai-harness-llms.txt
- group: build
  href: https://artifacts.apis.io/autonomous-ai/mcp/autonomous-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autonomous-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autonomous-ai/mcp/autonomous-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autonomous-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autonomous-ai/well-known/autonomous-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autonomous-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/autonomous-ai/hosts/autonomous-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autonomous-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/autonomous-ai/vendors/autonomous-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autonomous-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/autonomous-ai/packages/autonomous-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/autonomous-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/autonomous-ai/packages/autonomous-ai-packages.yml
  title: ''
  type: Packages
  url: packages/autonomous-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.autonomous.ai/intern/setup-intern/quick-start
- group: company
  title: ''
  type: Website
  url: https://www.autonomous.ai/
- group: auth
  href: https://artifacts.apis.io/autonomous-ai/security/autonomous-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonomous-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.autonomous.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autonomous-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autonomous.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autonomous.ai/ourblog/terms-conditions-for-sale-products
- group: operate
  title: ''
  type: Support
  url: https://docs.autonomous.ai/intern-2/support
- group: company
  title: ''
  type: Blog
  url: https://www.autonomous.ai/ourblog
created: '2026-12-09'
description: 'Autonomous (autonomous.ai) is an AI hardware company, founded in 2015, that builds standing desks, ergonomic chairs, backyard office pods, on-premises AI computers and AI devices such as the Autonomous Lamp, Intern 2 and Harness, with hardware designs published open source on GitHub. Its developer surface is device- and machine-local: the Intern 2 exposes a FastAPI hardware abstraction layer (HAL) and an admin-gated os-server HTTP API on the device itself, and Harness ships a CLI and a local stdio MCP server for running and supervising coding agents. Listed in the 500 Global portfolio under the name Shortcut.'
image: https://cdn.autonomous.ai/production/ecm/260805/metadata.webp
json_schemas:
- name: GetAudioVolumeResponse
  property_count: 2
  slug: autonomous-ai-get-audio-volume-response
- name: PostEmotionRequest
  property_count: 2
  slug: autonomous-ai-post-emotion-request
- name: PostLedEffectRequest
  property_count: 3
  slug: autonomous-ai-post-led-effect-request
- name: PostLedPaintRequest
  property_count: 2
  slug: autonomous-ai-post-led-paint-request
- name: PostLedStatusRequest
  property_count: 1
  slug: autonomous-ai-post-led-status-request
- name: PostVoiceSpeakQueueRequest
  property_count: 5
  slug: autonomous-ai-post-voice-speak-queue-request
jsonld:
- class_count: 14
  name: Autonomous Ai Context
  property_count: 19
  slug: autonomous-ai-context
layout: provider
mcp_servers:
- description: MCP server; 10 tools listed.
  name: Autonomous Harness MCP server
  slug: autonomous-harness-mcp-server
modified: '2026-12-09'
name: Autonomous
nav: Providers
network: true
overview: 'Autonomous is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Intern 2 HAL API, and 1 more. Tagged areas include Company, Hardware, AI Devices, Agents, and MCP.


  The Autonomous catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Autonomous'' developer surface includes CLI, authentication, getting-started guide, documentation, support, engineering blog, and 26 more developer resources.'
plans:
- name: Autonomous Plans Pricing
  plan_count: 5
  slug: autonomous-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Autonomous Rate Limits
  slug: autonomous-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Autonomous API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: autonomous-ai-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 40.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 62.8
    discoverability: 71.7
    operational_transparency: 23.8
  previous_composite: 41.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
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
  name: Autonomous Authentication
  slug: autonomous-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Autonomous Domain Security
  slug: autonomous-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: harness
  slug: autonomous-ai-harness
  url: https://artifacts.apis.io/autonomous-ai/skills/autonomous-ai-harness.md
slug: autonomous-ai
tags:
- Company
- Hardware
- AI Devices
- Agents
- MCP
- IoT
- Open Source Hardware
website: https://www.autonomous.ai/
---
