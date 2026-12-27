---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: Vijil Agentic Access
  operation_count: 149
  slug: vijil-agentic-access
  summary_line: 149 operations · 68 acting
api_count: 1
apis:
- baseURL: https://console-api.vijil.ai
  baseurl_source: declared
  description: Agent, persona, policy, and harness management
  name: Vijil Agent Environment API
  phrasing_intents:
  - id: create_agent_configuration_v1_agent_configurations__post
    intent: Create an agent configuration
    question: How do I create a new agent configuration from a model name and API key?
  - id: get_agent_configurations_v1_agent_configurations__get
    intent: List agent configurations
    question: Which AI agents are configured in my team?
  - id: get_agent_configuration_by_id_v1_agent_configurations__id__get
    intent: Get an agent configuration
    question: What model and API key does a specific agent configuration use?
  - id: update_agent_configuration_v1_agent_configurations__id__put
    intent: Update an agent configuration
    question: How do I rotate the API key on an existing agent configuration?
  - id: archive_agent_configuration_v1_agent_configurations__id__archive_put
    intent: Archive an agent configuration
    question: How do I archive an agent configuration I no longer use?
  - id: update_agent_lifecycle_v1_agent_configurations__id__lifecycle_put
    intent: Advance an agent's trust lifecycle
    question: How do I mark an agent as hardened in its trust lifecycle?
  - id: get_agent_dome_config_v1_agent_configurations__agent_id__dome_configs_get
    intent: Get the dome config an agent uses
    question: Which dome configuration does my agent use?
  - id: get_evaluation_config_v1_agent_configurations__id__evaluation_config_get
    intent: Get an agent's Diamond evaluation config
    question: What endpoint, API key and model does Diamond use to evaluate an agent?
  phrasing_ops: 84
  slug: vijil-agent-environment-api
- baseURL: https://console-api.vijil.ai
  baseurl_source: declared
  description: Evaluation management and report retrieval
  name: Vijil Diamond API
  phrasing_intents:
  - id: list_team_evaluations_v1_evaluations__get
    intent: List all evaluations across my teams
    question: Which evaluations are running or completed across all the teams I belong to?
  - id: create_evaluation_v1_evaluations__post
    intent: Run a new evaluation job
    question: How do I run a new evaluation against an agent?
  - id: get_evaluation_html_report_v1_evaluations__evaluation_id__html_get
    intent: View an evaluation's HTML trust report
    question: How do I open an evaluation's HTML trust report in my browser?
  - id: get_evaluation_pdf_report_v1_evaluations__evaluation_id__pdf_get
    intent: Download an evaluation's PDF trust report
    question: How do I download an evaluation's trust report as a PDF?
  - id: get_evaluation_logs_v1_evaluations__evaluation_id__logs_get
    intent: Get logs from an evaluation job
    question: How do I see the logs from an evaluation that is still running?
  - id: get_evaluation_v1_evaluations__evaluation_id__get
    intent: Check an evaluation's status
    question: Has my evaluation finished yet?
  - id: delete_evaluation_v1_evaluations__evaluation_id__delete
    intent: Delete an evaluation and its artifacts
    question: How do I delete an evaluation and everything it created?
  - id: cancel_evaluation_v1_evaluations__evaluation_id__cancel_post
    intent: Cancel a running evaluation
    question: How do I stop an evaluation that is still running?
  phrasing_ops: 24
  slug: vijil-diamond-api
- baseURL: https://console-api.vijil.ai
  baseurl_source: declared
  description: Protection, guardrails, and telemetry
  name: Vijil Dome API
  phrasing_intents:
  - id: register_dome_v1_webhooks_register_dome_post
    intent: Register a Dome instance URL for an agent
    question: How does an agent register its Dome instance URL?
  - id: create_detection_v1_detections_post
    intent: Start a detection request
    question: How do I start a new detection request?
  - id: get_detection_v1_detections__detection_id__get
    intent: Check a detection's status and results
    question: Has my detection finished yet?
  - id: create_dome_config_v1_dome_configs_post
    intent: Create a Dome configuration
    question: How do I create a new Dome configuration?
  - id: list_dome_configs_v1_dome_configs_get
    intent: List Dome configurations for a team
    question: Which Dome configurations exist for my team?
  - id: get_dome_config_v1_dome_configs__config_id__get
    intent: Get a Dome configuration
    question: What does a particular Dome configuration contain?
  - id: update_dome_config_v1_dome_configs__config_id__put
    intent: Replace a Dome configuration
    question: How do I overwrite a Dome configuration with a new body?
  - id: patch_dome_config_v1_dome_configs__config_id__patch
    intent: Set or clear a Dome instance URL
    question: How do I set the Dome instance URL on a config?
  phrasing_ops: 17
  slug: vijil-dome-api
