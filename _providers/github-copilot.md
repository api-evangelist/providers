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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 43
  human_in_the_loop: 1
  name: GitHub Copilot Agentic Access
  operation_count: 92
  slug: github-copilot-agentic-access
  summary_line: 92 operations · 43 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: API for GitHub Copilot Chat interactions and conversations.
  name: GitHub Copilot Chat API
  slug: github-copilot-chat-api
- description: Platform for building Copilot Extensions that integrate third-party tools, services, and custom agents into GitHub Copilot Chat, using GitHub Apps with agent or skillset configurations.
  name: GitHub Copilot Extensions API
  slug: github-copilot-extensions-api
- description: Autonomous coding agent that works in the background to complete tasks, spinning up secure development environments powered by GitHub Actions to explore code, make changes, run tests, and open pull re
  name: GitHub Copilot Coding Agent
  slug: github-copilot-coding-agent
- description: AI-powered code review agent that analyzes pull requests for issues, suggests fixes, and provides feedback across any programming language with agentic context gathering capabilities.
  name: GitHub Copilot Code Review
  slug: github-copilot-code-review
- description: GitHub official Model Context Protocol server that enables AI tools to interact with GitHub repositories, issues, pull requests, and other resources through a standardized protocol.
  name: GitHub MCP Server
  slug: github-mcp-server
- description: Configuration system for providing repository-level, path-specific, and organization-level custom instructions to guide Copilot behavior, code style, and response formatting.
  name: GitHub Copilot Custom Instructions
  slug: github-copilot-custom-instructions
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Endpoints to manage Copilot using the REST API.
  name: GitHub Copilot Copilot API
  phrasing_intents:
  - id: copilot/copilot-enterprise-one-day-usage-metrics
    intent: Download a Copilot usage report for one day
    question: Can I download the Copilot usage report for a single day?
  - id: copilot/copilot-enterprise-usage-metrics
    intent: Download the latest 28-day Copilot usage report
    question: Where can I get the most recent 28-day Copilot usage report for my enterprise?
  - id: copilot/copilot-enterprise-repos-one-day-report
    intent: Download the per-repository Copilot report for one day
    question: Can I see per-repository Copilot usage for a single day?
  - id: copilot/copilot-enterprise-user-teams-one-day-report
    intent: Download the user-team Copilot report for one day
    question: Can I see which user-team pairs joined Copilot on a given day?
  - id: copilot/copilot-users-one-day-usage-metrics
    intent: Download a user-level Copilot report for one day
    question: Can I get user-level Copilot usage for a single day?
  - id: copilot/copilot-users-usage-metrics
    intent: Download the latest 28-day user-level Copilot report
    question: Where can I get the most recent 28-day user-level Copilot report?
  - id: copilot/get-enterprise-code-review-policy
    intent: Get the enterprise Copilot code review policy
    question: Is Copilot code review enabled across my enterprise?
  - id: copilot/set-enterprise-code-review-policy
    intent: Set the enterprise Copilot code review policy
    question: Can I turn on Copilot code review for the whole enterprise?
  phrasing_ops: 44
  slug: github-copilot-copilot-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Endpoints to manage Copilot Spaces using the REST API.
  name: GitHub Copilot Copilot Spaces API
  phrasing_intents:
  - id: copilot-spaces/list-for-org
    intent: List an organization's Copilot Spaces
    question: Which Copilot Spaces does my organization own?
  - id: copilot-spaces/create-for-org
    intent: Create an organization Copilot Space
    question: How do I create a shared Copilot Space for my organization?
  - id: copilot-spaces/get-for-org
    intent: Get an organization Copilot Space
    question: What are the details of one specific Copilot Space in my organization?
  - id: copilot-spaces/update-for-org
    intent: Update an organization Copilot Space
    question: How do I rename an existing organization Copilot Space?
  - id: copilot-spaces/delete-for-org
    intent: Delete an organization Copilot Space
    question: How do I permanently delete a Copilot Space my organization owns?
  - id: copilot-spaces/list-collaborators-for-org
    intent: List collaborators on an organization Copilot Space
    question: Who has access to a particular Copilot Space in my organization?
  - id: copilot-spaces/add-collaborator-for-org
    intent: Add a collaborator to an organization Copilot Space
    question: How do I invite a teammate to an organization Copilot Space?
  - id: copilot-spaces/update-collaborator-for-org
    intent: Set a collaborator's role in an organization space
    question: How do I give a user or team access to an organization Copilot Space?
  phrasing_ops: 28
  slug: github-copilot-copilot-spaces-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: The merge-queue API from GitHub Copilot — 0 operation(s) for merge-queue.
  name: GitHub Copilot Merge Queue API
  slug: github-copilot-merge-queue-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Interact with GitHub Pull Requests.
  name: GitHub Copilot Pulls API
  phrasing_intents:
  - id: pulls/request-copilot-code-review
    intent: Request a Copilot code review for a pull request
    question: How do I ask Copilot to review a pull request?
  phrasing_ops: 1
  slug: github-copilot-pulls-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Organization-level Copilot billing and subscription information
  name: GitHub Copilot Copilot Billing API
  slug: github-copilot-copilot-billing-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Manage content exclusion path rules for organizations
  name: GitHub Copilot Copilot Content Exclusion API
  slug: github-copilot-copilot-content-exclusion-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Aggregated Copilot usage metrics by organization and team
  name: GitHub Copilot Copilot Metrics API
  slug: github-copilot-copilot-metrics-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Seat assignment management for organizations
  name: GitHub Copilot Copilot Seats API
  slug: github-copilot-copilot-seats-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Downloadable usage metrics reports for enterprises and organizations
  name: GitHub Copilot Copilot Usage Reports API
  slug: github-copilot-copilot-usage-reports-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Add and remove individual users and teams from Copilot subscriptions
  name: GitHub Copilot Copilot User Management API
  slug: github-copilot-copilot-user-management-api
