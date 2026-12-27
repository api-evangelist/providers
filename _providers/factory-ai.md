---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 130
  human_in_the_loop: 2
  name: Factory Agentic Access
  operation_count: 266
  slug: factory-ai-agentic-access
  summary_line: 266 operations · 130 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: TypeScript SDK for building, invoking, and orchestrating Droids. Public source on GitHub at Factory-AI/droid-sdk-typescript.
  name: Factory Droid SDK (TypeScript)
  slug: droid-sdk
- description: Terminal-based interface for running Droids interactively or via Droid Exec for non-interactive CI/CD workflows. Installed via curl install script from app.factory.ai/cli.
  name: Factory Droid CLI
  slug: droid-cli
- description: Official GitHub Action for invoking Droids inside CI pipelines for automated code review, PR generation, and other agentic tasks.
  name: Factory Droid GitHub Action
  slug: droid-action
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Authentication API from Factory, for authentication.
  name: Factory Authentication API
  slug: factory-ai-authentication-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Automations API from Factory, for automations.
  name: Factory Automations API
  slug: factory-ai-automations-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Computers API from Factory, for computers.
  name: Factory Computers API
  slug: factory-ai-computers-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Droid API from Factory, for droid.
  name: Factory Droid API
  slug: factory-ai-droid-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Environments API from Factory, for environments.
  name: Factory Environments API
  slug: factory-ai-environments-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Health API from Factory, for health.
  name: Factory Health API
  slug: factory-ai-health-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Integrations API from Factory, for integrations.
  name: Factory Integrations API
  slug: factory-ai-integrations-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Machine Templates API from Factory, for machine templates.
  name: Factory Machine Templates API
  slug: factory-ai-machine-templates-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Organization API from Factory, for organization.
  name: Factory Organization API
  slug: factory-ai-organization-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Readiness Reports API from Factory, for readiness reports.
  name: Factory Readiness Reports API
  slug: factory-ai-readiness-reports-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Service Accounts API from Factory, for service accounts.
  name: Factory Service Accounts API
  slug: factory-ai-service-accounts-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Sessions API from Factory, for sessions.
  name: Factory Sessions API
  slug: factory-ai-sessions-api
- baseURL: https://api.factory.ai/
  baseurl_source: declared
  description: The Wiki API from Factory, for wiki.
  name: Factory Wiki API
  slug: factory-ai-wiki-api
artifact_total: 104
common:
- group: agent
  href: https://artifacts.apis.io/factory-ai/agentic-access/factory-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factory-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/factory-ai/rules/factory-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/factory-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/factory-ai/json-ld/factory-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/factory-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/factory-ai/vocabulary/factory-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/factory-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/factory-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/factory-ai/data-model/factory-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/factory-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/factory-ai/cli/factory-ai-cli.yml
  title: ''
  type: CLI
  url: cli/factory-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/factory-ai/changelog/factory-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/factory-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://factory.com/security
- group: auth
  href: https://artifacts.apis.io/factory-ai/authentication/factory-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/factory-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/factory-ai/lifecycle/factory-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/factory-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/factory-ai/lifecycle/factory-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/factory-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/factory-ai/errors/factory-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factory-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factory-ai/conformance/factory-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factory-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/factory-ai/llms/factory-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factory-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/factory-ai/hosts/factory-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factory-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/factory-ai/integrations/factory-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/factory-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/factory-ai/vendors/factory-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/factory-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.factory.ai/
- group: auth
  title: ''
  type: Security
  url: https://factory.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://factory.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.factory.com/factory-app/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.factory.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/factory-ai/plans/factory-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factory-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/factory-ai/rate-limits/factory-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factory-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/factory-ai/finops/factory-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/factory-ai-finops.yml
- group: auth
  href: https://artifacts.apis.io/factory-ai/security/factory-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/factory-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/factory-ai/security/factory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factory.ai
- group: start
  title: ''
  type: Portal
  url: https://app.factory.ai/
- group: start
  title: ''
  type: Signup
  url: https://app.factory.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.factory.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.factory.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.factory.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://factory.ai/pricing
- group: other
  title: ''
  type: Enterprise
  url: https://factory.ai/enterprise
