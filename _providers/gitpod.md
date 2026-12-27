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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 234
  human_in_the_loop: 5
  name: Gitpod Agentic Access
  operation_count: 388
  slug: gitpod-agentic-access
  summary_line: 388 operations · 234 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: REST API for managing organizations, groups, members, role assignments, permissions, and organization-level policies. Supports SSO login providers, secrets scoped to organizations, and audit trails fo
  name: Gitpod Organizations API
  slug: organizations-api
- description: REST API for managing projects and repositories within a Gitpod organization. Supports creating and listing projects, associating repositories, and configuring project-level policies for environment a
  name: Gitpod Projects API
  slug: projects-api
- description: REST API for managing user accounts, SSO login sessions, and billing information including invoices and spending data. Supports listing joinable organizations, deleting accounts, and retrieving billin
  name: Gitpod Accounts and Billing API
  slug: accounts-billing-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.AccountService API from Gitpod — 10 operation(s) for gitpod.v1.accountservice.
  name: Gitpod.v1.AccountService API
  slug: gitpod-gitpod-v1-accountservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: AgentSecurityService receives agent security events from runners. Authenticated with runner tokens (same as RunnerInteractionService).
  name: Gitpod.v1.AgentSecurityService API
  slug: gitpod-gitpod-v1-agentsecurityservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.AgentService API from Gitpod — 25 operation(s) for gitpod.v1.agentservice.
  name: Gitpod.v1.AgentService API
  slug: gitpod-gitpod-v1-agentservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: BillingService provides billing and subscription management functionality.
  name: Gitpod.v1.BillingService API
  slug: gitpod-gitpod-v1-billingservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.EditorService API from Gitpod — 3 operation(s) for gitpod.v1.editorservice.
  name: Gitpod.v1.EditorService API
  slug: gitpod-gitpod-v1-editorservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.EnvironmentAutomationService API from Gitpod — 18 operation(s) for gitpod.v1.environmentautomationservice.
  name: Gitpod.v1.EnvironmentAutomationService API
  slug: gitpod-gitpod-v1-environmentautomationservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.EnvironmentService API from Gitpod — 15 operation(s) for gitpod.v1.environmentservice.
  name: Gitpod.v1.EnvironmentService API
  slug: gitpod-gitpod-v1-environmentservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: ErrorsService provides endpoints for clients to report errors that will be sent to error reporting systems.
  name: Gitpod.v1.ErrorsService API
  slug: gitpod-gitpod-v1-errorsservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.EventService API from Gitpod — 2 operation(s) for gitpod.v1.eventservice.
  name: Gitpod.v1.EventService API
  slug: gitpod-gitpod-v1-eventservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.GatewayService API from Gitpod — 1 operation(s) for gitpod.v1.gatewayservice.
  name: Gitpod.v1.GatewayService API
  slug: gitpod-gitpod-v1-gatewayservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.GroupService API from Gitpod — 14 operation(s) for gitpod.v1.groupservice.
  name: Gitpod.v1.GroupService API
  slug: gitpod-gitpod-v1-groupservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.IdentityService API from Gitpod — 3 operation(s) for gitpod.v1.identityservice.
  name: Gitpod.v1.IdentityService API
  slug: gitpod-gitpod-v1-identityservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: InsightsService provides AI code attribution analytics for projects. The CLI reports per-commit co-author data from git history, and the dashboard reads aggregated stats.
  name: Gitpod.v1.InsightsService API
  slug: gitpod-gitpod-v1-insightsservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.IntegrationService API from Gitpod — 11 operation(s) for gitpod.v1.integrationservice.
  name: Gitpod.v1.IntegrationService API
  slug: gitpod-gitpod-v1-integrationservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: NotificationService manages in-app notifications for users.
  name: Gitpod.v1.NotificationService API
  slug: gitpod-gitpod-v1-notificationservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: OnaIntelligenceService manages organization-level LLM configurations for Ona Intelligence. This service is restricted to Ona employees with the OnaIntelligenceAdmin role.
  name: Gitpod.v1.OnaIntelligenceService API
  slug: gitpod-gitpod-v1-onaintelligenceservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.OrganizationService API from Gitpod — 39 operation(s) for gitpod.v1.organizationservice.
  name: Gitpod.v1.OrganizationService API
  slug: gitpod-gitpod-v1-organizationservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: PrebuildService manages prebuilds for projects to enable faster environment startup times. Prebuilds create snapshots of environments that can be used to provision new environments quickly.
  name: Gitpod.v1.PrebuildService API
  slug: gitpod-gitpod-v1-prebuildservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.ProjectService API from Gitpod — 15 operation(s) for gitpod.v1.projectservice.
  name: Gitpod.v1.ProjectService API
  slug: gitpod-gitpod-v1-projectservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.RunnerConfigurationService API from Gitpod — 21 operation(s) for gitpod.v1.runnerconfigurationservice.
  name: Gitpod.v1.RunnerConfigurationService API
  slug: gitpod-gitpod-v1-runnerconfigurationservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: RunnerInteractionService provides a way for the backend to interact with environment runners.
  name: Gitpod.v1.RunnerInteractionService API
  slug: gitpod-gitpod-v1-runnerinteractionservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.RunnerManagerService API from Gitpod — 6 operation(s) for gitpod.v1.runnermanagerservice.
  name: Gitpod.v1.RunnerManagerService API
  slug: gitpod-gitpod-v1-runnermanagerservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.RunnerService API from Gitpod — 16 operation(s) for gitpod.v1.runnerservice.
  name: Gitpod.v1.RunnerService API
  slug: gitpod-gitpod-v1-runnerservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.SecretService API from Gitpod — 5 operation(s) for gitpod.v1.secretservice.
  name: Gitpod.v1.SecretService API
  slug: gitpod-gitpod-v1-secretservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.ServiceAccountService API from Gitpod — 10 operation(s) for gitpod.v1.serviceaccountservice.
  name: Gitpod.v1.ServiceAccountService API
  slug: gitpod-gitpod-v1-serviceaccountservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.SessionService API from Gitpod — 9 operation(s) for gitpod.v1.sessionservice.
  name: Gitpod.v1.SessionService API
  slug: gitpod-gitpod-v1-sessionservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: TeamService manages teams and team memberships within an organization. A team is an organizational unit that users can belong to. Each user can belong to at most one team per organization.
  name: Gitpod.v1.TeamService API
  slug: gitpod-gitpod-v1-teamservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: UsageService provides usage information about environments, users, and projects.
  name: Gitpod.v1.UsageService API
  slug: gitpod-gitpod-v1-usageservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.UserService API from Gitpod — 14 operation(s) for gitpod.v1.userservice.
  name: Gitpod.v1.UserService API
  slug: gitpod-gitpod-v1-userservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.WebhookService API from Gitpod — 8 operation(s) for gitpod.v1.webhookservice.
  name: Gitpod.v1.WebhookService API
  slug: gitpod-gitpod-v1-webhookservice-api