arazzos:
- description: List all Copilot seat assignments for an organization and drill into the first seat's details.
  name: GitHub Copilot Audit Seat Assignments
  slug: github-copilot-audit-seats-workflow
- description: List current seats, set seats to pending cancellation for selected users, and confirm the updated billing breakdown.
  name: GitHub Copilot Deprovision Seats for Users
  slug: github-copilot-deprovision-users-workflow
- description: Fetch the latest 28-day enterprise usage report, then the daily enterprise and user-level usage reports for a specific day.
  name: GitHub Copilot Enterprise Metrics Report
  slug: github-copilot-enterprise-metrics-report-workflow
- description: Pull aggregated organization Copilot metrics, then fetch the latest 28-day org and user-level usage report links.
  name: GitHub Copilot Organization Metrics Report
  slug: github-copilot-org-metrics-report-workflow
- description: Confirm organization billing capacity, assign Copilot seats to whole teams, and read back the updated seat breakdown.
  name: GitHub Copilot Provision Seats for Teams
  slug: github-copilot-provision-teams-workflow
- description: Check organization billing capacity, assign Copilot seats to selected users, and verify a seat was granted.
  name: GitHub Copilot Provision Seats for Users
  slug: github-copilot-provision-users-workflow
- description: Pull organization-wide Copilot metrics, then drill into a specific team's aggregated metrics.
  name: GitHub Copilot Team Metrics Report
  slug: github-copilot-team-metrics-report-workflow
artifact_total: 208
asyncapis:
- description: ''
  name: Github Copilot Webhooks
  slug: github-copilot-webhooks
collections:
- collection_type: postman
  name: GitHub Copilot REST API
  slug: postman-github-copilot
- collection_type: open
  name: GitHub Copilot REST Copilot Billing API
  slug: open-github-copilot-copilot-billing-api
- collection_type: open
  name: GitHub Copilot REST Copilot Billing Copilot Content Exclusion API
  slug: open-github-copilot-copilot-content-exclusion-api
- collection_type: open
  name: GitHub Copilot REST Copilot Billing Copilot Metrics API
  slug: open-github-copilot-copilot-metrics-api
- collection_type: open
  name: GitHub Copilot REST Copilot Billing Copilot Seats API
  slug: open-github-copilot-copilot-seats-api
- collection_type: open
  name: GitHub Copilot REST Copilot Billing Copilot Usage Reports API
  slug: open-github-copilot-copilot-usage-reports-api
- collection_type: open
  name: GitHub Copilot REST Copilot Billing Copilot User Management API
  slug: open-github-copilot-copilot-user-management-api
- collection_type: open
  name: GitHub Copilot REST API
  slug: open-github-copilot
common:
- group: design
  href: https://artifacts.apis.io/github-copilot/asyncapi/github-copilot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/github-copilot-webhooks.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/features/copilot
