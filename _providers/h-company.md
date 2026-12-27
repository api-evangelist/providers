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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: H Company Agentic Access
  operation_count: 69
  slug: h-company-agentic-access
  summary_line: 69 operations · 43 acting
api_count: 1
apis:
- description: OpenAI-compatible inference API serving the Holo3 and Holo3.1 vision-language models for computer use — chat completions with structured outputs, reasoning, and image inputs, plus runtime model discov
  name: H Company Holo Models API
  slug: h-company-holo-models
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Agents API from H Company — 2 operation(s) for agents.
  name: H Company Agents API
  phrasing_intents:
  - id: create_agent_api_v2_agents_post
    intent: Create an agent
    question: How do I create a new agent that runs in a specific environment?
  - id: list_agents_api_v2_agents_get
    intent: List agents in my org
    question: Which agents have I reserved or created in my org?
  - id: get_agent_api_v2_agents__agent_name__get
    intent: Get an agent's spec
    question: What model and environments does a given agent use?
  - id: update_agent_api_v2_agents__agent_name__put
    intent: Replace an agent's specification
    question: How do I rename an agent's specification in the catalog?
  - id: patch_agent_api_v2_agents__agent_name__patch
    intent: Partially update an agent
    question: Can I change just an agent's description without resending its whole spec?
  - id: delete_agent_api_v2_agents__agent_name__delete
    intent: Delete an agent
    question: How do I delete an agent I no longer need?
  phrasing_ops: 6
  slug: h-company-agents-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Browser Profiles API from H Company — 6 operation(s) for browser profiles.
  name: H Company Browser Profiles API
  phrasing_intents:
  - id: list_browser_profiles_api_v2_browser_profiles_get
    intent: List browser profiles
    question: Which browser profiles have I uploaded for my computer-use agents?
  - id: initiate_browser_profile_upload_api_v2_browser_profiles_initiate_upload_post
    intent: Get a presigned upload for a browser profile
    question: How do I upload a browser profile zip to S3 without going through the server?
  - id: complete_browser_profile_upload_api_v2_browser_profiles__profile_id__complete_upload_post
    intent: Finalize a browser profile upload
    question: How do I finish uploading a browser profile zip after it lands in S3?
  - id: get_default_browser_profile_api_v2_browser_profiles_default_get
    intent: Get my default browser profile
    question: Which browser profile is my default for a given browser flavor?
  - id: set_default_browser_profile_api_v2_browser_profiles__profile_id__default_put
    intent: Set a browser profile as my default
    question: How do I make a browser profile my default for its browser flavor?
  - id: unset_default_browser_profile_api_v2_browser_profiles__profile_id__default_delete
    intent: Clear a browser profile's default flag
    question: How do I stop a browser profile from being my default?
  - id: get_browser_profile_api_v2_browser_profiles__profile_id__get
    intent: Get a browser profile
    question: What name, browser and version does a browser profile have?
  - id: delete_browser_profile_api_v2_browser_profiles__profile_id__delete
    intent: Delete a browser profile
    question: How do I delete a browser profile and its S3 object?
  phrasing_ops: 8
  slug: h-company-browser-profiles-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The Environments API from H Company — 2 operation(s) for environments.
  name: H Company Environments API
  phrasing_intents:
  - id: create_environment_api_v2_environments_post
    intent: Create an environment
    question: How do I create an environment for my agent?
  - id: list_environments_api_v2_environments_get
    intent: List browser agent environments
    question: Which browser agent environments does my organization have?
  - id: get_environment_api_v2_environments__id__get
    intent: Get a browser agent environment
    question: What host and start URL does a browser agent environment have?
  - id: update_environment_api_v2_environments__id__put
    intent: Replace an environment's spec
    question: How do I replace an environment's spec?
  - id: patch_environment_api_v2_environments__id__patch
    intent: Partially update a browser agent environment
    question: Can I change just the headless setting of an environment?
  - id: delete_environment_api_v2_environments__id__delete
    intent: Delete a browser agent environment
    question: How do I delete a browser agent environment?
  phrasing_ops: 6
  slug: h-company-environments-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The quota API from H Company — 1 operation(s) for quota.
  name: H Company Quota API
  phrasing_intents:
  - id: get_token_quota_api_v2_quota_tokens_get
    intent: Get the token quota snapshot
    question: How many tokens is my organization currently allowed under the token quota?
  phrasing_ops: 1
  slug: h-company-quota-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Schedules API from H Company — 6 operation(s) for schedules.
  name: H Company Schedules API
  phrasing_intents:
  - id: create_schedule_api_v2_schedules_post
    intent: Create a schedule
    question: How do I create a schedule that starts a session on each fire?
  - id: list_schedules_api_v2_schedules_get
    intent: List schedules
    question: Which schedules are configured to start sessions on each fire?
  - id: get_schedule_api_v2_schedules__schedule_id__get
    intent: Get a schedule
    question: What timing and session request does a particular schedule use?
  - id: update_schedule_api_v2_schedules__schedule_id__patch
    intent: Update a schedule
    question: Can I change the timing of an existing schedule?
  - id: delete_schedule_api_v2_schedules__schedule_id__delete
    intent: Delete a schedule
    question: How do I delete a schedule so it stops firing future sessions?
  - id: pause_schedule_api_v2_schedules__schedule_id__pause_post
    intent: Pause a schedule
    question: How do I pause a schedule without deleting it?
  - id: resume_schedule_api_v2_schedules__schedule_id__resume_post
    intent: Resume a paused schedule
    question: How do I restart a schedule that was paused?
  - id: trigger_schedule_api_v2_schedules__schedule_id__trigger_post
    intent: Fire a schedule now
    question: Can I fire a schedule once right now without changing its cadence?
  phrasing_ops: 9
  slug: h-company-schedules-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Sessions API from H Company — 15 operation(s) for sessions.
  name: H Company Sessions API
  phrasing_intents:
  - id: create_session_api_v2_sessions_post
    intent: Start an agentic session
    question: How do I get an agent to reason through a task for me?
  - id: list_sessions_api_v2_sessions_get
    intent: List agentic sessions
    question: Which agentic sessions have I run?
  - id: get_session_quota_api_v2_sessions_quota_get
    intent: Check my concurrent session quota
    question: How many agentic sessions can I run at once?
  - id: get_session_api_v2_sessions__id__get
    intent: Get an agentic session
    question: What did an agentic session say and do?
  - id: cancel_session_api_v2_sessions__id__delete
    intent: Cancel an agentic session
    question: How do I stop an agentic session that is still running?
  - id: get_session_status_api_v2_sessions__id__status_get
    intent: Check an agentic session's live status
    question: Is my agentic session still running or has it finished?
  - id: send_session_messages_api_v2_sessions__id__messages_post
    intent: Send a user message to a session
    question: How do I reply to an agent's last message in a session?
  - id: send_session_tool_results_api_v2_sessions__id__tool_results_post
    intent: Send tool call results to a session
    question: How do I feed an agent tool results so it can follow up?
  phrasing_ops: 18
  slug: h-company-sessions-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The Skills API from H Company — 2 operation(s) for skills.
  name: H Company Skills API
  phrasing_intents:
  - id: create_skill_api_v2_skills_post
    intent: Create a skill for the agent
    question: How do I teach my agent a new skill?
  - id: list_skills_api_v2_skills_get
    intent: List skills in the agent catalog
    question: Which skills are available to my agent?
  - id: get_skill_api_v2_skills__name__get
    intent: Get an agent skill
    question: What instructions does a specific skill contain?
  - id: update_skill_api_v2_skills__name__put
    intent: Replace an agent skill's content
    question: How do I overwrite a skill's instructions entirely?
  - id: patch_skill_api_v2_skills__name__patch
    intent: Partially update an agent skill
    question: Can I change just a skill's description without resending its instructions?
  - id: delete_skill_api_v2_skills__name__delete
    intent: Delete an agent skill
    question: How do I remove a skill my agent no longer needs?
  phrasing_ops: 6
  slug: h-company-skills-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Vaults API from H Company — 4 operation(s) for vaults.
  name: H Company Vaults API
  phrasing_intents:
  - id: create_vault_api_v2_vaults_post
    intent: Create a vault config
    question: How do I add a new vault config for a password provider?
  - id: list_vaults_api_v2_vaults_get
    intent: List vault configs
    question: Which vault configs exist in my org?
  - id: get_vault_api_v2_vaults__vault_id__get
    intent: Get a vault config
    question: What provider config is stored in a given vault?
  - id: update_vault_api_v2_vaults__vault_id__patch
    intent: Update a vault config
    question: Can I rename a vault config without resending its provider config?
  - id: delete_vault_api_v2_vaults__vault_id__delete
    intent: Delete a vault config
    question: How do I remove a vault config I no longer use?
  - id: rotate_vault_token_api_v2_vaults__vault_id__token_put
    intent: Rotate a vault's provider token
    question: How do I rotate the stored provider token for a vault?
  - id: vault_health_api_v2_vaults__vault_id__health_get
    intent: Check a vault's provider connection
    question: Is the vault's provider reachable right now?
  phrasing_ops: 7
  slug: h-company-vaults-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Webhooks API from H Company — 5 operation(s) for webhooks.
  name: H Company Webhooks API
  phrasing_intents:
  - id: create_webhook_api_v2_webhooks_post
    intent: Register a webhook
    question: How do I register a URL to receive session status updates?
  - id: list_webhooks_api_v2_webhooks_get
    intent: List webhooks
    question: Which webhooks are registered for my organization?
  - id: list_webhook_events_api_v2_webhooks_events_get
    intent: List webhook event types
    question: What webhook event types can I subscribe to?
  - id: get_webhook_api_v2_webhooks__webhook_id__get
    intent: Get a webhook
    question: What URL and events does a specific webhook deliver to?
  - id: update_webhook_api_v2_webhooks__webhook_id__patch
    intent: Update a webhook
    question: Can I change the URL a webhook delivers to?
  - id: delete_webhook_api_v2_webhooks__webhook_id__delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: rotate_webhook_secret_api_v2_webhooks__webhook_id__rotate_post
    intent: Rotate a webhook's signing secret
    question: How do I rotate a webhook's signing secret?
  - id: ping_webhook_api_v2_webhooks__webhook_id__ping_post
    intent: Ping a webhook
    question: Can I test that my webhook URL is receiving events?
  phrasing_ops: 8
  slug: h-company-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: H Company Webhooks
  slug: h-company-webhooks
