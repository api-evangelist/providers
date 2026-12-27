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
  - scopes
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Alpic Agentic Access
  operation_count: 40
  slug: alpic-agentic-access
  summary_line: 40 operations · 21 acting
api_count: 2
apis:
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The analytics API from Alpic — 1 operation(s) for analytics.
  name: Alpic Analytics API
  phrasing_intents:
  - id: analytics.get.v1
    intent: Get analytics for a project
    question: How many users did my project have last month?
  phrasing_ops: 1
  slug: alpic-analytics-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The beacon API from Alpic — 2 operation(s) for beacon.
  name: Alpic Beacon API
  phrasing_intents:
  - id: beacon.create.v1
    intent: Audit an MCP server for compliance
    question: How do I check an MCP server for spec compliance and AI client compatibility?
  - id: beacon.get.v1
    intent: Get an MCP audit report
    question: Did my MCP audit finish and what did it find?
  phrasing_ops: 2
  slug: alpic-beacon-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The deployments API from Alpic — 1 operation(s) for deployments.
  name: Alpic Deployments API
  phrasing_intents:
  - id: deployments.list.v1
    intent: List deployments in a project
    question: Which deployments have been made to my project?
  - id: deployments.get.v1
    intent: Get a deployment
    question: What is the status of one deployment?
  - id: deployments.getLogs.v1
    intent: Get a deployment's logs
    question: How do I see the logs for a deployment?
  phrasing_ops: 3
  slug: alpic-deployments-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The distribution API from Alpic — 2 operation(s) for distribution.
  name: Alpic Distribution API
  phrasing_intents:
  - id: distribution.publish.v1
    intent: Publish a server to the MCP registry
    question: How do I publish my server to the MCP registry?
  - id: distribution.get.v1
    intent: Get info about a server
    question: What is the title and website of a server?
  phrasing_ops: 2
  slug: alpic-distribution-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The environments API from Alpic — 8 operation(s) for environments.
  name: Alpic Environments API
  phrasing_intents:
  - id: environments.create.v1
    intent: Create an environment for a project
    question: How do I spin up a new environment for my project?
  - id: environments.get.v1
    intent: Get an environment
    question: What branch and variables does an environment use?
  - id: environments.delete.v1
    intent: Delete an environment
    question: Can I delete an environment?
  - id: environments.deploy.v1
    intent: Deploy an environment
    question: How do I deploy a new version of an environment?
  - id: environments.getLogs.v1
    intent: Get an environment's logs
    question: Where can I see the logs for an environment?
  - id: environments.getLatestLogs.v1
    intent: Get the newest logs for an environment
    question: What are the most recent logs for an environment?
  - id: environmentVariables.list.v1
    intent: List an environment's variables
    question: Which environment variables are set on an environment?
  - id: environmentVariables.create.v1
    intent: Add environment variables to an environment
    question: How do I add a new environment variable to an environment?
  phrasing_ops: 12
  slug: alpic-environments-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The projects API from Alpic — 2 operation(s) for projects.
  name: Alpic Projects API
  phrasing_intents:
  - id: projects.update.v1
    intent: Update a project's settings
    question: Can I rename a project or change its source repository?
  - id: projects.get.v1
    intent: Get a project
    question: How do I look up one project by ID?
  - id: projects.delete.v1
    intent: Delete a project and its environments
    question: How do I delete a project and all of its environments?
  - id: projects.list.v1
    intent: List a team's projects
    question: Which projects does my team have?
  - id: projects.create.v1
    intent: Create a project
    question: How do I create a new project for my team?
  phrasing_ops: 5
  slug: alpic-projects-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The teams API from Alpic — 1 operation(s) for teams.
  name: Alpic Teams API
  phrasing_intents:
  - id: teams.list.v1
    intent: List teams
    question: Which teams does the authenticated user belong to?
  - id: teams.getUsage.v1
    intent: Get a team's MCP usage
    question: How many MCP requests has a team used this billing window?
  phrasing_ops: 2
  slug: alpic-teams-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The tunnels API from Alpic — 1 operation(s) for tunnels.
  name: Alpic Tunnels API
  phrasing_intents:
  - id: tunnels.getTicket.v1
    intent: Get a signed ticket for a tunnel connection
    question: How do I get a signed ticket to establish an Alpic tunnel connection?
  phrasing_ops: 1
  slug: alpic-tunnels-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The insights API from Alpic — 6 operation(s) for insights.
  name: Alpic Insights API
  phrasing_intents:
  - id: intents.list.v1
    intent: List grouped user intents
    question: Which user intents were grouped in my environment over a time range?
  - id: intentCategories.list.v1
    intent: List intent categories
    question: What intent categories exist in my environment?
  - id: intentCategories.create.v1
    intent: Create an intent category
    question: How do I create a new category for grouped intents?
  - id: intentCategories.update.v1
    intent: Rename or recolor an intent category
    question: Can I rename an existing intent category?
  - id: intentCategories.delete.v1
    intent: Delete an intent category
    question: How do I delete an intent category?
  - id: intentCategories.link.v1
    intent: Link an intent category to intents
    question: How do I attach an existing intent category to more intents?
  - id: intentCategories.unlink.v1
    intent: Unlink an intent category from intents
    question: How do I remove an intent category from some intents?
  - id: feedbacks.list.v1
    intent: List user feedback
    question: What user feedback has been collected in my environment?
  phrasing_ops: 8
  slug: alpic-insights-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The submissions API from Alpic — 3 operation(s) for submissions.
  name: Alpic Submissions API
  phrasing_intents:
  - id: submissions.create.v1
    intent: Create a package for an MCP directory
    question: How do I package my MCP server for the OpenAI App Directory?
  - id: submissions.list.v1
    intent: List submission packages for a project
    question: Which MCP directories has my project submitted to?
  - id: submissions.get.v1
    intent: Get a submission package
    question: What form data did I send in a submission package?
  - id: submissions.update.v1
    intent: Update a submission package
    question: Can I change the form data of a package I already submitted?
  phrasing_ops: 4
  slug: alpic-submissions-api