- group: operate
  href: https://artifacts.apis.io/github-copilot/rate-limits/github-copilot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/github-copilot-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/rules/github-copilot-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-copilot-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/rules/github-copilot-rules.yml
  title: ''
  type: Spectral
  url: rules/github-copilot-rules.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/rules/github-copilot-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-copilot-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/vocabulary/github-copilot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/github-copilot-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.github.com/en/rest/overview/breaking-changes
- group: other
  href: https://artifacts.apis.io/github-copilot/hosts/github-copilot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/github-copilot-hosts.yml
- group: build
  href: https://artifacts.apis.io/github-copilot/integrations/github-copilot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/github-copilot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/github-copilot/vendors/github-copilot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/github-copilot-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/github-copilot/finops/github-copilot-finops.yml
  title: ''
  type: FinOps
  url: finops/github-copilot-finops.yml
- group: commercial
  href: https://artifacts.apis.io/github-copilot/plans/github-copilot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/github-copilot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/github-copilot/capabilities/github-copilot-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/github-copilot-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/github/github-mcp-server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/github/github-mcp-server/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/github/github-mcp-server/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/github/github-mcp-server/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/github/github-mcp-server/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/github/github-mcp-server/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/github-copilot/agentic-access/github-copilot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/github-copilot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/github-copilot/authentication/github-copilot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/github-copilot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/github-copilot/scopes/github-copilot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/github-copilot-scopes.yml
- group: agent
  href: https://artifacts.apis.io/github-copilot/well-known/github-copilot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/github-copilot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/github-copilot/well-known/github-copilot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/github-copilot-security.txt
- group: agent
  href: https://artifacts.apis.io/github-copilot/mcp/github-copilot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/github-copilot-mcp.yml
- group: other
  href: https://artifacts.apis.io/github-copilot/overlays/github-copilot-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-copilot-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/github-copilot/conformance/github-copilot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/github-copilot-conformance.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/errors/github-copilot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/github-copilot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/lifecycle/github-copilot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/github-copilot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/conventions/github-copilot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/github-copilot-conventions.yml
- group: operate
  href: https://artifacts.apis.io/github-copilot/changelog/github-copilot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/github-copilot-changelog.yml
- group: build
  href: https://artifacts.apis.io/github-copilot/cli/github-copilot-cli.yml
  title: ''
  type: CLI
  url: cli/github-copilot-cli.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/data-model/github-copilot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/github-copilot-data-model.yml
- group: auth
  href: https://artifacts.apis.io/github-copilot/security/github-copilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/github-copilot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/github-copilot/security/github-copilot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/github-copilot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/github-copilot/security/github-copilot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/github-copilot-trust-center.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/github-copilot/overview
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-audit-seats-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-audit-seats-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-deprovision-users-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-deprovision-users-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-enterprise-metrics-report-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-enterprise-metrics-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-org-metrics-report-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-org-metrics-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-provision-teams-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-provision-teams-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-provision-users-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-provision-users-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-copilot/arazzo/github-copilot-team-metrics-report-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-copilot-team-metrics-report-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://github.com/features/copilot
- group: operate
  title: ''
  type: StatusPage
  url: https://www.githubstatus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/copilot/quickstart
- group: company
  title: ''
  type: Blog
  url: https://github.blog/tag/github-copilot/
- group: start
  title: ''
  type: Signup
  url: https://github.com/github-copilot/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/features/copilot/plans
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.blog/changelog/label/copilot/
- group: operate
  title: ''
  type: Support
  url: https://support.github.com
- group: build
  title: ''
  type: SDKs
  url: https://github.com/github/copilot-sdk
- group: auth
  title: ''
  type: TrustCenter
  url: https://copilot.github.trust.page/
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.github.com/en/rest/overview/rate-limits-for-the-rest-api
- group: auth
  title: ''
  type: Authentication
  url: https://docs.github.com/en/rest/authentication
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/github/rest-api-description
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com/en/copilot
- group: other
  title: ''
  type: Marketplace
  url: https://github.com/marketplace?type=apps&copilot_app=true
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.github.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/github-copilot/terms/github-copilot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/github-copilot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/github-copilot/privacy/github-copilot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/github-copilot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/github-copilot/compliance/github-copilot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/github-copilot-compliance.yml
- group: other
  href: https://artifacts.apis.io/github-copilot/eligibility/github-copilot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/github-copilot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/github-copilot/ai-preferences/github-copilot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/github-copilot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/github-copilot/data-license/github-copilot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/github-copilot-data-license.yml
created: '2024'
description: APIs and resources for GitHub Copilot, an AI pair programmer that helps you write code faster.
examples:
- key_count: 6
  name: GitHub Copilot Addteamstocopilotsubscription Example
  slug: github-copilot-addteamstocopilotsubscription-example
