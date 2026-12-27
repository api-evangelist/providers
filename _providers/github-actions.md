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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 6
  name: GitHub Actions Agentic Access
  operation_count: 276
  slug: github-actions-agentic-access
  summary_line: 276 operations · 137 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Manage OIDC subject claim customization
  name: GitHub Actions OIDC API
  phrasing_intents:
  - id: oidc/get-oidc-custom-sub-template-for-org
    intent: View an organization's OIDC subject claim template
    question: Which claim keys does my organization put into the OIDC subject claim?
  - id: oidc/update-oidc-custom-sub-template-for-org
    intent: Customize an organization's OIDC subject claim
    question: How do I set a custom OIDC subject claim for every repository in my organization?
  phrasing_ops: 2
  slug: github-actions-oidc-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Endpoints to manage GitHub Actions using the REST API.
  name: GitHub Actions Actions API
  phrasing_intents:
  - id: actions/get-actions-cache-retention-limit-for-enterprise
    intent: Get the enterprise cache retention limit
    question: What is the maximum cache retention period set for my enterprise?
  - id: actions/set-actions-cache-retention-limit-for-enterprise
    intent: Set the enterprise cache retention limit
    question: How do I cap how long Actions caches stay in my enterprise?
  - id: actions/get-actions-cache-storage-limit-for-enterprise
    intent: Get the enterprise cache storage limit
    question: What is the maximum total cache storage allowed for my enterprise?
  - id: actions/set-actions-cache-storage-limit-for-enterprise
    intent: Set the enterprise cache storage limit
    question: How do I cap total Actions cache storage for my enterprise?
  - id: actions/get-actions-cache-retention-limit-for-organization
    intent: Get the cache retention limit for an organization
    question: How long can caches stay in my organization's repos before they are deleted?
  - id: actions/set-actions-cache-retention-limit-for-organization
    intent: Set the organization cache retention limit
    question: How do I cap how long Actions caches stay in my organization?
  - id: actions/get-actions-cache-storage-limit-for-organization
    intent: Get the cache storage limit for an organization
    question: What is the total cache storage quota for my organization?
  - id: actions/set-actions-cache-storage-limit-for-organization
    intent: Set the organization cache storage limit
    question: How do I cap total Actions cache storage for my organization?
  phrasing_ops: 190
  slug: github-actions-actions-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: The merge-queue API from GitHub Actions — 0 operation(s) for merge-queue.
  name: GitHub Actions Merge Queue API
  slug: github-actions-merge-queue-api
arazzos:
- description: Get a run, find its pending deployment environments, approve them, then poll the run to completion.
  name: GitHub Actions Approve a Pending Deployment
  slug: github-actions-approve-pending-deployment-workflow
- description: Get a run, request cancellation, poll until it is no longer in progress, and force-cancel if it gets stuck.
  name: GitHub Actions Cancel a Workflow Run and Confirm
  slug: github-actions-cancel-run-workflow
- description: Find the latest run for a repository, confirm it, list its artifacts, and resolve a download URL.
  name: GitHub Actions Collect Workflow Run Artifacts
  slug: github-actions-collect-run-artifacts-workflow
- description: Manually dispatch a workflow, find the run it created, poll until it completes, then list its jobs.
  name: GitHub Actions Dispatch and Track a Workflow Run
  slug: github-actions-dispatch-and-track-run-workflow
- description: Find the latest failed run, list its jobs, get the failing job, and resolve its log download URL.
  name: GitHub Actions Inspect Failed Job Logs
  slug: github-actions-inspect-failed-job-logs-workflow
- description: Read cache usage, list the largest caches, and delete the largest one by id to reclaim space.
  name: GitHub Actions Prune Repository Caches
  slug: github-actions-prune-repo-caches-workflow
- description: List the available runner application binaries, mint a registration token, then list the repository's runners.
  name: GitHub Actions Register a Self-hosted Runner
  slug: github-actions-register-runner-workflow
