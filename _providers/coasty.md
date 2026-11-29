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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 47
  human_in_the_loop: 5
  name: Coasty Agentic Access
  operation_count: 81
  slug: coasty-agentic-access
  summary_line: 81 operations · 47 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://coasty.ai
  baseurl_source: spec
  description: API key management and usage reporting.
  name: Coasty Keys API
  slug: coasty-keys-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  conformant_ops: 1
  description: Provision and control managed VMs.
  name: Coasty Machines API
  slug: coasty-machines-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  conformant_ops: 1
  description: Stateless CUA action prediction and grounding.
  name: Coasty Predict API
  slug: coasty-predict-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  description: Autonomous task runs — the agent drives a task to completion on a machine.
  name: Coasty Runs API
  slug: coasty-runs-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  conformant_ops: 1
  description: Cron and one-shot scheduled CUA jobs.
  name: Coasty Schedules API
  slug: coasty-schedules-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  description: Stateful CUA sessions with persistent trajectory.
  name: Coasty Sessions API
  slug: coasty-sessions-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  conformant_ops: 1
  description: Webhook and chain triggers for schedules.
  name: Coasty Triggers API
  slug: coasty-triggers-api
- baseURL: https://coasty.ai
  baseurl_source: spec
  description: Versioned, branching multi-step automations (DSL) and their runs.
  name: Coasty Workflows API
  slug: coasty-workflows-api
artifact_total: 39
asyncapis:
- description: ''
  name: Coasty Webhooks
  slug: coasty-webhooks
collections:
- collection_type: postman
  name: Coasty Public keys API
  slug: postman-coasty-keys-api
- collection_type: postman
  name: Coasty Public keys machines API
  slug: postman-coasty-machines-api
- collection_type: postman
  name: Coasty Public keys predict API
  slug: postman-coasty-predict-api
- collection_type: postman
  name: Coasty Public keys runs API
  slug: postman-coasty-runs-api
- collection_type: postman
  name: Coasty Public keys schedules API
  slug: postman-coasty-schedules-api
- collection_type: postman
  name: Coasty Public keys sessions API
  slug: postman-coasty-sessions-api
- collection_type: postman
  name: Coasty Public keys triggers API
  slug: postman-coasty-triggers-api
- collection_type: postman
  name: Coasty Public keys workflows API
  slug: postman-coasty-workflows-api
- collection_type: open
  name: Coasty Public keys API
  slug: open-coasty-keys-api
- collection_type: open
  name: Coasty Public keys machines API
  slug: open-coasty-machines-api
- collection_type: open
  name: Coasty Public keys predict API
  slug: open-coasty-predict-api
- collection_type: open
  name: Coasty Public keys runs API
  slug: open-coasty-runs-api
- collection_type: open
  name: Coasty Public keys schedules API
  slug: open-coasty-schedules-api
- collection_type: open
  name: Coasty Public keys sessions API
  slug: open-coasty-sessions-api
- collection_type: open
  name: Coasty Public keys triggers API
  slug: open-coasty-triggers-api
- collection_type: open
  name: Coasty Public keys workflows API
  slug: open-coasty-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/coasty/capabilities/coasty-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/coasty-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coasty/overview
- group: auth
  href: https://artifacts.apis.io/coasty/security/coasty-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coasty-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://coasty.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/coasty/security/coasty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coasty-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coasty/agentic-access/coasty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coasty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coasty/authentication/coasty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coasty-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coasty.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coasty.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://coasty.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://coasty.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://coasty.ai/guide?tab=api
- group: company
  title: ''
  type: Blog
  url: https://coasty.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://coasty.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://coasty.ai/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coasty.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coasty.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:founders@coasty.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coasty-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coasty.ai
- group: other
  href: https://artifacts.apis.io/coasty/overlays/coasty-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coasty-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coasty/llms/coasty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coasty-llms.txt
- group: agent
  href: https://artifacts.apis.io/coasty/well-known/coasty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coasty-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coasty/well-known/coasty-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coasty-security.txt
- group: agent
  href: https://artifacts.apis.io/coasty/mcp/coasty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coasty-mcp.yml