- key_count: 6
  name: GitHub Copilot Adduserstocopilotsubscription Example
  slug: github-copilot-adduserstocopilotsubscription-example
- key_count: 3
  name: GitHub Copilot Code Completions Editor Example
  slug: github-copilot-code-completions-editor-example
- key_count: 6
  name: GitHub Copilot Code Completions Language Metrics Example
  slug: github-copilot-code-completions-language-metrics-example
- key_count: 5
  name: GitHub Copilot Code Completions Model Example
  slug: github-copilot-code-completions-model-example
- key_count: 0
  name: GitHub Copilot Content Exclusion Rules Example
  slug: github-copilot-content-exclusion-rules-example
- key_count: 6
  name: GitHub Copilot Copilot Billing Info Example
  slug: github-copilot-copilot-billing-info-example
- key_count: 2
  name: GitHub Copilot Copilot Dotcom Chat Example
  slug: github-copilot-copilot-dotcom-chat-example
- key_count: 2
  name: GitHub Copilot Copilot Dotcom Pull Requests Example
  slug: github-copilot-copilot-dotcom-pull-requests-example
- key_count: 2
  name: GitHub Copilot Copilot Ide Chat Example
  slug: github-copilot-copilot-ide-chat-example
- key_count: 3
  name: GitHub Copilot Copilot Ide Code Completions Example
  slug: github-copilot-copilot-ide-code-completions-example
- key_count: 7
  name: GitHub Copilot Copilot Metrics Day Example
  slug: github-copilot-copilot-metrics-day-example
- key_count: 9
  name: GitHub Copilot Copilot Seat Detail Example
  slug: github-copilot-copilot-seat-detail-example
- key_count: 2
  name: GitHub Copilot Copilot Seats Response Example
  slug: github-copilot-copilot-seats-response-example
- key_count: 5
  name: GitHub Copilot Dotcom Chat Model Example
  slug: github-copilot-dotcom-chat-model-example
- key_count: 2
  name: GitHub Copilot Error Example
  slug: github-copilot-error-example
- key_count: 6
  name: GitHub Copilot Getcopilotbillingfororganization Example
  slug: github-copilot-getcopilotbillingfororganization-example
- key_count: 6
  name: GitHub Copilot Getcopilotcontentexclusionrules Example
  slug: github-copilot-getcopilotcontentexclusionrules-example
- key_count: 6
  name: GitHub Copilot Getcopilotmetricsfororganization Example
  slug: github-copilot-getcopilotmetricsfororganization-example
- key_count: 6
  name: GitHub Copilot Getcopilotmetricsforteam Example
  slug: github-copilot-getcopilotmetricsforteam-example
- key_count: 6
  name: GitHub Copilot Getcopilotseatforuser Example
  slug: github-copilot-getcopilotseatforuser-example
- key_count: 6
  name: GitHub Copilot Getenterprisecopilotusage28Day Example
  slug: github-copilot-getenterprisecopilotusage28day-example
- key_count: 6
  name: GitHub Copilot Getenterprisecopilotusagedaily Example
  slug: github-copilot-getenterprisecopilotusagedaily-example
- key_count: 6
  name: GitHub Copilot Getenterpriseuserscopilotusage28Day Example
  slug: github-copilot-getenterpriseuserscopilotusage28day-example
- key_count: 6
  name: GitHub Copilot Getenterpriseuserscopilotusagedaily Example
  slug: github-copilot-getenterpriseuserscopilotusagedaily-example
- key_count: 6
  name: GitHub Copilot Getorganizationcopilotusage28Day Example
  slug: github-copilot-getorganizationcopilotusage28day-example
- key_count: 6
  name: GitHub Copilot Getorganizationcopilotusagedaily Example
  slug: github-copilot-getorganizationcopilotusagedaily-example
- key_count: 6
  name: GitHub Copilot Getorganizationuserscopilotusage28Day Example
  slug: github-copilot-getorganizationuserscopilotusage28day-example
- key_count: 6
  name: GitHub Copilot Getorganizationuserscopilotusagedaily Example
  slug: github-copilot-getorganizationuserscopilotusagedaily-example
- key_count: 3
  name: GitHub Copilot Ide Chat Editor Example
  slug: github-copilot-ide-chat-editor-example
- key_count: 7
  name: GitHub Copilot Ide Chat Model Example
  slug: github-copilot-ide-chat-model-example