- description: Find the most recent failed run, re-run only its failed jobs, and poll the run until it completes again.
  name: GitHub Actions Re-run Failed Jobs and Track
  slug: github-actions-rerun-failed-run-workflow
- description: Fetch the org public key, create or update a selected-visibility org secret, scope it to repositories, and list them.
  name: GitHub Actions Share an Organization Secret with Selected Repositories
  slug: github-actions-share-org-secret-workflow
- description: Fetch the repository public key, create or update an encrypted secret, then confirm it exists.
  name: GitHub Actions Upsert a Repository Secret
  slug: github-actions-upsert-repo-secret-workflow
- description: Look up a repository variable by name and either create it or update it, then read it back.
  name: GitHub Actions Upsert a Repository Variable
  slug: github-actions-upsert-repo-variable-workflow
artifact_total: 167
asyncapis:
- description: ''
  name: Github Actions Webhooks
  slug: github-actions-webhooks
collections:
- collection_type: postman
  name: GitHub Actions API
  slug: postman-github-actions
- collection_type: open
  name: GitHub Actions Artifacts API
  slug: open-github-actions-artifacts-api
- collection_type: open
  name: GitHub Actions Artifacts Cache API
  slug: open-github-actions-cache-api
- collection_type: open
  name: GitHub Actions Artifacts Jobs API
  slug: open-github-actions-jobs-api
- collection_type: open
  name: GitHub Actions Artifacts OIDC API
  slug: open-github-actions-oidc-api
- collection_type: open
  name: GitHub Actions Artifacts Permissions API
  slug: open-github-actions-permissions-api
- collection_type: open
  name: GitHub Actions Artifacts Secrets API
  slug: open-github-actions-secrets-api
- collection_type: open
  name: GitHub Actions Artifacts Self-Hosted Runner Groups API
  slug: open-github-actions-self-hosted-runner-groups-api
- collection_type: open
  name: GitHub Actions Artifacts Self-Hosted Runners API
  slug: open-github-actions-self-hosted-runners-api
- collection_type: open
  name: GitHub Actions Artifacts Variables API
  slug: open-github-actions-variables-api
- collection_type: open
  name: GitHub Actions Artifacts Workflow Runs API
  slug: open-github-actions-workflow-runs-api
- collection_type: open
  name: GitHub Actions Artifacts Workflows API
  slug: open-github-actions-workflows-api
- collection_type: open
  name: GitHub Actions API
  slug: open-github-actions
common:
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-artifacts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-artifacts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-cache-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-cache-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-jobs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-jobs-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-permissions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-permissions-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-secrets-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-secrets-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-self-hosted-runner-groups-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-self-hosted-runner-groups-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-self-hosted-runners-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-self-hosted-runners-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-variables-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-variables-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-workflow-runs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-workflow-runs-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/github-actions/overlays/github-actions-workflows-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-workflows-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/github-actions/errors/github-actions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/github-actions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/github-actions/rules/github-actions-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-actions-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github-actions/rules/github-actions-rules.yml
  title: ''
  type: Spectral
  url: rules/github-actions-rules.yml
- group: design
  href: https://artifacts.apis.io/github-actions/rules/github-actions-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-actions-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github-actions/vocabulary/github-actions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/github-actions-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/github-actions/hosts/github-actions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/github-actions-hosts.yml
- group: build
  href: https://artifacts.apis.io/github-actions/integrations/github-actions-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/github-actions-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/github-actions/vendors/github-actions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/github-actions-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://github.com