- baseURL: https://api.alpic.ai
  baseurl_source: declared
  description: The telemetry API from Alpic — 2 operation(s) for telemetry.
  name: Alpic Telemetry API
  phrasing_intents:
  - id: telemetryDestinations.list.v1
    intent: List OTLP telemetry destinations
    question: Which OTLP endpoints are configured for my environment?
  - id: telemetryDestinations.create.v1
    intent: Add an OTLP telemetry destination
    question: How do I send logs or metrics to an OTLP endpoint?
  - id: telemetryDestinations.update.v1
    intent: Update an OTLP telemetry destination
    question: Can I change the endpoint of an existing telemetry destination?
  - id: telemetryDestinations.delete.v1
    intent: Delete an OTLP telemetry destination
    question: How do I remove an OTLP endpoint from an environment?
  phrasing_ops: 4
  slug: alpic-telemetry-api
artifact_total: 35
collections:
- collection_type: open
  name: Alpic analytics API
  slug: open-alpic-analytics-api
- collection_type: open
  name: Alpic analytics beacon API
  slug: open-alpic-beacon-api
- collection_type: open
  name: Alpic analytics deployments API
  slug: open-alpic-deployments-api
- collection_type: open
  name: Alpic analytics distribution API
  slug: open-alpic-distribution-api
- collection_type: open
  name: Alpic analytics environments API
  slug: open-alpic-environments-api
- collection_type: open
  name: Alpic analytics projects API
  slug: open-alpic-projects-api
- collection_type: open
  name: Alpic analytics teams API
  slug: open-alpic-teams-api
- collection_type: open
  name: Alpic analytics tunnels API
  slug: open-alpic-tunnels-api
common:
- group: commercial
  href: https://artifacts.apis.io/alpic/finops/alpic-finops.yml
  title: ''
  type: FinOps
  url: finops/alpic-finops.yml
- group: design
  href: https://artifacts.apis.io/alpic/rules/alpic-rules.yml
  title: ''
  type: Spectral
  url: rules/alpic-rules.yml
- group: design
  href: https://artifacts.apis.io/alpic/json-ld/alpic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alpic-context.jsonld
- group: design
  href: https://artifacts.apis.io/alpic/vocabulary/alpic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alpic-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/alpic/security/alpic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alpic-trust-center.yml
- group: other
  href: https://artifacts.apis.io/alpic/a2a/alpic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alpic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/alpic/mcp/alpic-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alpic-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/alpic/hosts/alpic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpic-hosts.yml
- group: build
  href: https://artifacts.apis.io/alpic/integrations/alpic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alpic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alpic/vendors/alpic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alpic-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://alpic.ai/press
- group: agent
  href: https://artifacts.apis.io/alpic/mcp/alpic-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/alpic-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/alpic/plans/alpic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alpic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/alpic/capabilities/alpic-capability-edges.yml
  title: Alpic Business Capability Map
  type: CapabilityMap
  url: capabilities/alpic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/alpic/mcp/alpic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alpic-mcp.yml
- group: other
  href: https://artifacts.apis.io/alpic/overlays/alpic-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alpic-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alpic.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alpic.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alpic.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alpic.ai/quickstart
- group: build
  href: https://artifacts.apis.io/alpic/cli/alpic-cli.yml
  title: ''
  type: CLI
  url: cli/alpic-cli.yml