- baseURL: https://api.gitpod.io
  baseurl_source: declared
  description: The gitpod.v1.WorkflowService API from Gitpod — 16 operation(s) for gitpod.v1.workflowservice.
  name: Gitpod.v1.WorkflowService API
  slug: gitpod-gitpod-v1-workflowservice-api
artifact_total: 83
collections:
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService API
  slug: open-gitpod-gitpod-v1-accountservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.AgentSecurityService API
  slug: open-gitpod-gitpod-v1-agentsecurityservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.AgentService API
  slug: open-gitpod-gitpod-v1-agentservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.BillingService API
  slug: open-gitpod-gitpod-v1-billingservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.EditorService API
  slug: open-gitpod-gitpod-v1-editorservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.EnvironmentAutomationService API
  slug: open-gitpod-gitpod-v1-environmentautomationservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.EnvironmentService API
  slug: open-gitpod-gitpod-v1-environmentservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.ErrorsService API
  slug: open-gitpod-gitpod-v1-errorsservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.EventService API
  slug: open-gitpod-gitpod-v1-eventservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.GatewayService API
  slug: open-gitpod-gitpod-v1-gatewayservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.GroupService API
  slug: open-gitpod-gitpod-v1-groupservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.IdentityService API
  slug: open-gitpod-gitpod-v1-identityservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.InsightsService API
  slug: open-gitpod-gitpod-v1-insightsservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.IntegrationService API
  slug: open-gitpod-gitpod-v1-integrationservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.NotificationService API
  slug: open-gitpod-gitpod-v1-notificationservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.OnaIntelligenceService API
  slug: open-gitpod-gitpod-v1-onaintelligenceservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.OrganizationService API
  slug: open-gitpod-gitpod-v1-organizationservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.PrebuildService API
  slug: open-gitpod-gitpod-v1-prebuildservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.ProjectService API
  slug: open-gitpod-gitpod-v1-projectservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.RunnerConfigurationService API
  slug: open-gitpod-gitpod-v1-runnerconfigurationservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.RunnerInteractionService API
  slug: open-gitpod-gitpod-v1-runnerinteractionservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.RunnerManagerService API
  slug: open-gitpod-gitpod-v1-runnermanagerservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.RunnerService API
  slug: open-gitpod-gitpod-v1-runnerservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.SecretService API
  slug: open-gitpod-gitpod-v1-secretservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.ServiceAccountService API
  slug: open-gitpod-gitpod-v1-serviceaccountservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.SessionService API
  slug: open-gitpod-gitpod-v1-sessionservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.TeamService API
  slug: open-gitpod-gitpod-v1-teamservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.UsageService API
  slug: open-gitpod-gitpod-v1-usageservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.UserService API
  slug: open-gitpod-gitpod-v1-userservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.WebhookService API
  slug: open-gitpod-gitpod-v1-webhookservice-api