collections:
- collection_type: open
  name: Computer-Use Agents API
  slug: open-h-company-agents-api
- collection_type: open
  name: Computer-Use Agents Browser Profiles API
  slug: open-h-company-browser-profiles-api
- collection_type: open
  name: Computer-Use Agents Environments API
  slug: open-h-company-environments-api
- collection_type: open
  name: Computer-Use Agents quota API
  slug: open-h-company-quota-api
- collection_type: open
  name: Computer-Use Agents Schedules API
  slug: open-h-company-schedules-api
- collection_type: open
  name: Computer-Use Agents Sessions API
  slug: open-h-company-sessions-api
- collection_type: open
  name: Computer-Use Agents Skills API
  slug: open-h-company-skills-api
- collection_type: open
  name: Computer-Use Agents Vaults API
  slug: open-h-company-vaults-api
- collection_type: open
  name: Computer-Use Agents Webhooks API
  slug: open-h-company-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/h-company/plans/h-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/h-company-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/h-company/capabilities/h-company-capability-edges.yml
  title: H Company Business Capability Map
  type: CapabilityMap
  url: capabilities/h-company-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/h-company/overlays/h-company-computer-use-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/h-company-computer-use-agents-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.hcompany.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.hcompany.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hub.hcompany.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://agp.hcompany.ai/share/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://hub.hcompany.ai/computer-use-agents/quickstart