- group: operate
  title: ''
  type: Contact
  url: https://factory.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://factory.ai/news
- group: other
  title: ''
  type: CaseStudies
  url: https://factory.ai/news#case-studies
- group: company
  title: ''
  type: Careers
  url: https://factory.ai/company#careers
- group: other
  title: ''
  type: OpenSource
  url: https://factory.ai/oss
- group: other
  title: ''
  type: Research
  url: https://factory.ai/science
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factory.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factory.ai/terms
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://factory.ai/sla
- group: other
  title: ''
  type: DPA
  url: https://factory.ai/dpa
- group: other
  title: ''
  type: BAA
  url: https://factory.ai/baa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Factory-AI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Factory-AI/factory
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Factory-AI/droid-sdk-typescript
- group: build
  title: ''
  type: Plugins
  url: https://github.com/Factory-AI/factory-plugins
- group: build
  title: ''
  type: Plugin
  url: https://github.com/Factory-AI/eslint-plugin
- group: build
  title: ''
  type: Examples
  url: https://github.com/Factory-AI/examples
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/FactoryAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/factory-hq/
- group: commercial
  href: https://artifacts.apis.io/factory-ai/terms/factory-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/factory-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/factory-ai/compliance/factory-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/factory-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/factory-ai/eligibility/factory-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/factory-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/factory-ai/ai-preferences/factory-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/factory-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/factory-ai/data-license/factory-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/factory-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/factory-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/factory-ai/factory-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/factory-ai/cursed-plugins
created: '2026-05-23'
description: Factory is an agent-native software development platform whose Droids act as autonomous AI engineers that plan, execute, and maintain code work across CLI, desktop app, IDE plugins, and cloud. The product is B2B sales-led with a public Droid SDK (TypeScript), Droid Exec for CI/CD, a plugin marketplace, and MCP support. No public REST API surface is documented as of May 2026 - integration happens through the Droid CLI, SDK, and Droid GitHub Action.
features:
- Droid CLI for interactive agent-pair programming
- Droid Exec for non-interactive CI/CD agent runs
- Desktop Factory App connecting Droids to local machines
- Droid Computers - Factory-managed persistent cloud machines
- Factory Missions for multi-step structured workflows
- Custom Droids with dedicated prompts and models
- AGENTS.md repository conventions
- Reusable Skills and team-shared Plugins
- Local code review via /review workflow
- Agent-readiness scoring for repositories
- Model Context Protocol (MCP) integration
- Bring Your Own Key (BYOK) for OpenAI, Anthropic, Google, others
- IDE plugins for VS Code, JetBrains, Zed
- Slack and Linear integrations
- Cloud Templates for pre-configured dev environments
- GPT-5, Claude Opus/Sonnet, Gemini frontier model support
- Pricing Pro $20, Plus $100, Max $200, Team and Enterprise tiers
- Enterprise SSO, SAML/SCIM, Zero Data Retention, on-prem deploy
finops:
- has_sources: false
  method: generated
  name: Factory Finops
  primary_unit: ''
  service_category: API
  slug: factory-ai-finops
  template: true
image: https://factory.ai/og-image.png
json_schemas:
- name: BulkCreateComputers201ResponseBody
  property_count: 3
  slug: factory-ai-bulk-create-computers201-response-body
- name: CreateAutomationRequestBody
  property_count: 27
  slug: factory-ai-create-automation-request-body
- name: CreateAutomation201ResponseBody
  property_count: 48
  slug: factory-ai-create-automation201-response-body
- name: CreateComputer200ResponseBody
  property_count: 21
  slug: factory-ai-create-computer200-response-body
- name: CreateComputer201ResponseBody
  property_count: 21
  slug: factory-ai-create-computer201-response-body
- name: CreateEnvironmentRequestBody
  property_count: 6
  slug: factory-ai-create-environment-request-body
- name: CreateMachineTemplateRequestBody
  property_count: 4
  slug: factory-ai-create-machine-template-request-body
- name: CreateMachineTemplate201ResponseBody
  property_count: 11
  slug: factory-ai-create-machine-template201-response-body