- group: other
  href: https://artifacts.apis.io/github-actions/capabilities/github-actions-capability-edges.yml
  title: GitHub Actions Business Capability Map
  type: CapabilityMap
  url: capabilities/github-actions-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/github-actions/agentic-access/github-actions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/github-actions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/github-actions/authentication/github-actions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/github-actions-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/github-actions/overview
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-approve-pending-deployment-workflow.yml
  title: GitHub Actions Approve a Pending Deployment
  type: Arazzo
  url: arazzo/github-actions-approve-pending-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-cancel-run-workflow.yml
  title: GitHub Actions Cancel a Workflow Run and Confirm
  type: Arazzo
  url: arazzo/github-actions-cancel-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-collect-run-artifacts-workflow.yml
  title: GitHub Actions Collect Workflow Run Artifacts
  type: Arazzo
  url: arazzo/github-actions-collect-run-artifacts-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-dispatch-and-track-run-workflow.yml
  title: GitHub Actions Dispatch and Track a Workflow Run
  type: Arazzo
  url: arazzo/github-actions-dispatch-and-track-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-inspect-failed-job-logs-workflow.yml
  title: GitHub Actions Inspect Failed Job Logs
  type: Arazzo
  url: arazzo/github-actions-inspect-failed-job-logs-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-prune-repo-caches-workflow.yml
  title: GitHub Actions Prune Repository Caches
  type: Arazzo
  url: arazzo/github-actions-prune-repo-caches-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-register-runner-workflow.yml
  title: GitHub Actions Register a Self-hosted Runner
  type: Arazzo
  url: arazzo/github-actions-register-runner-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-rerun-failed-run-workflow.yml
  title: GitHub Actions Re-run Failed Jobs and Track
  type: Arazzo
  url: arazzo/github-actions-rerun-failed-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-share-org-secret-workflow.yml
  title: GitHub Actions Share an Organization Secret with Selected Repositories
  type: Arazzo
  url: arazzo/github-actions-share-org-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-upsert-repo-secret-workflow.yml
  title: GitHub Actions Upsert a Repository Secret
  type: Arazzo
  url: arazzo/github-actions-upsert-repo-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/github-actions/arazzo/github-actions-upsert-repo-variable-workflow.yml
  title: GitHub Actions Upsert a Repository Variable
  type: Arazzo
  url: arazzo/github-actions-upsert-repo-variable-workflow.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.github.com/en/rest/overview/rate-limits-for-the-rest-api
- group: company
  title: ''
  type: Blog
  url: https://github.blog/tag/github-actions/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.githubstatus.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.blog/changelog/label/actions/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/actions/get-started/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.github.com/en/rest/overview/authenticating-to-the-rest-api
- group: operate
  title: ''
  type: Support
  url: https://support.github.com
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/github
- group: start
  title: ''
  type: Portal
  url: https://docs.github.com/en/rest
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com/en/actions
- group: start
  title: ''
  type: Signup
  url: https://github.com/signup
- group: start
  title: ''
  type: Login
  url: https://github.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.github.com/
- group: other
  title: ''
  type: Marketplace
  url: https://github.com/marketplace?type=actions
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/github-actions
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/github
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/octokit/octokit.js
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/octokit/octokit.rb
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/octokit/octokit.net
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/google/go-github
- group: build
  title: ''
  type: CLI
  url: https://cli.github.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/rest/quickstart
- group: auth
  title: ''
  type: Security
  url: https://docs.github.com/en/actions/security-for-github-actions
- group: design
  href: https://artifacts.apis.io/github-actions/json-ld/github-actions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/github-actions-context.jsonld
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-workflow-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-workflow-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-run-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-run-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-job-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-artifact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-artifact-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-secret-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-secret-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-runner-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-runner-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-variable-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-variable-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-cache-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-cache-schema.json
- group: docs
  href: https://artifacts.apis.io/github-actions/json-schema/github-actions-simple-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-actions-simple-user-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.github.com/llms.txt
- group: build
  href: https://artifacts.apis.io/github-actions/packages/github-actions-packages.yml
  title: ''
  type: Packages
  url: packages/github-actions-packages.yml
- group: agent
  href: https://artifacts.apis.io/github-actions/well-known/github-actions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/github-actions-well-known.yml
- group: auth
  href: https://artifacts.apis.io/github-actions/well-known/github-actions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/github-actions-security.txt
- group: agent
  href: https://artifacts.apis.io/github-actions/mcp/github-actions-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/github-actions-mcp.yml
- group: design
  href: https://artifacts.apis.io/github-actions/conformance/github-actions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/github-actions-conformance.yml