- group: build
  href: https://artifacts.apis.io/coasty/packages/coasty-packages.yml
  title: ''
  type: Packages
  url: packages/coasty-packages.yml
- group: design
  href: https://artifacts.apis.io/coasty/conventions/coasty-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coasty-conventions.yml
- group: design
  href: https://artifacts.apis.io/coasty/conventions/coasty-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coasty-conventions.yml
- group: design
  href: https://artifacts.apis.io/coasty/errors/coasty-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coasty-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coasty/conformance/coasty-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coasty-conformance.yml
- group: design
  href: https://artifacts.apis.io/coasty/lifecycle/coasty-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coasty-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/coasty/lifecycle/coasty-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coasty-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/coasty/sandbox/coasty-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coasty-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coasty/data-model/coasty-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coasty-data-model.yml
- group: design
  href: https://artifacts.apis.io/coasty/asyncapi/coasty-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coasty-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/coasty/plans/coasty-plans.yml
  title: ''
  type: Plans
  url: plans/coasty-plans.yml
- group: operate
  href: https://artifacts.apis.io/coasty/rate-limits/coasty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coasty-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/coasty/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coasty/terms/coasty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coasty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coasty/privacy/coasty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coasty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coasty/eligibility/coasty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coasty-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coasty/ai-preferences/coasty-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coasty-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coasty/data-license/coasty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coasty-data-license.yml
created: '2026-07-17'
description: 'Coasty is a computer-use AI agent platform (Y Combinator S26) that operates a full desktop, browser, and terminal like a human — reading the screen with vision, clicking, typing, filling forms, running commands, and verifying its own work across sandboxed virtual machines. It exposes a public REST API at coasty.ai/v1 with a published OpenAPI 3.1 spec (72 operations), a first-party MCP server (npx @coasty/mcp, 26 tools), free sandbox keys, HMAC-SHA256 webhook triggers, an Idempotency-Key contract, per-credit metered billing, and 1,000+ OAuth app integrations via Composio. Core API surfaces are Predict, Sessions, Ground, Parse, Machines, Schedules, Runs, and Workflows. Founded 2025-2026 by Prateek Jannu and Nitish Kovuru; #1 on the OSWorld benchmark among production computer-use agents.'
finops:
- has_sources: true
  method: derived
  name: Coasty Finops
  primary_unit: managed step
  service_category: ''
  slug: coasty-finops
  template: false
image: https://coasty.ai/icon-512.svg
layout: provider
mcp_servers:
- description: First-party MCP server (npx -y @coasty/mcp; remote https://api.coasty.ai/mcp) exposing 26 computer-use tools across predict, machines, schedules, account, and discovery groups.
  name: Coasty Computer-Use MCP Server
  slug: coasty-mcp
modified: '2026-07-18'
name: Coasty
nav: Providers
network: true
overview: 'Coasty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Keys API, Machines API, Predict API, and 5 more. Tagged areas include Company, Computer Use, AI Agents, Automation, and RPA.


  The Coasty catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coasty''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Coasty Plans
  plan_count: 3
  slug: coasty-plans
- name: Coasty Price Estimates
  plan_count: 0
  slug: coasty-price-estimates
random_paper: 9
rate_limits:
- limit_count: 2
  name: Coasty Rate Limits
  slug: coasty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Coasty API Rules
  rule_count: 75
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 13
  slug: coasty-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.83
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 68.9
    developer_ergonomics: 55.4
    discoverability: 64.3
    operational_transparency: 50.0
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/coasty/coasty-2026-07-25T205838.png
security:
- kind: authentication
  name: Coasty Authentication
  slug: coasty-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Coasty Domain Security
  slug: coasty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coasty Vulnerability Disclosure
  slug: coasty-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Predict UI actions from a screenshot
  slug: coasty-predict-ui-actions
- name: Provision and control a machine
  slug: coasty-provision-and-control-machine
- name: Run an autonomous computer-use task
  slug: coasty-run-autonomous-task
- name: Schedule recurring automation
  slug: coasty-schedule-automation
slug: coasty
tags:
- Company
- Computer Use
- AI Agents
- Automation
- RPA
- Desktop Automation
- Browser Automation
- MCP
- Virtual Machines
- Developer Tools
website: https://coasty.ai
---