- name: CreateServiceAccount201ResponseBody
  property_count: 1
  slug: factory-ai-create-service-account201-response-body
- name: CreateWikiRunRequestBody
  property_count: 14
  slug: factory-ai-create-wiki-run-request-body
- name: CreateWikiVideoUploadUrlRequestBody
  property_count: 4
  slug: factory-ai-create-wiki-video-upload-url-request-body
- name: CreateWikiVideoUploadUrl200ResponseBody
  property_count: 3
  slug: factory-ai-create-wiki-video-upload-url200-response-body
- name: ExecuteDroidTurnRequestBody
  property_count: 4
  slug: factory-ai-execute-droid-turn-request-body
- name: ExecuteDroidTurn202ResponseBody
  property_count: 3
  slug: factory-ai-execute-droid-turn202-response-body
- name: GetAutomation200ResponseBody
  property_count: 47
  slug: factory-ai-get-automation200-response-body
- name: GetBillingTokenLimits200ResponseBody
  property_count: 7
  slug: factory-ai-get-billing-token-limits200-response-body
- name: GetComputerByName200ResponseBody
  property_count: 21
  slug: factory-ai-get-computer-by-name200-response-body
- name: GetComputer200ResponseBody
  property_count: 21
  slug: factory-ai-get-computer200-response-body
- name: GetEnvironment200ResponseBody
  property_count: 17
  slug: factory-ai-get-environment200-response-body
- name: GetHealth200ResponseBody
  property_count: 6
  slug: factory-ai-get-health200-response-body
- name: GetMachineTemplate200ResponseBody
  property_count: 11
  slug: factory-ai-get-machine-template200-response-body
- name: GetMessage200ResponseBody
  property_count: 50
  slug: factory-ai-get-message200-response-body
- name: GetMessages200ResponseBody
  property_count: 2
  slug: factory-ai-get-messages200-response-body
- name: GetReadinessReport200ResponseBody
  property_count: 14
  slug: factory-ai-get-readiness-report200-response-body
- name: GetSession200ResponseBody
  property_count: 14
  slug: factory-ai-get-session200-response-body
- name: GetWhoami200ResponseBody
  property_count: 8
  slug: factory-ai-get-whoami200-response-body
- name: GetWikiRun200ResponseBody
  property_count: 17
  slug: factory-ai-get-wiki-run200-response-body
- name: ListAutomations200ResponseBody
  property_count: 1
  slug: factory-ai-list-automations200-response-body
- name: ListComputers200ResponseBody
  property_count: 1
  slug: factory-ai-list-computers200-response-body
- name: ListEnterpriseControlChangeHistory200ResponseBody
  property_count: 2
  slug: factory-ai-list-enterprise-control-change-history200-response-body
- name: ListEnvironmentBuildStatuses200ResponseBody
  property_count: 1
  slug: factory-ai-list-environment-build-statuses200-response-body
- name: ListEnvironmentSources200ResponseBody
  property_count: 2
  slug: factory-ai-list-environment-sources200-response-body
- name: ListEnvironments200ResponseBody
  property_count: 3
  slug: factory-ai-list-environments200-response-body
- name: ListMachineTemplates200ResponseBody
  property_count: 2
  slug: factory-ai-list-machine-templates200-response-body
- name: ListOrganizationApiKeys200ResponseBody
  property_count: 2
  slug: factory-ai-list-organization-api-keys200-response-body
- name: ListOrganizationAuditEvents200ResponseBody
  property_count: 5
  slug: factory-ai-list-organization-audit-events200-response-body
- name: ListOrganizationUsers200ResponseBody
  property_count: 2
  slug: factory-ai-list-organization-users200-response-body
- name: ListReadinessReports200ResponseBody
  property_count: 2
  slug: factory-ai-list-readiness-reports200-response-body
- name: ListServiceAccountApiKeys200ResponseBody
  property_count: 1
  slug: factory-ai-list-service-account-api-keys200-response-body
- name: ListServiceAccountGitCredentials200ResponseBody
  property_count: 3
  slug: factory-ai-list-service-account-git-credentials200-response-body
- name: ListServiceAccounts200ResponseBody
  property_count: 1
  slug: factory-ai-list-service-accounts200-response-body
