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
  - '{''url'': ''https://www.env0.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.envzero.com/ — a different registrable domain (env0.com -> envzero.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Env0 Agentic Access
  operation_count: 21
  slug: env0-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- description: env0 is an infrastructure-as-code automation platform providing cost estimation, policy enforcement, and self-service environments. The public REST API is available at https://api.env0.com/ and uses H
  name: Env0
  slug: env0
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Agents API from Env0 — 1 operation(s) for agents.
  name: Env0 Agents API
  phrasing_intents:
  - id: listAgents
    intent: List self-hosted agents
    question: Which self-hosted agents are registered in my env0 account?
  phrasing_ops: 1
  slug: env0-agents-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Configuration API from Env0 — 1 operation(s) for configuration.
  name: Env0 Configuration API
  phrasing_intents:
  - id: listConfigurationVariables
    intent: List configuration variables
    question: What configuration variables are set for a project?
  - id: upsertConfigurationVariable
    intent: Create or update a configuration variable
    question: How do I set a configuration variable for a project?
  phrasing_ops: 2
  slug: env0-configuration-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Deployments API from Env0 — 2 operation(s) for deployments.
  name: Env0 Deployments API
  phrasing_intents:
  - id: deployEnvironment
    intent: Deploy an environment to a revision
    question: How do I kick off a new deployment on an environment?
  - id: getDeployment
    intent: Get an environment deployment's log
    question: What's the status of a specific deployment on an environment?
  phrasing_ops: 2
  slug: env0-deployments-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Environments API from Env0 — 2 operation(s) for environments.
  name: Env0 Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments
    question: Which environments exist in my project?
  - id: createEnvironment
    intent: Create an environment and deploy it
    question: How do I create a new environment and trigger its deployment?
  - id: getEnvironment
    intent: Get an environment
    question: What is the status of a specific environment?
  - id: destroyEnvironment
    intent: Destroy an environment
    question: How do I tear down and delete an environment?
  phrasing_ops: 4
  slug: env0-environments-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Modules API from Env0 — 1 operation(s) for modules.
  name: Env0 Modules API
  phrasing_intents:
  - id: listModules
    intent: List private modules
    question: Which private modules are available to my organization?
  phrasing_ops: 1
  slug: env0-modules-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Organizations API from Env0 — 1 operation(s) for organizations.
  name: Env0 Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I belong to
    question: Which organizations can I access?
  phrasing_ops: 1
  slug: env0-organizations-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Projects API from Env0 — 2 operation(s) for projects.
  name: Env0 Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in an organization
    question: Which projects exist in my organization?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: env0-projects-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Templates API from Env0 — 1 operation(s) for templates.
  name: Env0 Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List IaC templates
    question: Which infrastructure-as-code templates are available in my organization?
  - id: createTemplate
    intent: Create an IaC template
    question: How do I add a new infrastructure template?
  phrasing_ops: 2
  slug: env0-templates-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Users API from Env0 — 1 operation(s) for users.
  name: Env0 Users API
  phrasing_intents:
  - id: getUserVcsProviderMappings
    intent: List my VCS account mappings
    question: Which version control accounts are mapped to my env0 user?
  phrasing_ops: 1
  slug: env0-users-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Webhooks API from Env0 — 1 operation(s) for webhooks.
  name: Env0 Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to my env0 organization?
  phrasing_ops: 1
  slug: env0-webhooks-api
- baseURL: https://api.env0.com/
  baseurl_source: declared
  description: The Approval Policies API from Env0 — 1 operation(s) for approval policies.
  name: Env0 Approval Policies API
  phrasing_intents:
  - id: listApprovalPolicies
    intent: List approval policies
    question: Which approval policies are configured for my env0 organization?
  phrasing_ops: 1
  slug: env0-approval-policies-api
artifact_total: 35
asyncapis:
- description: ''
  name: Env0 Webhooks
  slug: env0-webhooks
collections:
- collection_type: open
  name: env0 Agents API
  slug: open-env0-agents-api
- collection_type: open
  name: env0 Agents ApprovalPolicies API
  slug: open-env0-approvalpolicies-api
- collection_type: open
  name: env0 Agents Configuration API
  slug: open-env0-configuration-api
- collection_type: open
  name: env0 Agents Deployments API
  slug: open-env0-deployments-api
- collection_type: open
  name: env0 Agents Environments API
  slug: open-env0-environments-api
- collection_type: open
  name: env0 Agents Modules API
  slug: open-env0-modules-api
- collection_type: open
  name: env0 Agents Organizations API
  slug: open-env0-organizations-api
- collection_type: open
  name: env0 Agents Projects API
  slug: open-env0-projects-api
- collection_type: open
  name: env0 Agents Templates API
  slug: open-env0-templates-api
- collection_type: open
  name: env0 Agents Users API
  slug: open-env0-users-api
- collection_type: open
  name: env0 Agents Webhooks API
  slug: open-env0-webhooks-api
- collection_type: open
  name: env0 API
  slug: open-env0
common:
- group: commercial
  href: https://artifacts.apis.io/env0/finops/env0-finops.yml
  title: ''
  type: FinOps
  url: finops/env0-finops.yml