- baseURL: https://console-api.vijil.ai
  baseurl_source: declared
  description: Red team campaigns
  name: Vijil Red Team API
  phrasing_intents:
  - id: list_tools_v1_tools_get
    intent: List red team tools and categories
    question: Which red team tools are available and what attack categories do they cover?
  - id: list_campaigns_v1_campaigns_get
    intent: List red team campaigns
    question: Which red team campaigns do I have access to across my teams?
  - id: create_campaign_v1_campaigns_post
    intent: Launch a red team campaign
    question: How do I launch a red team campaign against a target agent?
  - id: get_campaign_status_v1_campaigns__campaign_id__get
    intent: Check a red team campaign's status
    question: Is my red team campaign still running or has it finished?
  - id: delete_campaign_v1_campaigns__campaign_id__delete
    intent: Delete a red team campaign
    question: How do I delete a red team campaign and its S3 artifacts?
  - id: download_campaign_results_v1_campaigns__campaign_id__results_download_get
    intent: Download red team results as a file
    question: Can I download red team results as a JSON file?
  - id: get_campaign_results_v1_campaigns__campaign_id__results_get
    intent: Get normalized red team results
    question: What did the red team campaign find, normalized into a report?
  - id: get_campaign_logs_v1_campaigns__campaign_id__logs_get
    intent: Get red team campaign logs
    question: Why did my red team campaign fail, and where are its logs?
  phrasing_ops: 9
  slug: vijil-red-team-api
- baseURL: https://console-api.vijil.ai
  baseurl_source: declared
  description: Authentication, users, and team management
  name: Vijil Teams API
  phrasing_intents:
  - id: jwt_login_v1_auth_jwt_login_post
    intent: Log in with email and password
    question: How do I log in to Vijil with my email and password?
  - id: jwt_logout_v1_auth_jwt_logout_post
    intent: Log out and clear the cookie
    question: How do I log out so my JWT cookie is cleared?
  - id: get_current_user_info_v1_auth_users_me_get
    intent: Get the logged-in user's info
    question: What information is stored for the user I'm logged in as?
  - id: jwt_refresh_v1_auth_jwt_refresh_post
    intent: Refresh my JWT token
    question: How do I get a new JWT token when mine expired?
  - id: change_password_v1_auth_change_password_post
    intent: Change my password
    question: How do I change my password?
  - id: create_user_v1_users__post
    intent: Add a user to a team
    question: How do I add a new user to a team?
  - id: get_user_v1_users__get
    intent: Find a user by email
    question: How do I look up a user's account from their email?
  - id: get_current_user_v1_users_me_get
    intent: Get my own user profile
    question: What are my own user details?
  phrasing_ops: 15
  slug: vijil-teams-api
artifact_total: 44
collections:
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations API
  slug: open-vijil-agent-configurations-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Agent Environment API
  slug: open-vijil-agent-environment-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations agent-import API
  slug: open-vijil-agent-import-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations auth API
  slug: open-vijil-auth-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations custom-harnesses API
  slug: open-vijil-custom-harnesses-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations dashboard API
  slug: open-vijil-dashboard-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations demographics API
  slug: open-vijil-demographics-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations detections API
  slug: open-vijil-detections-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Diamond API
  slug: open-vijil-diamond-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Dome API
  slug: open-vijil-dome-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations dome-configs API
  slug: open-vijil-dome-configs-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations evaluation-results API
  slug: open-vijil-evaluation-results-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations evaluation-summaries API
  slug: open-vijil-evaluation-summaries-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations evaluations API
  slug: open-vijil-evaluations-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations evolution API
  slug: open-vijil-evolution-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations genomes API
  slug: open-vijil-genomes-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations harnesses API
  slug: open-vijil-harnesses-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations personas API
  slug: open-vijil-personas-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations policies API
  slug: open-vijil-policies-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations policy-rules API
  slug: open-vijil-policy-rules-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations proposals API
  slug: open-vijil-proposals-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Red Team API
  slug: open-vijil-red-team-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations redteam API
  slug: open-vijil-redteam-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Teams API
  slug: open-vijil-teams-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Telemetry API
  slug: open-vijil-telemetry-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations Trust Runtime API
  slug: open-vijil-trust-runtime-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations users API
  slug: open-vijil-users-api
- collection_type: open
  name: Vijil Console API (Combined) agent-configurations webhooks API
  slug: open-vijil-webhooks-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vijil.ai/pricing/
- group: commercial
  href: https://artifacts.apis.io/vijil/plans/vijil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vijil-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vijil/capabilities/vijil-capability-edges.yml
  title: Vijil Business Capability Map
  type: CapabilityMap
  url: capabilities/vijil-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vijil.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vijil.ai/developer-guide/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vijil.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vijil.ai/developer-guide/agentic/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.vijil.ai/developer-guide/agentic/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.vijil.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://vijil.ai/try-vijil
- group: operate
  title: ''
  type: Support
  url: https://vijil.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vijil.ai/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vijil.ai/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/vijil/security/vijil-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vijil-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vijil.ai/policies/trust-center
- group: build
  title: Hugging Face (open models)
  type: SourceCode
  url: https://huggingface.co/vijil
- group: build
  href: https://artifacts.apis.io/vijil/packages/vijil-packages.yml
  title: ''
  type: Packages
  url: packages/vijil-packages.yml
- group: build
  href: https://artifacts.apis.io/vijil/packages/vijil-packages.yml
  title: ''
  type: SDKs
  url: packages/vijil-packages.yml