- name: ListSessionElicitations200ResponseBody
  property_count: 1
  slug: factory-ai-list-session-elicitations200-response-body
- name: ListSessions200ResponseBody
  property_count: 2
  slug: factory-ai-list-sessions200-response-body
- name: ListUserOrganizations200ResponseBody
  property_count: 1
  slug: factory-ai-list-user-organizations200-response-body
- name: ListWikiRunHistory200ResponseBody
  property_count: 1
  slug: factory-ai-list-wiki-run-history200-response-body
- name: ListWikiRuns200ResponseBody
  property_count: 1
  slug: factory-ai-list-wiki-runs200-response-body
- name: ListWorkstreams200ResponseBody
  property_count: 2
  slug: factory-ai-list-workstreams200-response-body
- name: OpenCiWorkflowPullRequestRequestBody
  property_count: 9
  slug: factory-ai-open-ci-workflow-pull-request-request-body
- name: RecordRemoteDelegationEventRequestBody
  property_count: 4
  slug: factory-ai-record-remote-delegation-event-request-body
- name: RecordRemoteDelegationEvent200ResponseBody
  property_count: 3
  slug: factory-ai-record-remote-delegation-event200-response-body
- name: ScanCiRepositories200ResponseBody
  property_count: 4
  slug: factory-ai-scan-ci-repositories200-response-body
- name: SetServiceAccountGitCredential201ResponseBody
  property_count: 1
  slug: factory-ai-set-service-account-git-credential201-response-body
- name: UpdateComputerAccessRequestBody
  property_count: 2
  slug: factory-ai-update-computer-access-request-body
- name: UpdateEnvironmentRequestBody
  property_count: 4
  slug: factory-ai-update-environment-request-body
- name: UpdateMachineTemplateRequestBody
  property_count: 3
  slug: factory-ai-update-machine-template-request-body
- name: UpdateMachineTemplate200ResponseBody
  property_count: 11
  slug: factory-ai-update-machine-template200-response-body
- name: VerifyActAsGrant200ResponseBody
  property_count: 5
  slug: factory-ai-verify-act-as-grant200-response-body
jsonld:
- class_count: 120
  name: Factory Ai Context
  property_count: 313
  slug: factory-ai-context
layout: provider
modified: '2026-05-23'
name: Factory
nav: Providers
network: true
overview: 'Factory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authentication API, Automations API, Computers API, and 13 more. Tagged areas include Artificial Intelligence, Agents, Autonomous, Developer Tools, and Software Engineering.


  The Factory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Factory''s developer surface includes CLI, changelog, authentication, getting-started guide, API reference, developer portal, signup flow, and 56 more developer resources.'
plans:
- name: Factory Plans Pricing
  plan_count: 1
  slug: factory-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Factory Rate Limits
  slug: factory-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Factory API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: factory-ai-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.01
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 62.2
    discoverability: 57.1
    operational_transparency: 59.5
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/factory-ai/factory-ai-2026-06-20T181010.png
security:
- kind: authentication
  name: Factory Authentication
  slug: factory-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Factory Domain Security
  slug: factory-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Factory Trust Center
  slug: factory-ai-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: factory-ai-create-and-run-automation
  slug: factory-ai-create-and-run-automation
  url: https://artifacts.apis.io/factory-ai/skills/factory-ai-create-and-run-automation.md
- name: factory-ai-create-service-account
  slug: factory-ai-create-service-account
  url: https://artifacts.apis.io/factory-ai/skills/factory-ai-create-service-account.md
- name: factory-ai-create-session-and-send-message
  slug: factory-ai-create-session-and-send-message
  url: https://artifacts.apis.io/factory-ai/skills/factory-ai-create-session-and-send-message.md
- name: factory-ai-manage-organization-users
  slug: factory-ai-manage-organization-users
  url: https://artifacts.apis.io/factory-ai/skills/factory-ai-manage-organization-users.md
slug: factory-ai
tags:
- Artificial Intelligence
- Agents
- Autonomous
- Developer Tools
- Software Engineering
- Code Generation
- DevOps
website: https://factory.ai
---