- key_count: 6
  name: GitHub Copilot Listcopilotseats Example
  slug: github-copilot-listcopilotseats-example
- key_count: 2
  name: GitHub Copilot Metrics Language Summary Example
  slug: github-copilot-metrics-language-summary-example
- key_count: 5
  name: GitHub Copilot Pull Request Model Example
  slug: github-copilot-pull-request-model-example
- key_count: 3
  name: GitHub Copilot Pull Request Repository Example
  slug: github-copilot-pull-request-repository-example
- key_count: 6
  name: GitHub Copilot Removeteamsfromcopilotsubscription Example
  slug: github-copilot-removeteamsfromcopilotsubscription-example
- key_count: 6
  name: GitHub Copilot Removeusersfromcopilotsubscription Example
  slug: github-copilot-removeusersfromcopilotsubscription-example
- key_count: 6
  name: GitHub Copilot Seat Breakdown Example
  slug: github-copilot-seat-breakdown-example
- key_count: 1
  name: GitHub Copilot Seats Cancelled Response Example
  slug: github-copilot-seats-cancelled-response-example
- key_count: 1
  name: GitHub Copilot Seats Created Response Example
  slug: github-copilot-seats-created-response-example
- key_count: 1
  name: GitHub Copilot Selected Teams Request Example
  slug: github-copilot-selected-teams-request-example
- key_count: 1
  name: GitHub Copilot Selected Users Request Example
  slug: github-copilot-selected-users-request-example
- key_count: 6
  name: GitHub Copilot Setcopilotcontentexclusionrules Example
  slug: github-copilot-setcopilotcontentexclusionrules-example
- key_count: 18
  name: GitHub Copilot Simple User Example
  slug: github-copilot-simple-user-example
- key_count: 12
  name: GitHub Copilot Team Example
  slug: github-copilot-team-example
- key_count: 2
  name: GitHub Copilot Usage Report Daily Example
  slug: github-copilot-usage-report-daily-example
- key_count: 3
  name: GitHub Copilot Usage Report28 Day Example
  slug: github-copilot-usage-report28-day-example
features:
- description: AI-powered inline code suggestions that complete lines, functions, and entire blocks as you type in your IDE.
  name: Code Completion
- description: Conversational AI assistant for asking questions about code, generating solutions, and debugging directly in your editor.
  name: Chat
- description: Autonomous agent that explores code, makes changes, runs tests, and opens pull requests from issue assignments.
  name: Coding Agent
- description: AI-powered pull request review that analyzes changes, identifies issues, and suggests fixes across any language.
  name: Code Review
- description: Third-party integrations that extend Copilot Chat with custom tools, services, and domain-specific agents.
  name: Extensions
- description: Repository-level and organization-level configuration to guide Copilot behavior, code style, and conventions.
  name: Custom Instructions
- description: Model Context Protocol server enabling AI tools to interact with GitHub repositories, issues, and pull requests.
  name: MCP Server
- description: Governance controls to specify which files and repositories Copilot can access at organization and enterprise level.
  name: Content Exclusion
- description: Detailed analytics on Copilot adoption, usage patterns, and productivity impact across organizations and enterprises.
  name: Usage Metrics
- description: Programmatic management of Copilot seat assignments, billing, and subscription details for organizations and teams.
  name: Seat Management
finops:
- has_sources: true
  method: derived
  name: GitHub Copilot Finops
  primary_unit: user
  service_category: ''
  slug: github-copilot-finops
  template: false
image: https://github.githubassets.com/images/modules/site/copilot/copilot-logo.png
integrations:
- description: Full Copilot integration in VS Code including code completion, chat, code review, and MCP support.
  name: Visual Studio Code
- description: Copilot code completion and chat support across IntelliJ, PyCharm, WebStorm, and other JetBrains IDEs.
  name: JetBrains IDEs
- description: Copilot Chat, code review, and coding agent capabilities directly in the GitHub web interface.
  name: GitHub.com
- description: Copilot coding agent uses GitHub Actions to spin up secure environments for autonomous coding tasks.
  name: GitHub Actions
- description: Standard protocol integration enabling AI tools to access GitHub data through the official MCP server.
  name: Model Context Protocol
json_schemas:
- name: CodeCompletionsEditor
  property_count: 3
  slug: github-copilot-code-completions-editor
- name: CodeCompletionsLanguageMetrics
  property_count: 6
  slug: github-copilot-code-completions-language-metrics
- name: CodeCompletionsModel
  property_count: 5
  slug: github-copilot-code-completions-model