- group: design
  href: https://artifacts.apis.io/github-actions/errors/github-actions-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/github-actions-error-codes.yml
- group: design
  href: https://artifacts.apis.io/github-actions/lifecycle/github-actions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/github-actions-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/github-actions/scopes/github-actions-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/github-actions-scopes.yml
- group: auth
  href: https://artifacts.apis.io/github-actions/security/github-actions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/github-actions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/github-actions/security/github-actions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/github-actions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/github-actions/security/github-actions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/github-actions-trust-center.yml
- group: design
  href: https://artifacts.apis.io/github-actions/conventions/github-actions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/github-actions-conventions.yml
- group: operate
  href: https://artifacts.apis.io/github-actions/changelog/github-actions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/github-actions-changelog.yml
- group: build
  href: https://artifacts.apis.io/github-actions/cli/github-actions-cli.yml
  title: ''
  type: CLI
  url: cli/github-actions-cli.yml
- group: design
  href: https://artifacts.apis.io/github-actions/data-model/github-actions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/github-actions-data-model.yml
- group: design
  href: https://artifacts.apis.io/github-actions/asyncapi/github-actions-webhooks.yml
  title: GitHub Actions webhook event catalog
  type: Webhooks
  url: asyncapi/github-actions-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/github-actions/skills/_index.yml
  title: GitHub Actions Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/github-actions/mcp/github-actions-tool-crosswalk.yml
  title: MCP tool to REST operation crosswalk
  type: ToolCrosswalk
  url: mcp/github-actions-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/github-actions/plans/github-actions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/github-actions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/github-actions/rate-limits/github-actions-rate-limits.yml
  title: Published rate limits (structured)
  type: RateLimits
  url: rate-limits/github-actions-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/github-actions/vocabulary/github-actions-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/github-actions-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/github-actions/rules/github-actions-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/github-actions-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github-actions/rules/github-actions-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/github-actions-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/github-actions/finops/github-actions-finops.yml
  title: ''
  type: FinOps
  url: finops/github-actions-finops.yml
- group: operate
  title: REST API versions and deprecation policy
  type: Deprecation
  url: https://docs.github.com/en/rest/about-the-rest-api/api-versions
- group: auth
  title: GitHub Trust Center — SOC, ISO and FedRAMP reporting
  type: Compliance
  url: https://github.com/trust-center
- group: operate
  title: GitHub Public Roadmap
  type: Roadmap
  url: https://github.com/orgs/github/projects/4247
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/github-actions/overview
- group: build
  href: https://artifacts.apis.io/github-actions/examples/github-actions-workflow-run-example.json
  title: ''
  type: Examples
  url: examples/github-actions-workflow-run-example.json
- group: build
  href: https://artifacts.apis.io/github-actions/examples/github-actions-job-example.json
  title: ''
  type: Examples
  url: examples/github-actions-job-example.json
- group: build
  href: https://artifacts.apis.io/github-actions/examples/github-actions-artifact-example.json
  title: ''
  type: Examples
  url: examples/github-actions-artifact-example.json
- group: build
  href: https://artifacts.apis.io/github-actions/examples/github-actions-actions-secret-example.json
  title: ''
  type: Examples
  url: examples/github-actions-actions-secret-example.json
- group: build
  href: https://artifacts.apis.io/github-actions/examples/github-actions-self-hosted-runner-example.json
  title: ''
  type: Examples
  url: examples/github-actions-self-hosted-runner-example.json
- group: agent
  href: https://artifacts.apis.io/github-actions/well-known/github-actions-oauth-protected-resource.json
  title: RFC 9728 protected-resource metadata for the GitHub MCP server
  type: WellKnown
  url: well-known/github-actions-oauth-protected-resource.json
- group: agent
  href: https://artifacts.apis.io/github-actions/well-known/github-actions-oauth-authorization-server.json
  title: RFC 8414 authorization-server metadata for github.com/login/oauth
  type: WellKnown
  url: well-known/github-actions-oauth-authorization-server.json