- group: company
  title: ''
  type: Blog
  url: https://hcompany.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hcompai
- group: operate
  title: ''
  type: Support
  url: https://hcompany.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://hcompany.ai/holo-models-api
- group: start
  title: ''
  type: SignUp
  url: https://portal.hcompany.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hcompany.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hcompany.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/h-company/authentication/h-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/h-company-authentication.yml
- group: agent
  href: https://artifacts.apis.io/h-company/agentic-access/h-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/h-company-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/h-company/security/h-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/h-company-domain-security.yml
- group: build
  href: https://artifacts.apis.io/h-company/packages/h-company-packages.yml
  title: ''
  type: Packages
  url: packages/h-company-packages.yml
- group: build
  href: https://artifacts.apis.io/h-company/packages/h-company-packages.yml
  title: ''
  type: SDKs
  url: packages/h-company-packages.yml
- group: build
  href: https://artifacts.apis.io/h-company/cli/h-company-cli.yml
  title: ''
  type: CLI
  url: cli/h-company-cli.yml
- group: agent
  href: https://artifacts.apis.io/h-company/mcp/h-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/h-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/h-company/llms/h-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/h-company-llms.txt
- group: design
  href: https://artifacts.apis.io/h-company/conventions/h-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/h-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/h-company/conventions/h-company-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/h-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/h-company/errors/h-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/h-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/h-company/lifecycle/h-company-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/h-company-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://hub.hcompany.ai/models