- group: other
  href: https://artifacts.apis.io/env0/capabilities/env0-capability-edges.yml
  title: Env0 Business Capability Map
  type: CapabilityMap
  url: capabilities/env0-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/env0/agentic-access/env0-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/env0-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/env0/security/env0-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/env0-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/env0/authentication/env0-authentication.yml
  title: ''
  type: Authentication
  url: authentication/env0-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/env0
- group: company
  title: ''
  type: Website
  url: https://www.envzero.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.envzero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.envzero.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.envzero.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.envzero.com/guides/getting-started/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.envzero.com/guides/community-and-resources/support-and-help/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.envzero.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.env0.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.envzero.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.envzero.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.envzero.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/env0
- group: operate
  title: ''
  type: StatusPage
  url: https://status.env0.com
- group: auth
  title: ''
  type: Compliance
  url: https://docs.envzero.com/guides/overview/security-overview
- group: agent
  href: https://artifacts.apis.io/env0/llms/env0-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/env0-llms.txt
- group: other
  href: https://artifacts.apis.io/env0/a2a/env0-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/env0-a2a.yml
- group: agent
  href: https://artifacts.apis.io/env0/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/env0/well-known/env0-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/env0-well-known.yml
- group: agent
  href: https://artifacts.apis.io/env0/mcp/env0-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/env0-mcp.yml
- group: build
  href: https://artifacts.apis.io/env0/packages/env0-packages.yml
  title: ''
  type: Packages
  url: packages/env0-packages.yml
- group: build
  href: https://artifacts.apis.io/env0/packages/env0-packages.yml
  title: ''
  type: SDKs
  url: packages/env0-packages.yml
- group: build
  href: https://artifacts.apis.io/env0/cli/env0-cli.yml
  title: ''
  type: CLI
  url: cli/env0-cli.yml
- group: operate
  href: https://artifacts.apis.io/env0/changelog/env0-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/env0-changelog.yml
- group: design
  href: https://artifacts.apis.io/env0/lifecycle/env0-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/env0-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/env0/conventions/env0-conventions.yml
  title: ''
  type: Conventions
  url: conventions/env0-conventions.yml
- group: design
  href: https://artifacts.apis.io/env0/conformance/env0-conformance.yml
  title: ''
  type: Conformance
  url: conformance/env0-conformance.yml
- group: auth
  href: https://artifacts.apis.io/env0/security/env0-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/env0-trust-center.yml
- group: design
  href: https://artifacts.apis.io/env0/asyncapi/env0-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/env0-webhooks.yml
- group: design
  href: https://artifacts.apis.io/env0/data-model/env0-data-model.yml
  title: ''
  type: DataModel
  url: data-model/env0-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/env0/plans/env0-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/env0-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/env0/rate-limits/env0-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/env0-rate-limits.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:support@env0.com
- group: commercial
  href: https://artifacts.apis.io/env0/terms/env0-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/env0-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/env0/privacy/env0-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/env0-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/env0/compliance/env0-compliance.yml
  title: ''
  type: Attestations
  url: compliance/env0-compliance.yml
- group: other
  href: https://artifacts.apis.io/env0/eligibility/env0-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/env0-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/env0/ai-preferences/env0-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/env0-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/env0/skills
created: '2026-03-27'
description: env0 -- now trading as "env zero" -- is an infrastructure-as-code automation and cloud governance platform for Terraform, OpenTofu, Terragrunt, Pulumi, CloudFormation, Kubernetes and Helm. It provisions and manages cloud environments from reusable templates, orchestrates multi-environment workflows with dependencies, enforces custom approval and guardrail policies, detects and remediates infrastructure drift, runs a private module and provider registry, and adds cost estimation, actual-cost visibility and budget thresholds on top. The public REST API at https://api.env0.com publishes 327 operations across 30 areas and authenticates with HTTP Basic using an API Key ID and Secret. env zero also ships a first-party CLI, a Terraform provider, an official MCP server, a published Agent Skill and a conformant A2A agent card.
finops:
- has_sources: true
  method: derived
  name: Env0 Finops
  primary_unit: ''
  service_category: ''
  slug: env0-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/env0.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.envzero.com requiring an API key; 3 tools listed.
  name: Env0 MCP Server
  slug: env0-mcp-yml
modified: '2026-09-06'
name: Env0
nav: Providers
network: true
overview: 'Env0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Configuration API, Deployments API, and 9 more. Tagged areas include FinOps, Infrastructure as Code, DevOps, Cloud, and Terraform.


  The Env0 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Env0''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Env0 Plans Pricing
  plan_count: 3
  slug: env0-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Env0 Rate Limits
  slug: env0-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Env0 API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: env0-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.45
  coverage:
    artifact_dirs: 42
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/env0/env0-2026-06-20T180838.png
security:
- kind: authentication
  name: Env0 Authentication
  slug: env0-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Env0 Domain Security
  slug: env0-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Env0 Trust Center
  slug: env0-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: Envzero
  slug: env0-envzero
  url: https://artifacts.apis.io/env0/skills/env0-envzero.md
slug: env0
tags:
- FinOps
- Infrastructure as Code
- DevOps
- Cloud
- Terraform
- OpenTofu
- Platform Engineering
- Cloud Governance
- Drift Detection
- A2A
website: https://www.envzero.com/
---