- group: commercial
  href: https://artifacts.apis.io/github-actions/terms/github-actions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/github-actions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/github-actions/privacy/github-actions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/github-actions-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/github-actions/deprecation/github-actions-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/github-actions-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/github-actions/eligibility/github-actions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/github-actions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/github-actions/ai-preferences/github-actions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/github-actions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/github-actions/data-license/github-actions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/github-actions-data-license.yml
created: '2024'
description: GitHub Actions is GitHub's hosted CI/CD and workflow automation platform, and this record covers the REST API surface that drives it. Eighty-two operations across eleven resource areas let a caller dispatch and cancel workflow runs, poll runs and jobs, read and prune logs, artifacts and caches, seal and rotate encrypted secrets and variables, set Actions permissions and default workflow token scopes, customize the OIDC subject claim used for cloud federation, and register, label and retire self-hosted runners and runner groups. The API is authenticated with bearer tokens (fine-grained or classic PATs, OAuth user tokens, GitHub App installation tokens, or the workflow's own GITHUB_TOKEN), versioned by a dated X-GitHub-Api-Version header, rate limited per hour by authentication method, and paired with a nine-event webhook surface that carries the run and job lifecycle plus the deployment approval callback.
examples:
- key_count: 7
  name: GitHub Actions Actions Cache Entry Example
  slug: github-actions-actions-cache-entry-example
- key_count: 3
  name: GitHub Actions Actions Cache Usage Example
  slug: github-actions-actions-cache-usage-example
- key_count: 2
  name: GitHub Actions Actions Default Workflow Permissions Example
  slug: github-actions-actions-default-workflow-permissions-example
- key_count: 4
  name: GitHub Actions Actions Organization Permissions Example
  slug: github-actions-actions-organization-permissions-example
- key_count: 2
  name: GitHub Actions Actions Public Key Example
  slug: github-actions-actions-public-key-example
- key_count: 3
  name: GitHub Actions Actions Repository Permissions Example
  slug: github-actions-actions-repository-permissions-example
- key_count: 3
  name: GitHub Actions Actions Secret Example
  slug: github-actions-actions-secret-example
- key_count: 4
  name: GitHub Actions Actions Variable Example
  slug: github-actions-actions-variable-example
- key_count: 11
  name: GitHub Actions Artifact Example
  slug: github-actions-artifact-example
- key_count: 2
  name: GitHub Actions Authentication Token Example
  slug: github-actions-authentication-token-example
- key_count: 8
  name: GitHub Actions Deployment Example
  slug: github-actions-deployment-example
- key_count: 3
  name: GitHub Actions Environment Approval Example
  slug: github-actions-environment-approval-example
- key_count: 21
  name: GitHub Actions Job Example
  slug: github-actions-job-example
- key_count: 6
  name: GitHub Actions Job Step Example
  slug: github-actions-job-step-example
- key_count: 8
  name: GitHub Actions Minimal Repository Example
  slug: github-actions-minimal-repository-example
- key_count: 2
  name: GitHub Actions Oidc Custom Sub Example
  slug: github-actions-oidc-custom-sub-example
- key_count: 1
  name: GitHub Actions Oidc Custom Sub Org Example
  slug: github-actions-oidc-custom-sub-org-example
- key_count: 5
  name: GitHub Actions Org Actions Secret Example
  slug: github-actions-org-actions-secret-example
- key_count: 5
  name: GitHub Actions Pending Deployment Example
  slug: github-actions-pending-deployment-example
- key_count: 6
  name: GitHub Actions Runner Application Example
  slug: github-actions-runner-application-example
- key_count: 7
  name: GitHub Actions Runner Group Example
  slug: github-actions-runner-group-example
- key_count: 3
  name: GitHub Actions Runner Label Example
  slug: github-actions-runner-label-example
- key_count: 6
  name: GitHub Actions Self Hosted Runner Example
  slug: github-actions-self-hosted-runner-example
- key_count: 6
  name: GitHub Actions Simple Commit Example
  slug: github-actions-simple-commit-example
