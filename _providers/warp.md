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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Warp Agentic Access
  operation_count: 28
  slug: warp-agentic-access
  summary_line: 28 operations · 12 acting
api_count: 1
apis:
- description: The Enterprise Analytics API provides team usage metrics and administrative insights for Enterprise plan customers. It enables organizations to track agent usage, monitor spend, and audit team activit
  name: Warp Enterprise Analytics API
  slug: enterprise-analytics-api
- description: The Oz CLI is a command-line interface for interacting with the Warp Oz agent platform. It allows developers to trigger cloud agent runs, manage environments, and authenticate headlessly using API key
  name: Warp Oz CLI
  slug: oz-cli
- baseURL: https://app.warp.dev/api/v1
  baseurl_source: declared
  description: Operations for running and managing cloud agents
  name: Warp Agent API
  phrasing_intents:
  - id: listAgents
    intent: List available agents
    question: Which agents (skills) can I use to run tasks?
  - id: listConnectedSelfHostedWorkers
    intent: List connected self-hosted workers
    question: Which self-hosted workers are currently connected to my team?
  - id: getRunTranscript
    intent: Download a run's transcript
    question: How do I download the conversation transcript for an agent run?
  - id: runAgent
    intent: Run an agent task
    question: How do I spawn a cloud agent to execute a prompt?
  - id: createRun
    intent: Run a cloud agent
    question: Can I start a cloud agent run with a prompt and config?
  - id: listRuns
    intent: List agent runs
    question: What agent runs have I run recently?
  - id: getRun
    intent: Get an agent run's details
    question: What prompt, session link and config did a specific agent run use?
  - id: getRunTimeline
    intent: Get an agent run's timeline
    question: When did each setup and lifecycle event happen for a run?
  phrasing_ops: 20
  slug: warp-agent-api
- baseURL: https://app.warp.dev/api/v1
  baseurl_source: declared
  description: The harness-support API from Warp — 1 operation(s) for harness-support.
  name: Warp Harness Support API
  phrasing_intents:
  - id: getTranscriptDownload
    intent: Download a harness transcript
    question: How do I download the raw conversation transcript from a non-Oz harness?
  phrasing_ops: 1
  slug: warp-harness-support-api
- baseURL: https://app.warp.dev/api/v1
  baseurl_source: declared
  description: Operations for creating and managing scheduled agents
  name: Warp Schedules API
  phrasing_intents:
  - id: createScheduledAgent
    intent: Schedule an agent to run on a cron schedule
    question: How do I get an agent to run automatically on a schedule?
  - id: listScheduledAgents
    intent: List scheduled agents
    question: Which Oz agents are scheduled to run automatically?
  - id: getScheduledAgent
    intent: Get a scheduled agent's details
    question: When is a particular scheduled agent's next run?
  - id: updateScheduledAgent
    intent: Update a scheduled agent
    question: Can I change the cron schedule of an agent I already scheduled?
  - id: deleteScheduledAgent
    intent: Delete a scheduled agent
    question: How do I stop an agent from running on a schedule for good?
  - id: pauseScheduledAgent
    intent: Pause a scheduled agent
    question: Can I stop an agent from running on its schedule without deleting it?
  - id: resumeScheduledAgent
    intent: Resume a paused scheduled agent
    question: How do I get a paused agent back on its schedule?
  phrasing_ops: 7
  slug: warp-schedules-api
artifact_total: 27
collections:
- collection_type: postman
  name: Oz agent API
  slug: postman-warp-agent-api
- collection_type: postman
  name: Oz agent harness-support API
  slug: postman-warp-harness-support-api
- collection_type: postman
  name: Oz agent schedules API
  slug: postman-warp-schedules-api
- collection_type: open
  name: Oz agent API
  slug: open-warp-agent-api
- collection_type: open
  name: Oz agent harness-support API
  slug: open-warp-harness-support-api
- collection_type: open
  name: Oz agent schedules API
  slug: open-warp-schedules-api