- group: agent
  href: https://artifacts.apis.io/alpic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/alpic/well-known/alpic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alpic/llms/alpic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alpic-llms.txt
- group: auth
  href: https://artifacts.apis.io/alpic/authentication/alpic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alpic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alpic/security/alpic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpic-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alpic.ai/
- group: agent
  href: https://artifacts.apis.io/alpic/agentic-access/alpic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alpic-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alpic-ai
- group: company
  title: ''
  type: Blog
  url: https://alpic.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://alpic.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.alpic.ai
- group: operate
  title: ''
  type: Support
  url: https://alpic.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alpic.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alpic.ai/legal/privacy
- group: company
  title: ''
  type: Website
  url: https://alpic.ai/
- group: commercial
  href: https://artifacts.apis.io/alpic/terms/alpic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alpic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alpic/privacy/alpic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alpic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alpic/compliance/alpic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alpic-compliance.yml
- group: other
  href: https://artifacts.apis.io/alpic/eligibility/alpic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alpic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alpic/ai-preferences/alpic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alpic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alpic/data-license/alpic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alpic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alpic-ai/skybridge
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alpic-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alpic-ai/alpic-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alpic-ai/apps-sdk-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alpic-ai/webmcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alpic-ai/alpix
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://alpic.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Alpic is the MCP‑native cloud platform for building, deploying, monitoring, and distributing Model Context Protocol (MCP) servers and ChatGPT Apps. It provides a full‑stack solution including the open‑source Skybridge TypeScript framework, the `alpic` CLI, and Alpic Cloud with one‑click deployment, multi‑environment support, runtime and build logs, analytics, DCR proxy, and Node.js/Python runtimes. Beacon compliance audits and one‑click distribution to the MCP registry are also offered. The Alpic REST API (https://api.alpic.ai, v1) programmatically manages teams, projects, environments, environment variables, deployments, analytics, playgrounds, tunnels, distribution, and Beacon audits, with an agentic self‑registration path so AI agents can obtain an API key and ship MCP servers autonomously. Founded by the repeat team behind Streamroot and backed by Partech, Alpic aims to simplify AI‑driven application development and operations across cloud environments.
finops:
- has_sources: true
  method: derived
  name: Alpic Finops
  primary_unit: subscription
  service_category: ''
  slug: alpic-finops
  template: false
image: https://framerusercontent.com/images/WZiXUn1MVLa0eLUmTzKrnFH9tUs.png
json_schemas:
- name: ChatgptSubmissionFormDataUpdate
  property_count: 24
  slug: alpic-chatgpt-submission-form-data-update
- name: ClaudeSubmissionFormDataUpdate
  property_count: 29
  slug: alpic-claude-submission-form-data-update
- name: Submission
  property_count: 0
  slug: alpic-submission
jsonld:
- class_count: 4
  name: Alpic Context
  property_count: 49
  slug: alpic-context
layout: provider
mcp_servers:
- description: Remote MCP server at alpix.alpic.ai.
  name: Alpic MCP Server
  slug: alpic-hosted-mcp-yml
modified: '2026-07-17'
name: Alpic
nav: Providers
network: true
overview: 'Alpic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analytics API, Beacon API, Deployments API, and 8 more. Tagged areas include Company, Artificial Intelligence, MCP, Cloud Platform, and Developer Tools.


  The Alpic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alpic''s developer surface includes documentation, API reference, getting-started guide, CLI, authentication, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: Alpic Plans Pricing
  plan_count: 3
  slug: alpic-plans-pricing
- name: Alpic Price Estimates
  plan_count: 0
  slug: alpic-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Alpic API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 6
  slug: alpic-rules
scopes:
- name: Alpic Scopes
  scope_count: 3
  slug: alpic-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.97
  coverage:
    artifact_dirs: 47
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 79.8
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/alpic/alpic-2026-07-25T195808.png
security:
- kind: authentication
  name: Alpic Authentication
  slug: alpic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Alpic Domain Security
  slug: alpic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Alpic Trust Center
  slug: alpic-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: alpic-agent-auth
  slug: alpic-agent-auth
  url: https://artifacts.apis.io/alpic/skills/alpic-agent-auth.md
- name: deploy-and-manage-an-mcp-server-on-alpic
  slug: alpic-deploy-mcp-server
  url: https://artifacts.apis.io/alpic/skills/alpic-deploy-mcp-server.md
slug: alpic
tags:
- Company
- Artificial Intelligence
- MCP
- Cloud Platform
- Developer Tools
- Deployment
- ChatGPT Apps
- AI Agents
- Platform-as-a-Service
website: https://alpic.ai/
---