- key_count: 7
  name: GitHub Actions Simple User Example
  slug: github-actions-simple-user-example
- key_count: 10
  name: GitHub Actions Workflow Example
  slug: github-actions-workflow-example
- key_count: 24
  name: GitHub Actions Workflow Run Example
  slug: github-actions-workflow-run-example
- key_count: 2
  name: GitHub Actions Workflow Run Usage Example
  slug: github-actions-workflow-run-usage-example
- key_count: 1
  name: GitHub Actions Workflow Usage Example
  slug: github-actions-workflow-usage-example
features:
- Automated CI/CD workflows triggered by repository events
- Matrix builds across multiple OS and language versions
- Reusable workflows and composite actions
- Encrypted secrets and variables at repo, org, and environment scopes
- Self-hosted and GitHub-hosted runner management
- Workflow artifact storage and sharing
- Deployment protection rules and environment approvals
- OIDC integration for cloud provider authentication
- Dependency caching for faster builds
- Runner groups for organizational access control
finops:
- has_sources: true
  method: derived
  name: GitHub Actions Finops
  primary_unit: user
  service_category: ''
  slug: github-actions-finops
  template: false
image: https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png
integrations:
- AWS (via OIDC)
- Azure (via OIDC)
- Google Cloud (via OIDC)
- Docker Hub
- npm
- PyPI
- Slack
- Jira
json_schemas:
- name: ActionsCacheEntry
  property_count: 7
  slug: github-actions-actions-cache-entry
- name: ActionsCacheUsage
  property_count: 3
  slug: github-actions-actions-cache-usage
- name: ActionsDefaultWorkflowPermissions
  property_count: 2
  slug: github-actions-actions-default-workflow-permissions
- name: ActionsOrganizationPermissions
  property_count: 4
  slug: github-actions-actions-organization-permissions
- name: ActionsPublicKey
  property_count: 2
  slug: github-actions-actions-public-key
- name: ActionsRepositoryPermissions
  property_count: 3
  slug: github-actions-actions-repository-permissions
- name: ActionsSecret
  property_count: 3
  slug: github-actions-actions-secret
- name: ActionsVariable
  property_count: 4
  slug: github-actions-actions-variable
- name: Artifact
  property_count: 11
  slug: github-actions-artifact
- name: AuthenticationToken
  property_count: 2
  slug: github-actions-authentication-token
- name: GitHub Actions Cache Entry
  property_count: 7
  slug: github-actions-cache
- name: Concurrency Group Run List
  property_count: 2
  slug: github-actions-concurrency-group-run-list
- name: Deployment
  property_count: 8
  slug: github-actions-deployment
- name: EnvironmentApproval
  property_count: 3
  slug: github-actions-environment-approval
- name: Job
  property_count: 21
  slug: github-actions-job
- name: JobStep
  property_count: 6
  slug: github-actions-job-step
- name: MinimalRepository
  property_count: 8
  slug: github-actions-minimal-repository
- name: OidcCustomSubOrg
  property_count: 1
  slug: github-actions-oidc-custom-sub-org
- name: OidcCustomSub
  property_count: 2
  slug: github-actions-oidc-custom-sub
- name: OrgActionsSecret
  property_count: 5
  slug: github-actions-org-actions-secret
- name: PendingDeployment
  property_count: 5
  slug: github-actions-pending-deployment
- name: Repository
  property_count: 98
  slug: github-actions-repository
- name: GitHub Actions Workflow Run
  property_count: 27
  slug: github-actions-run
- name: RunnerApplication
  property_count: 6
  slug: github-actions-runner-application
- name: RunnerGroup
  property_count: 7
  slug: github-actions-runner-group
- name: RunnerLabel
  property_count: 3
  slug: github-actions-runner-label
- name: GitHub Actions Self-Hosted Runner
  property_count: 6
  slug: github-actions-runner
- name: GitHub Actions Secret
  property_count: 5
  slug: github-actions-secret