common:
- group: other
  href: https://artifacts.apis.io/warp/capabilities/warp-capability-edges.yml
  title: Warp Business Capability Map
  type: CapabilityMap
  url: capabilities/warp-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/warp/overview
- group: agent
  href: https://artifacts.apis.io/warp/agentic-access/warp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/warp/security/warp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/warp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/warp/security/warp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/warp/authentication/warp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warp-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.warp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.warp.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/warpdotdev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warpdotdev
- group: other
  title: ''
  type: X
  url: https://x.com/warpdotdev
- group: company
  title: ''
  type: Blog
  url: https://www.warp.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.warp.dev/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.warp.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.warp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.warp.dev/agent-platform/capabilities/mcp/
- group: commercial
  href: https://artifacts.apis.io/warp/plans/warp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/warp/rate-limits/warp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warp/finops/warp-finops.yml
  title: ''
  type: FinOps
  url: finops/warp-finops.yml
- group: design
  href: https://artifacts.apis.io/warp/vocabulary/warp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/warp/json-ld/warp-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/warp-context.jsonld
- group: other
  href: https://artifacts.apis.io/warp/compliance/warp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/warp-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/oz-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/common-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/figma-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/warp-factories-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/oz-agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/recruiting-sourcing-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/client-release-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/poc-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/claude-code-warp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/oz-agent-action
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/codex-warp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/competitive-intelligence-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/oz_workspace_agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/social-monitoring-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/cro-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/go-to-market-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/account-status-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/fraud-detection-agent-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/warp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpdotdev/oz-for-oss
created: '2026-06-12'
description: Warp is an open-source, Rust-based, GPU-accelerated agentic development environment built on top of a modern terminal. It combines a high-performance terminal with AI-powered cloud agents (the Oz platform) to help developers build, test, deploy, and debug code autonomously. The Oz API lets external systems trigger and monitor cloud agent runs over HTTP, making it suitable for CI pipelines, backend services, and internal tooling. Warp also provides Warp Drive for team collaboration and workflow sharing, and supports MCP servers for extending agent capabilities with custom tools and data sources.
examples:
- key_count: 3
  name: Warp Create Schedule Example
  slug: warp-create-schedule-example
- key_count: 3
  name: Warp List Runs Example
  slug: warp-list-runs-example
- key_count: 3
  name: Warp Run Agent Example
  slug: warp-run-agent-example
finops:
- has_sources: true
  method: derived
  name: Warp Finops
  primary_unit: user
  service_category: ''
  slug: warp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/warp.png
json_schemas:
- name: RunAgentRequest
  property_count: 11
  slug: warp-run-agent-request
- name: RunItem
  property_count: 20
  slug: warp-run
- name: ScheduledAgentItem
  property_count: 12
  slug: warp-scheduled-agent
jsonld:
- class_count: 42
  name: Warp Context
  property_count: 9
  slug: warp-context
layout: provider
modified: '2026-06-12'
name: Warp
nav: Providers
network: true
overview: 'Warp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Harness Support API, Schedules API, and 2 more. Tagged areas include Developer Tools, Terminal, AI Agents, Cloud Agents, and Agentic Development.


  The Warp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Warp''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 37 more developer resources.'
plans:
- name: Warp Plans Pricing
  plan_count: 12
  slug: warp-plans-pricing
- name: Warp Price Estimates
  plan_count: 0
  slug: warp-price-estimates
random_paper: 2
rate_limits:
- limit_count: 3
  name: Warp Rate Limits
  slug: warp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Warp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: warp-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.2
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 73.7
    developer_ergonomics: 42.3
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/warp/warp-2026-06-20T201231.png
security:
- kind: authentication
  name: Warp Authentication
  slug: warp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Warp Domain Security
  slug: warp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Warp Trust Center
  slug: warp-trust-center
  summary_line: SOC 2
slug: warp
tags:
- Developer Tools
- Terminal
- AI Agents
- Cloud Agents
- Agentic Development
website: https://www.warp.dev/
---
