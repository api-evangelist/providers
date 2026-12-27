---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 44.0
  scored_at: '2026-12-26'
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
artifact_total: 11
collections:
- collection_type: open
  name: IFTTT Webhooks (Maker) Trigger API
  slug: open-ifttt-trigger-api
- collection_type: open
  name: IFTTT Webhooks (Maker) API
  slug: open-ifttt
common:
- group: commercial
  href: https://artifacts.apis.io/ifttt/plans/ifttt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ifttt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ifttt/rules/ifttt-rules.yml
  title: ''
  type: Spectral
  url: rules/ifttt-rules.yml
- group: design
  href: https://artifacts.apis.io/ifttt/vocabulary/ifttt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ifttt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ifttt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ifttt/authentication/ifttt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ifttt-authentication.yml
- group: design
  href: https://artifacts.apis.io/ifttt/conformance/ifttt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ifttt-conformance.yml
- group: other
  href: https://artifacts.apis.io/ifttt/overlays/ifttt-trigger-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ifttt-trigger-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ifttt/llms/ifttt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifttt-llms.txt
- group: agent
  href: https://artifacts.apis.io/ifttt/mcp/ifttt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ifttt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ifttt/well-known/ifttt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifttt-well-known.yml
- group: other
  href: https://artifacts.apis.io/ifttt/hosts/ifttt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ifttt-hosts.yml
- group: build
  href: https://artifacts.apis.io/ifttt/integrations/ifttt-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ifttt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ifttt/vendors/ifttt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ifttt-vendors.yml
- group: build
  href: https://artifacts.apis.io/ifttt/packages/ifttt-packages.yml
  title: ''
  type: SDKs
  url: packages/ifttt-packages.yml
- group: build
  href: https://artifacts.apis.io/ifttt/packages/ifttt-packages.yml
  title: ''
  type: Packages
  url: packages/ifttt-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ifttt.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.ifttt.ai/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ifttt.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ifttt.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://ifttt.ai/tis_smart_home/actions/media
- group: start
  title: ''
  type: Login
  url: https://ifttt.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ifttt.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://ifttt.com/docs/getting_started_connect
- group: docs
  title: ''
  type: APIReference
  url: https://openapi-generator.tech/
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
description: IFTTT (If This Then That) is a leading automation platform that enables users to connect a vast ecosystem of apps, devices, and services through simple conditional applets. By linking triggers to actions, it empowers both consumers and prosumers to create automated workflows without writing code. The service offers a public Maker Webhooks API allowing developers to programmatically fire triggers and execute applets from any internet‑connected device, using a personal Webhooks key embedded in the request URL. This API supports both form‑encoded and JSON payloads, providing flexible integration options for a wide range of applications and IoT scenarios.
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


  IFTTT''s developer surface includes authentication, support, getting-started guide, API reference, engineering blog, documentation, pricing, and 29 more developer resources.'
plans:
- name: IFTTT Plans Pricing
  plan_count: 4
  slug: ifttt-plans-pricing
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
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 22.4
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 46.7
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 19.0
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ifttt/ifttt-2026-06-20T183215.png
security:
- kind: authentication
  name: IFTTT Authentication
  slug: ifttt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IFTTT Domain Security
  slug: ifttt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ifttt-trigger-event
  slug: ifttt-trigger-event
  url: https://artifacts.apis.io/ifttt/skills/ifttt-trigger-event.md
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