- name: SelfHostedRunner
  property_count: 6
  slug: github-actions-self-hosted-runner
- name: SimpleCommit
  property_count: 6
  slug: github-actions-simple-commit
- name: SimpleUser
  property_count: 7
  slug: github-actions-simple-user
- name: GitHub Actions Variable
  property_count: 4
  slug: github-actions-variable
- name: WorkflowRun
  property_count: 24
  slug: github-actions-workflow-run
- name: WorkflowRunUsage
  property_count: 2
  slug: github-actions-workflow-run-usage
- name: Workflow
  property_count: 10
  slug: github-actions-workflow
- name: WorkflowUsage
  property_count: 1
  slug: github-actions-workflow-usage
json_structures:
- name: GitHub Actions Actions Cache Entry Structure
  property_count: 7
  slug: github-actions-actions-cache-entry-structure
- name: GitHub Actions Actions Cache Usage Structure
  property_count: 3
  slug: github-actions-actions-cache-usage-structure
- name: GitHub Actions Actions Default Workflow Permissions Structure
  property_count: 2
  slug: github-actions-actions-default-workflow-permissions-structure
- name: GitHub Actions Actions Organization Permissions Structure
  property_count: 4
  slug: github-actions-actions-organization-permissions-structure
- name: GitHub Actions Actions Public Key Structure
  property_count: 2
  slug: github-actions-actions-public-key-structure
- name: GitHub Actions Actions Repository Permissions Structure
  property_count: 3
  slug: github-actions-actions-repository-permissions-structure
- name: GitHub Actions Actions Secret Structure
  property_count: 3
  slug: github-actions-actions-secret-structure
- name: GitHub Actions Actions Variable Structure
  property_count: 4
  slug: github-actions-actions-variable-structure
- name: GitHub Actions Artifact Structure
  property_count: 11
  slug: github-actions-artifact-structure
- name: GitHub Actions Authentication Token Structure
  property_count: 2
  slug: github-actions-authentication-token-structure
- name: GitHub Actions Deployment Structure
  property_count: 8
  slug: github-actions-deployment-structure
- name: GitHub Actions Environment Approval Structure
  property_count: 3
  slug: github-actions-environment-approval-structure
- name: GitHub Actions Job Step Structure
  property_count: 6
  slug: github-actions-job-step-structure
- name: GitHub Actions Job Structure
  property_count: 21
  slug: github-actions-job-structure
- name: GitHub Actions Minimal Repository Structure
  property_count: 8
  slug: github-actions-minimal-repository-structure
- name: GitHub Actions Oidc Custom Sub Org Structure
  property_count: 1
  slug: github-actions-oidc-custom-sub-org-structure
- name: GitHub Actions Oidc Custom Sub Structure
  property_count: 2
  slug: github-actions-oidc-custom-sub-structure
- name: GitHub Actions Org Actions Secret Structure
  property_count: 5
  slug: github-actions-org-actions-secret-structure
- name: GitHub Actions Pending Deployment Structure
  property_count: 5
  slug: github-actions-pending-deployment-structure
- name: GitHub Actions Runner Application Structure
  property_count: 6
  slug: github-actions-runner-application-structure
- name: GitHub Actions Runner Group Structure
  property_count: 7
  slug: github-actions-runner-group-structure
- name: GitHub Actions Runner Label Structure
  property_count: 3
  slug: github-actions-runner-label-structure
- name: GitHub Actions Self Hosted Runner Structure
  property_count: 6
  slug: github-actions-self-hosted-runner-structure
- name: GitHub Actions Simple Commit Structure
  property_count: 6
  slug: github-actions-simple-commit-structure
- name: GitHub Actions Simple User Structure
  property_count: 7
  slug: github-actions-simple-user-structure
- name: GitHub Actions Workflow Run Structure
  property_count: 24
  slug: github-actions-workflow-run-structure
- name: GitHub Actions Workflow Run Usage Structure
  property_count: 2
  slug: github-actions-workflow-run-usage-structure
- name: GitHub Actions Workflow Structure
  property_count: 10
  slug: github-actions-workflow-structure