- collection_type: open
  name: gitpod.v1 gitpod.v1.AccountService gitpod.v1.WorkflowService API
  slug: open-gitpod-gitpod-v1-workflowservice-api
common:
- group: other
  href: https://artifacts.apis.io/gitpod/capabilities/gitpod-capability-edges.yml
  title: Gitpod Business Capability Map
  type: CapabilityMap
  url: capabilities/gitpod-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gitpod/agentic-access/gitpod-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitpod-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitpod/security/gitpod-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gitpod-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gitpod/security/gitpod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitpod-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitpod/authentication/gitpod-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitpod-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gitpod.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.gitpod.io/docs/references/gitpod-public-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitpod-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gitpod/
- group: company
  title: ''
  type: Blog
  url: https://www.gitpod.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gitpod.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitpod.io/
- group: other
  title: ''
  type: X
  url: https://x.com/gitpod
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gitpod.io/changelog
- group: build
  title: ''
  type: SDKTypeScript
  url: https://github.com/gitpod-io/gitpod-sdk-typescript
- group: build
  title: ''
  type: SDKPython
  url: https://github.com/gitpod-io/gitpod-sdk-python
- group: build
  title: ''
  type: SDKGo
  url: https://github.com/gitpod-io/gitpod-sdk-go
- group: commercial
  href: https://artifacts.apis.io/gitpod/plans/gitpod-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitpod-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gitpod/rate-limits/gitpod-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitpod-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitpod/finops/gitpod-finops.yml
  title: ''
  type: FinOps
  url: finops/gitpod-finops.yml
- group: design
  href: https://artifacts.apis.io/gitpod/vocabulary/gitpod-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitpod-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gitpod/json-ld/gitpod-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/gitpod-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitpod-io/memo
created: '2026-06-12'
description: Gitpod is a cloud development environment platform that provides on-demand, ephemeral workspaces spun up from git repositories, enabling developers to write, review, and ship code from any device without local setup. Originally focused on browser-based IDEs, the platform evolved into Gitpod Flex, offering REST APIs and SDKs for workspace lifecycle management, environment automation, and organization administration. The Gitpod API supports TypeScript, Python, and Go SDKs and uses bearer token authentication via API keys. In September 2025 Gitpod rebranded to Ona, shifting focus to AI software engineering agents built on top of its secure, isolated environment infrastructure.
examples:
- key_count: 5
  name: Gitpod Create Environment Example
  slug: gitpod-create-environment-example
- key_count: 5
  name: Gitpod Create Organization Example
  slug: gitpod-create-organization-example
- key_count: 5
  name: Gitpod Get Environment Example
  slug: gitpod-get-environment-example
- key_count: 5
  name: Gitpod List Environments Example
  slug: gitpod-list-environments-example
- key_count: 4
  name: Gitpod List Organizations Example
  slug: gitpod-list-organizations-example
finops:
- has_sources: true
  method: generated
  name: Gitpod Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: gitpod-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitpod.png
json_schemas:
- name: Account
  property_count: 10
  slug: gitpod-account
- name: Environment
  property_count: 4
  slug: gitpod-environment
- name: Organization
  property_count: 6
  slug: gitpod-organization
- name: Project
  property_count: 12
  slug: gitpod-project
jsonld:
- class_count: 42
  name: Gitpod Context
  property_count: 2
  slug: gitpod-context
layout: provider
modified: '2026-09-16'
name: Gitpod
nav: Providers
network: true
overview: 'Gitpod publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Gitpod.v1.AccountService API, Gitpod.v1.AgentSecurityService API, Gitpod.v1.AgentService API, and 31 more. Tagged areas include Developer Tools, Cloud Development Environments, Workspace, AI Agents, and DevOps.


  The Gitpod catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gitpod''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 18 more developer resources.'
plans:
- name: Gitpod Plans Pricing
  plan_count: 2
  slug: gitpod-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Gitpod Rate Limits
  slug: gitpod-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gitpod — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: gitpod-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 23.5
    contract_quality: 59.4
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/gitpod/gitpod-2026-06-20T181852.png
security:
- kind: authentication
  name: Gitpod Authentication
  slug: gitpod-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gitpod Domain Security
  slug: gitpod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gitpod Trust Center
  slug: gitpod-trust-center
  summary_line: SOC 2, GDPR
slug: gitpod
tags:
- Developer Tools
- Cloud Development Environments
- Workspace
- AI Agents
- DevOps
website: https://www.gitpod.io
---
