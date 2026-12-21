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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: IFTTT Agentic Access
  operation_count: 3
  slug: ifttt-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Public HTTP API for triggering IFTTT Applets from any device or service by sending GET or POST requests to a per-user trigger URL. Supports up to three positional values per call or arbitrary JSON pay
  name: IFTTT Maker Webhooks API
  slug: webhooks-api
- baseURL: https://maker.ifttt.com
  baseurl_source: declared
  description: The Trigger API from IFTTT — 2 operation(s) for trigger.
  name: IFTTT Trigger API
  phrasing_intents:
  - id: triggerEvent
    intent: Trigger a webhook event
    question: How do I fire a webhook event from IFTTT Maker?
  - id: triggerEventWithValues
    intent: Trigger a Webhooks event with values
    question: How do I trigger a Webhooks event from my own app?
  - id: triggerEventWithJson
    intent: Trigger a webhook event with a JSON payload
    question: Can I send a full JSON object to trigger a webhook event?
  phrasing_ops: 3
  slug: ifttt-trigger-api
artifact_total: 8
collections:
- collection_type: open
  name: IFTTT Webhooks (Maker) Trigger API
  slug: open-ifttt-trigger-api
- collection_type: open
  name: IFTTT Webhooks (Maker) API
  slug: open-ifttt
common:
- group: company
  title: ''
  type: Blog
  url: https://ifttt.com/explore/stories
- group: company
  title: ''
  type: BlogRSS
  url: https://ifttt.com/stories.rss
- group: agent
  href: https://artifacts.apis.io/ifttt/agentic-access/ifttt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ifttt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ifttt/security/ifttt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifttt-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ifttt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ifttt
- group: company
  title: ''
  type: Website
  url: https://ifttt.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.ifttt.com/hc/en-us/articles/115010230347-Webhooks-service-FAQ
- group: commercial
  title: ''
  type: Pricing
  url: https://ifttt.com/plans
- group: start
  title: ''
  type: Signup
  url: https://ifttt.com/join
- group: other
  title: ''
  type: Developer Platform
  url: https://platform.ifttt.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ifttt/ifttt-plugins
coverage:
  checked: '2026-12-20'
  detail: Provider documentation lists API endpoints but no machine‑readable OpenAPI spec was found on its own domains.
  evidence:
  - status: 200
    url: https://ifttt.ai/docs/api_reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: IFTTT (If This Then That) is a consumer and prosumer automation platform that connects more than 750 apps, devices, and services through conditional Applets that chain triggers to actions. The IFTTT Maker Webhooks service exposes a public HTTP API that lets developers fire triggers and execute Applets from any internet-connected device using a personal Webhooks key for authentication, with both form-encoded and JSON payload variants supported.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ifttt.png
layout: provider
mcp_servers:
- description: Remote MCP server at ifttt.com over HTTP.
  name: IFTTT MCP Server
  slug: ifttt
modified: '2026-10-06'
name: IFTTT
nav: Providers
network: true
overview: 'IFTTT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Trigger API, and 1 more. Tagged areas include Automation, Webhook, iPaaS, No-Code, and Smart Home.


  The IFTTT catalog on APIs.io includes 1 Spectral governance ruleset.


  IFTTT''s developer surface includes engineering blog, documentation, pricing, signup flow, and 8 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: IFTTT API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: ifttt-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ifttt/ifttt-2026-06-20T183215.png
security:
- kind: domain-security
  name: IFTTT Domain Security
  slug: ifttt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ifttt
tags:
- Automation
- Webhook
- iPaaS
- No-Code
- Smart Home
- IoT
- Workflow Automation
website: https://ifttt.com
---