- group: operate
  href: https://artifacts.apis.io/h-company/changelog/h-company-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/h-company-changelog.yml
- group: design
  href: https://artifacts.apis.io/h-company/conformance/h-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/h-company-conformance.yml
- group: design
  href: https://artifacts.apis.io/h-company/data-model/h-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/h-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/h-company/asyncapi/h-company-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/h-company-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/h-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/h-company/terms/h-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/h-company-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/h-company/privacy/h-company-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/h-company-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/h-company/deprecation/h-company-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/h-company-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/h-company/eligibility/h-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/h-company-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/h-company/ai-preferences/h-company-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/h-company-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/h-company/data-license/h-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/h-company-data-license.yml
created: '2026-07-17'
description: 'H Company (hcompany.ai) is a Paris-based AI lab, backed by Accel and Creandum, that builds the Holo family of vision-language models and a Computer-Use Agents platform for automating work on browsers and desktops. It ships two public APIs: the Computer-Use Agents API (agp, /api/v2) for launching, steering, scheduling, and observing autonomous agent sessions — with reusable agents, skills, environments, browser profiles, vaults, and signed webhooks — and the OpenAI-compatible Holo Models API (/v1) serving the Holo3 and Holo3.1 models. Typed Python and TypeScript SDKs (hai-agents), a hai CLI, an official MCP server, and idempotent, region-isolated (EU/US) REST round out an agent-native developer surface.'
finops:
- has_sources: true
  method: derived
  name: H Company Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: h-company-finops
  template: false
image: https://framerusercontent.com/assets/Xk8HZOz0eejLsPdcyokpuQJa3c.png
layout: provider
mcp_servers:
- description: Remote MCP server at agp.eu.hcompany.ai over HTTP; 6 tools listed.
  name: H Company MCP Server
  slug: hai-agents
modified: '2026-07-19'
name: H Company
nav: Providers
network: true
overview: 'H Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Browser Profiles API, Environments API, and 7 more. Tagged areas include Artificial Intelligence, Agents, Computer Use, Automation, and Machine Learning.


  The H Company catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  H Company''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 32 more developer resources.'
plans:
- name: H Company Plans Pricing
  plan_count: 9
  slug: h-company-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: H Company API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 14
  slug: h-company-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.45
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 68.9
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/h-company/h-company-2026-07-25T220500.png
security:
- kind: authentication
  name: H Company Authentication
  slug: h-company-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: H Company Domain Security
  slug: h-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Define reusable agents, skills, and environments
  slug: h-company-define-agents-and-environments
  url: https://artifacts.apis.io/h-company/skills/h-company-define-agents-and-environments.md
- name: hai-agents
  slug: h-company-hai-agents-published-SKILL
  url: https://artifacts.apis.io/h-company/skills/h-company-hai-agents-published-SKILL.md
- name: Run a browser agent to completion
  slug: h-company-run-a-browser-agent
  url: https://artifacts.apis.io/h-company/skills/h-company-run-a-browser-agent.md
- name: Schedule sessions and receive webhook notifications
  slug: h-company-schedule-and-webhook-sessions
  url: https://artifacts.apis.io/h-company/skills/h-company-schedule-and-webhook-sessions.md
slug: h-company
tags:
- Artificial Intelligence
- Agents
- Computer Use
- Automation
- Machine Learning
- Browser Automation
- LLM
- MCP
- Developer Tools
- Foundation Models
website: https://www.hcompany.ai/
---