- name: CodeCompletionsEditor
  property_count: 3
  slug: github-copilot-codecompletionseditor
- name: CodeCompletionsLanguageMetrics
  property_count: 6
  slug: github-copilot-codecompletionslanguagemetrics
- name: CodeCompletionsModel
  property_count: 5
  slug: github-copilot-codecompletionsmodel
- name: ContentExclusionRules
  property_count: 0
  slug: github-copilot-content-exclusion-rules
- name: ContentExclusionRules
  property_count: 0
  slug: github-copilot-contentexclusionrules
- name: CopilotBillingInfo
  property_count: 6
  slug: github-copilot-copilot-billing-info
- name: Copilot Code Review Request
  property_count: 2
  slug: github-copilot-copilot-code-review-request
- name: CopilotDotcomChat
  property_count: 2
  slug: github-copilot-copilot-dotcom-chat
- name: CopilotDotcomPullRequests
  property_count: 2
  slug: github-copilot-copilot-dotcom-pull-requests
- name: CopilotIdeChat
  property_count: 2
  slug: github-copilot-copilot-ide-chat
- name: CopilotIdeCodeCompletions
  property_count: 3
  slug: github-copilot-copilot-ide-code-completions
- name: CopilotMetricsDay
  property_count: 7
  slug: github-copilot-copilot-metrics-day
- name: Copilot Organization Details
  property_count: 7
  slug: github-copilot-copilot-organization-details
- name: CopilotSeatDetail
  property_count: 9
  slug: github-copilot-copilot-seat-detail
- name: Copilot Business Seat Detail
  property_count: 10
  slug: github-copilot-copilot-seat-details
- name: CopilotSeatsResponse
  property_count: 2
  slug: github-copilot-copilot-seats-response
- name: Copilot Space Collaborator
  property_count: 0
  slug: github-copilot-copilot-space-collaborator
- name: Copilot Space Resource
  property_count: 6
  slug: github-copilot-copilot-space-resource
- name: Space
  property_count: 13
  slug: github-copilot-copilot-space
- name: CopilotBillingInfo
  property_count: 7
  slug: github-copilot-copilotbillinginfo
- name: CopilotDotcomChat
  property_count: 2
  slug: github-copilot-copilotdotcomchat
- name: CopilotDotcomPullRequests
  property_count: 2
  slug: github-copilot-copilotdotcompullrequests
- name: CopilotIdeChat
  property_count: 2
  slug: github-copilot-copilotidechat
- name: CopilotIdeCodeCompletions
  property_count: 3
  slug: github-copilot-copilotidecodecompletions
- name: CopilotMetricsDay
  property_count: 7
  slug: github-copilot-copilotmetricsday
- name: CopilotSeatDetail
  property_count: 9
  slug: github-copilot-copilotseatdetail
- name: CopilotSeatsResponse
  property_count: 2
  slug: github-copilot-copilotseatsresponse
- name: DotcomChatModel
  property_count: 5
  slug: github-copilot-dotcom-chat-model
- name: DotcomChatModel
  property_count: 5
  slug: github-copilot-dotcomchatmodel
- name: Error
  property_count: 2
  slug: github-copilot-error
- name: IdeChatEditor
  property_count: 3
  slug: github-copilot-ide-chat-editor
- name: IdeChatModel
  property_count: 7
  slug: github-copilot-ide-chat-model
- name: IdeChatEditor
  property_count: 3
  slug: github-copilot-idechateditor
- name: IdeChatModel
  property_count: 7
  slug: github-copilot-idechatmodel
- name: MetricsLanguageSummary
  property_count: 2
  slug: github-copilot-metrics-language-summary
- name: GitHub Copilot Metrics Schema
  property_count: 0
  slug: github-copilot-metrics
- name: MetricsLanguageSummary
  property_count: 2
  slug: github-copilot-metricslanguagesummary
- name: Minimal Repository
  property_count: 90
  slug: github-copilot-minimal-repository
- name: Organization Copilot Code Review Runner Configuration
  property_count: 5
  slug: github-copilot-organization-copilot-code-review-runner
- name: Organization Copilot Code Review Settings
  property_count: 2
  slug: github-copilot-organization-copilot-code-review-settings
- name: PullRequestModel
  property_count: 5
  slug: github-copilot-pull-request-model
- name: PullRequestRepository
  property_count: 3
  slug: github-copilot-pull-request-repository
- name: PullRequestModel
  property_count: 5
  slug: github-copilot-pullrequestmodel