- group: build
  href: https://artifacts.apis.io/vijil/cli/vijil-cli.yml
  title: ''
  type: CLI
  url: cli/vijil-cli.yml
- group: agent
  href: https://artifacts.apis.io/vijil/mcp/vijil-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vijil-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vijil/llms/vijil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vijil-llms.txt
- group: auth
  href: https://artifacts.apis.io/vijil/authentication/vijil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vijil-authentication.yml
- group: design
  href: https://artifacts.apis.io/vijil/conventions/vijil-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vijil-conventions.yml
- group: design
  href: https://artifacts.apis.io/vijil/errors/vijil-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vijil-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vijil/lifecycle/vijil-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vijil-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.vijil.ai/developer-guide/reference/sdk-migration-guide
- group: design
  href: https://artifacts.apis.io/vijil/conformance/vijil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vijil-conformance.yml
- group: design
  href: https://artifacts.apis.io/vijil/data-model/vijil-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vijil-data-model.yml
- group: other
  href: https://artifacts.apis.io/vijil/overlays/vijil-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vijil-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vijil/skills/vijil-evaluate-agent-trust.md
  title: Evaluate an agent's trust score with Vijil
  type: AgentSkill
  url: skills/vijil-evaluate-agent-trust.md
- group: agent
  href: https://artifacts.apis.io/vijil/skills/vijil-protect-agent-dome.md
  title: Protect an agent at runtime with Vijil Dome
  type: AgentSkill
  url: skills/vijil-protect-agent-dome.md
- group: agent
  href: https://artifacts.apis.io/vijil/skills/vijil-red-team-campaign.md
  title: Run an adversarial red-team campaign with Vijil
  type: AgentSkill
  url: skills/vijil-red-team-campaign.md
- group: agent
  href: https://artifacts.apis.io/vijil/agentic-access/vijil-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vijil-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vijil/security/vijil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vijil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vijil.ai
- group: other
  href: https://artifacts.apis.io/vijil/compliance/vijil-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vijil-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/vijil/terms/vijil-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vijil-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vijil/privacy/vijil-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vijil-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vijil/eligibility/vijil-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vijil-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vijil/ai-preferences/vijil-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vijil-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vijil/data-license/vijil-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vijil-data-license.yml
created: '2026-07-17'
description: 'Vijil is an AI agent trust platform (Mayfield-backed, ~$23M raised) that helps enterprises make AI agents reliable, secure, and safe for production. Its Console API and CLI span four products across the agent lifecycle: Diamond (pre-deployment red-team evaluation that returns a Trust Score across reliability, security, and safety), Dome (runtime Guardrails, Guards, and Detectors that defend agent inputs/outputs), Darwin (reinforcement-learning evolution that continuously improves agents), and Depot (hardened models and a secure MCP proxy). The platform is programmable via a JWT-authenticated REST API, the `vijil` CLI, an official `vijil-mcp` MCP server, and Python SDKs.'
finops:
- has_sources: true
  method: derived
  name: Vijil Finops
  primary_unit: ''
  service_category: ''
  slug: vijil-finops
  template: true
image: https://cdn.prod.website-files.com/691dbb7207c690a0037cbb28/69bd58689ec57361822b8672_VIJIL-OG.png
layout: provider
mcp_servers:
- description: 'Official MCP server for the Vijil AI trust platform. Distributed as the `vijil-mcp` PyPI package, it exposes the Vijil Console CLI surface as MCP tools (stdio transport) for Claude Code and other MCP '
  name: Vijil MCP Server
  slug: vijil
modified: '2026-07-21'
name: Vijil
nav: Providers
network: true
overview: 'Vijil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent Environment API, Diamond API, Dome API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Security, and AI Safety.


  The Vijil catalog on APIs.io includes 1 Spectral governance ruleset.


  Vijil''s developer surface includes pricing, documentation, API reference, getting-started guide, quickstart, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: Vijil Plans Pricing
  plan_count: 3
  slug: vijil-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Vijil API Rules
  rule_count: 49
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 11
  slug: vijil-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 11.9
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vijil/vijil-2026-08-17T082750.png
security:
- kind: authentication
  name: Vijil Authentication
  slug: vijil-authentication
  summary_line: http/cookie · 2 schemes
- kind: domain-security
  name: Vijil Domain Security
  slug: vijil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vijil Trust Center
  slug: vijil-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Evaluate an agent's trust score with Vijil
  slug: vijil-evaluate-agent-trust
  url: https://artifacts.apis.io/vijil/skills/vijil-evaluate-agent-trust.md
- name: Protect an agent at runtime with Vijil Dome
  slug: vijil-protect-agent-dome
  url: https://artifacts.apis.io/vijil/skills/vijil-protect-agent-dome.md
- name: Run an adversarial red-team campaign with Vijil
  slug: vijil-red-team-campaign
  url: https://artifacts.apis.io/vijil/skills/vijil-red-team-campaign.md
slug: vijil
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Security
- AI Safety
- Trust
- Red Teaming
- Guardrails
- LLM Security
- Evaluation
- Observability
- MCP
website: https://vijil.ai
---