- name: GitHub Actions Workflow Usage Structure
  property_count: 1
  slug: github-actions-workflow-usage-structure
jsonld:
- class_count: 0
  name: Github Actions Context
  property_count: 0
  slug: github-actions-context
layout: provider
mcp_servers:
- description: GitHub operates an official remote MCP server at https://api.githubcopilot.com/mcp/ (HTTP transport, OAuth / PAT authenticated) and ships the same server for local use via a Docker image and the VS Co
  name: GitHub Actions MCP Server
  slug: github
modified: '2026-09-17'
name: GitHub Actions
nav: Providers
network: true
overview: 'GitHub Actions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: OIDC API, Actions API, and Merge Queue API. Tagged areas include CI/CD, Continuous Integration, Continuous Deployment, DevOps, and Pipelines.


  The GitHub Actions catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  GitHub Actions'' developer surface includes authentication, engineering blog, changelog, getting-started guide, support, pricing, developer portal, and 105 more developer resources.'
plans:
- name: GitHub Actions Plans Pricing
  plan_count: 5
  slug: github-actions-plans-pricing
- name: GitHub Actions Price Estimates
  plan_count: 0
  slug: github-actions-price-estimates
random_paper: 1
rate_limits:
- limit_count: 9
  name: GitHub Actions Rate Limits
  slug: github-actions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: GitHub Actions — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: github-actions-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: GitHub Actions API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 10
  slug: github-actions-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: GitHub Actions API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 7
  slug: github-actions-spectral-rules
scopes:
- name: GitHub Actions Scopes
  scope_count: 4
  slug: github-actions-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 82.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 75.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 82.14
  coverage:
    artifact_dirs: 52
    catalog_earned: 87.0
    catalog_earned_first_party: 24.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 83.7
    discoverability: 75.0
    operational_transparency: 95.2
  previous_composite: 82.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/github-actions/github-actions-2026-06-20T181837.png
security:
- kind: authentication
  name: GitHub Actions Authentication
  slug: github-actions-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: GitHub Actions Domain Security
  slug: github-actions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitHub Actions Vulnerability Disclosure
  slug: github-actions-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: GitHub Actions Trust Center
  slug: github-actions-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, SOC 3, ISO/IEC 27001:2013, ISO/IEC 42001:2023, CSA STAR Level 2, FedRAMP LI-SaaS (ATO)
skill_count: 6
skills:
- name: approve-pending-deployment
  slug: github-actions-approve-pending-deployment
  url: https://artifacts.apis.io/github-actions/skills/github-actions-approve-pending-deployment.md
- name: collect-run-artifacts
  slug: github-actions-collect-run-artifacts
  url: https://artifacts.apis.io/github-actions/skills/github-actions-collect-run-artifacts.md
- name: dispatch-and-track-run
  slug: github-actions-dispatch-and-track-run
  url: https://artifacts.apis.io/github-actions/skills/github-actions-dispatch-and-track-run.md
- name: inspect-failed-run
  slug: github-actions-inspect-failed-run
  url: https://artifacts.apis.io/github-actions/skills/github-actions-inspect-failed-run.md
- name: manage-self-hosted-runners
  slug: github-actions-manage-self-hosted-runners
  url: https://artifacts.apis.io/github-actions/skills/github-actions-manage-self-hosted-runners.md
- name: upsert-repo-secret
  slug: github-actions-upsert-repo-secret
  url: https://artifacts.apis.io/github-actions/skills/github-actions-upsert-repo-secret.md
slug: github-actions
tags:
- CI/CD
- Continuous Integration
- Continuous Deployment
- DevOps
- Pipelines
- Workflows
- Automation
- Developer Tools
- Software Development
- Build Automation
- T1
- GitHub
use_cases:
- Continuous integration and testing on every push or pull request
- Automated deployment to cloud environments
- Scheduled maintenance and cleanup workflows
- Building and publishing container images
- Automated code quality and security scanning
- Release management and artifact publishing
---