- name: PullRequestRepository
  property_count: 3
  slug: github-copilot-pullrequestrepository
- name: Repository Copilot Code Review Settings
  property_count: 5
  slug: github-copilot-repository-copilot-code-review-settings
- name: SeatBreakdown
  property_count: 6
  slug: github-copilot-seat-breakdown
- name: GitHub Copilot Seat Management Schema
  property_count: 0
  slug: github-copilot-seat
- name: SeatBreakdown
  property_count: 6
  slug: github-copilot-seatbreakdown
- name: SeatsCancelledResponse
  property_count: 1
  slug: github-copilot-seats-cancelled-response
- name: SeatsCreatedResponse
  property_count: 1
  slug: github-copilot-seats-created-response
- name: SeatsCancelledResponse
  property_count: 1
  slug: github-copilot-seatscancelledresponse
- name: SeatsCreatedResponse
  property_count: 1
  slug: github-copilot-seatscreatedresponse
- name: SelectedTeamsRequest
  property_count: 1
  slug: github-copilot-selected-teams-request
- name: SelectedUsersRequest
  property_count: 1
  slug: github-copilot-selected-users-request
- name: SelectedTeamsRequest
  property_count: 1
  slug: github-copilot-selectedteamsrequest
- name: SelectedUsersRequest
  property_count: 1
  slug: github-copilot-selectedusersrequest
- name: SimpleUser
  property_count: 18
  slug: github-copilot-simple-user
- name: SimpleUser
  property_count: 18
  slug: github-copilot-simpleuser
- name: Team
  property_count: 12
  slug: github-copilot-team
- name: UsageReportDaily
  property_count: 2
  slug: github-copilot-usage-report-daily
- name: UsageReport28Day
  property_count: 3
  slug: github-copilot-usage-report28-day
- name: UsageReport28Day
  property_count: 3
  slug: github-copilot-usagereport28day
- name: UsageReportDaily
  property_count: 2
  slug: github-copilot-usagereportdaily
json_structures:
- name: GitHub Copilot Code Completions Editor Structure
  property_count: 3
  slug: github-copilot-code-completions-editor-structure
- name: GitHub Copilot Code Completions Language Metrics Structure
  property_count: 6
  slug: github-copilot-code-completions-language-metrics-structure
- name: GitHub Copilot Code Completions Model Structure
  property_count: 5
  slug: github-copilot-code-completions-model-structure
- name: GitHub Copilot Content Exclusion Rules Structure
  property_count: 0
  slug: github-copilot-content-exclusion-rules-structure
- name: GitHub Copilot Copilot Billing Info Structure
  property_count: 6
  slug: github-copilot-copilot-billing-info-structure
- name: GitHub Copilot Copilot Dotcom Chat Structure
  property_count: 2
  slug: github-copilot-copilot-dotcom-chat-structure
- name: GitHub Copilot Copilot Dotcom Pull Requests Structure
  property_count: 2
  slug: github-copilot-copilot-dotcom-pull-requests-structure
- name: GitHub Copilot Copilot Ide Chat Structure
  property_count: 2
  slug: github-copilot-copilot-ide-chat-structure
- name: GitHub Copilot Copilot Ide Code Completions Structure
  property_count: 3
  slug: github-copilot-copilot-ide-code-completions-structure
- name: GitHub Copilot Copilot Metrics Day Structure
  property_count: 7
  slug: github-copilot-copilot-metrics-day-structure
- name: GitHub Copilot Copilot Seat Detail Structure
  property_count: 9
  slug: github-copilot-copilot-seat-detail-structure
- name: GitHub Copilot Copilot Seats Response Structure
  property_count: 2
  slug: github-copilot-copilot-seats-response-structure
- name: GitHub Copilot Dotcom Chat Model Structure
  property_count: 5
  slug: github-copilot-dotcom-chat-model-structure
- name: GitHub Copilot Error Structure
  property_count: 2
  slug: github-copilot-error-structure
- name: GitHub Copilot Ide Chat Editor Structure
  property_count: 3
  slug: github-copilot-ide-chat-editor-structure
- name: GitHub Copilot Ide Chat Model Structure
  property_count: 7
  slug: github-copilot-ide-chat-model-structure
- name: GitHub Copilot Metrics Language Summary Structure
  property_count: 2
  slug: github-copilot-metrics-language-summary-structure
- name: GitHub Copilot Pull Request Model Structure
  property_count: 5
  slug: github-copilot-pull-request-model-structure
- name: GitHub Copilot Pull Request Repository Structure
  property_count: 3
  slug: github-copilot-pull-request-repository-structure
- name: GitHub Copilot Seat Breakdown Structure
  property_count: 6
  slug: github-copilot-seat-breakdown-structure
- name: GitHub Copilot Seats Cancelled Response Structure
  property_count: 1
  slug: github-copilot-seats-cancelled-response-structure
- name: GitHub Copilot Seats Created Response Structure
  property_count: 1
  slug: github-copilot-seats-created-response-structure
- name: GitHub Copilot Selected Teams Request Structure
  property_count: 1
  slug: github-copilot-selected-teams-request-structure
- name: GitHub Copilot Selected Users Request Structure
  property_count: 1
  slug: github-copilot-selected-users-request-structure
- name: GitHub Copilot Simple User Structure
  property_count: 18
  slug: github-copilot-simple-user-structure
- name: GitHub Copilot Structure
  property_count: 0
  slug: github-copilot-structure
- name: GitHub Copilot Team Structure
  property_count: 12
  slug: github-copilot-team-structure
- name: GitHub Copilot Usage Report Daily Structure
  property_count: 2
  slug: github-copilot-usage-report-daily-structure
- name: GitHub Copilot Usage Report28 Day Structure
  property_count: 3
  slug: github-copilot-usage-report28-day-structure
jsonld:
- class_count: 0
  name: Github Copilot Context
  property_count: 0
  slug: github-copilot-context
layout: provider
mcp_servers:
- description: The GitHub MCP server exposes GitHub itself (repositories, issues, pull requests, Actions, code security, etc.) to MCP-capable agents including GitHub Copilot. Tools are organized into configurable to
  name: GitHub Copilot MCP Server
  slug: github
modified: '2026-09-16'
name: GitHub Copilot
nav: Providers
network: true
overview: 'GitHub Copilot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Copilot API, Copilot Spaces API, Merge Queue API, and 13 more. Tagged areas include Agents, Artificial Intelligence, Code Generation, Code Review, and Coding Agents.


  The GitHub Copilot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  GitHub Copilot''s developer surface includes authentication, changelog, CLI, developer portal, getting-started guide, engineering blog, signup flow, and 62 more developer resources.'
plans:
- name: GitHub Copilot Plans Pricing
  plan_count: 4
  slug: github-copilot-plans-pricing
- name: GitHub Copilot Price Estimates
  plan_count: 0
  slug: github-copilot-price-estimates
random_paper: 22
rate_limits:
- limit_count: 11
  name: GitHub Copilot Rate Limits
  slug: github-copilot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: GitHub Copilot — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: github-copilot-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: GitHub Copilot API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 12
  slug: github-copilot-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: GitHub Copilot API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 12
  slug: github-copilot-spectral-rules
scopes:
- name: GitHub Copilot Scopes
  scope_count: 5
  slug: github-copilot-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.0
      facet: regulatory
      mean: 15.1
      score: 41.8
      weight: 0.15
    - against: base
      contribution: 3.24
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.13
  coverage:
    artifact_dirs: 49
    catalog_earned: 68.0
    catalog_earned_first_party: 12.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 70.4
    developer_ergonomics: 66.3
    discoverability: 58.3
    operational_transparency: 64.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 74.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/github-copilot/github-copilot-2026-06-20T181939.png
security:
- kind: authentication
  name: GitHub Copilot Authentication
  slug: github-copilot-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: GitHub Copilot Domain Security
  slug: github-copilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitHub Copilot Vulnerability Disclosure
  slug: github-copilot-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: GitHub Copilot Trust Center
  slug: github-copilot-trust-center
  summary_line: trust center published
slug: github-copilot
tags:
- Agents
- Artificial Intelligence
- Code Generation
- Code Review
- Coding Agents
- Custom Instructions
- Developer Tools
- Extensions
- IDE
- Machine Learning
- MCP
- Metrics
- Productivity
use_cases:
- description: Accelerate software development with AI-powered code completions, chat assistance, and automated code review.
  name: Developer Productivity
- description: Manage Copilot deployments at scale with seat management, content exclusion, usage metrics, and compliance controls.
  name: Enterprise Copilot Governance
- description: Build domain-specific Copilot Extensions and agents that integrate third-party tools and services into the developer workflow.
  name: Custom AI Tooling
- description: Automate code review, identify potential issues, and enforce coding standards using the Copilot Code Review agent.
  name: Code Quality Automation
---
