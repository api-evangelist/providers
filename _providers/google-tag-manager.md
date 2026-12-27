---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: Google Tag Manager Agentic Access
  operation_count: 106
  slug: google-tag-manager-agentic-access
  summary_line: 106 operations · 68 acting
api_count: 2
apis:
- description: The Server-side Tagging API provides APIs for building custom tags, clients, and variables that run in a server-side container, enabling server-to-server data collection and processing.
  name: Google Tag Manager Server-side Tagging API
  slug: google-tag-manager-server-side-tagging-api
- baseURL: https://tagmanager.googleapis.com
  baseurl_source: declared
  description: Operations for managing Google Tag Manager accounts.
  name: Google Tag Manager Accounts API
  slug: google-tag-manager-accounts-api
arazzos:
- description: List a container's version headers, then fetch the newest one in full.
  name: Google Tag Manager Audit Container Versions
  slug: google-tag-manager-audit-container-versions-workflow
- description: Create a container and workspace, cut a baseline version, and publish it.
  name: Google Tag Manager Bootstrap a Live Container
  slug: google-tag-manager-bootstrap-live-container-workflow
- description: Workspace, trigger, tag, version, and publish in a single release flow.
  name: Google Tag Manager Build and Publish a Tag End to End
  slug: google-tag-manager-build-and-publish-tag-workflow
- description: List account user permissions, then add a new user when not present.
  name: Google Tag Manager Grant a User Permission
  slug: google-tag-manager-grant-user-permission-workflow
- description: Resolve a container's live version, then fetch its full definition.
  name: Google Tag Manager Inspect the Live Container Version
  slug: google-tag-manager-inspect-live-version-workflow
- description: List the workspaces in a container, then fetch the first one in detail.
  name: Google Tag Manager List and Get a Workspace
  slug: google-tag-manager-list-and-get-workspace-workflow
- description: Create a container, open a workspace in it, and add a first tag.
  name: Google Tag Manager Provision a Tagged Container
  slug: google-tag-manager-provision-tagged-container-workflow
- description: Read a tag for its fingerprint, then update it with optimistic concurrency.
  name: Google Tag Manager Safely Update a Tag
  slug: google-tag-manager-safe-update-tag-workflow
- description: Check status, sync a workspace to the latest version, then cut a version.
  name: Google Tag Manager Sync and Version a Workspace
  slug: google-tag-manager-sync-and-version-workspace-workflow
- description: Create a workspace, create a trigger, then create a tag that fires on it.
  name: Google Tag Manager Wire a Trigger-Fired Tag
  slug: google-tag-manager-trigger-fired-tag-workflow
- description: Create a workspace, create a variable, then create a tag that consumes it.
  name: Google Tag Manager Build a Variable-Backed Tag
  slug: google-tag-manager-variable-backed-tag-workflow
- description: Freeze a workspace into a container version and publish it live.
  name: Google Tag Manager Version and Publish a Workspace
  slug: google-tag-manager-version-and-publish-workspace-workflow
artifact_total: 179
collections:
- collection_type: postman
  name: Google Tag Manager API
  slug: postman-google-tag-manager-api-v2
- collection_type: open
  name: Google Tag Manager Accounts API
  slug: open-google-tag-manager-accounts-api
- collection_type: open
  name: Google Tag Manager API
  slug: open-google-tag-manager-api-v2
- collection_type: open
  name: Google Tag Manager Accounts Containers API
  slug: open-google-tag-manager-containers-api
- collection_type: open
  name: Google Tag Manager Accounts Tagmanager API
  slug: open-google-tag-manager-tagmanager-api
- collection_type: open
  name: Google Tag Manager Accounts Triggers API
  slug: open-google-tag-manager-triggers-api
- collection_type: open
  name: Google Tag Manager Accounts User Permissions API
  slug: open-google-tag-manager-user-permissions-api
- collection_type: open
  name: Google Tag Manager Accounts Variables API
  slug: open-google-tag-manager-variables-api
- collection_type: open
  name: Google Tag Manager Accounts Versions API
  slug: open-google-tag-manager-versions-api
- collection_type: open
  name: Google Tag Manager Accounts Workspaces API
  slug: open-google-tag-manager-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/google-tag-manager/rules/google-tag-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-tag-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/rules/google-tag-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/google-tag-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/rules/google-tag-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-tag-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/json-ld/google-tag-manager-v2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-tag-manager-v2-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-tag-manager/vocabulary/google-tag-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-tag-manager-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/hosts/google-tag-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-tag-manager-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-tag-manager/integrations/google-tag-manager-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-tag-manager-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-tag-manager/finops/google-tag-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/google-tag-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://marketingplatform.google.com/about/tag-manager/
- group: other
  href: https://artifacts.apis.io/google-tag-manager/capabilities/google-tag-manager-capability-edges.yml
  title: Google Tag Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/google-tag-manager-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-tag-manager/agentic-access/google-tag-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-tag-manager-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/google-tag-manager/packages/google-tag-manager-packages.yml
  title: ''
  type: Packages
  url: packages/google-tag-manager-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-tag-manager/well-known/google-tag-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-tag-manager-well-known.yml
- group: agent
  href: https://artifacts.apis.io/google-tag-manager/mcp/google-tag-manager-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/google-tag-manager-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-tag-manager/skills/_index.yml
  title: Google Tag Manager Agent Skills (6 packaged flows)
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/google-tag-manager/sandbox/google-tag-manager-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-tag-manager-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/google-tag-manager/well-known/google-tag-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-tag-manager-security.txt
- group: auth
  href: https://artifacts.apis.io/google-tag-manager/security/google-tag-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-tag-manager-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://support.google.com/marketingplatform/answer/9013962
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: commercial
  href: https://artifacts.apis.io/google-tag-manager/plans/google-tag-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-tag-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-tag-manager/rate-limits/google-tag-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-tag-manager-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://marketingplatform.google.com/about/tag-manager/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/tag-platform/tag-manager/api/reference/rest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: agent
  href: https://artifacts.apis.io/google-tag-manager/llms/google-tag-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-tag-manager-llms.txt
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-accounts-api-overlay.yaml
  title: Google Tag Manager Accounts API enhancements
  type: Overlay
  url: overlays/google-tag-manager-accounts-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-containers-api-overlay.yaml
  title: Google Tag Manager Containers API enhancements
  type: Overlay
  url: overlays/google-tag-manager-containers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-tag-manager-api-overlay.yaml
  title: Google Tag Manager Tagmanager API enhancements
  type: Overlay
  url: overlays/google-tag-manager-tag-manager-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-triggers-api-overlay.yaml
  title: Google Tag Manager Triggers API enhancements
  type: Overlay
  url: overlays/google-tag-manager-triggers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-user-permissions-api-overlay.yaml
  title: Google Tag Manager User Permissions API enhancements
  type: Overlay
  url: overlays/google-tag-manager-user-permissions-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-variables-api-overlay.yaml
  title: Google Tag Manager Variables API enhancements
  type: Overlay
  url: overlays/google-tag-manager-variables-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-versions-api-overlay.yaml
  title: Google Tag Manager Versions API enhancements
  type: Overlay
  url: overlays/google-tag-manager-versions-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/overlays/google-tag-manager-workspaces-api-overlay.yaml
  title: Google Tag Manager Workspaces API enhancements
  type: Overlay
  url: overlays/google-tag-manager-workspaces-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/conformance/google-tag-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-tag-manager-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/errors/google-tag-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-tag-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/lifecycle/google-tag-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-tag-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/conventions/google-tag-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-tag-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/data-model/google-tag-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-tag-manager-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/components/google-tag-manager-components.yml
  title: ''
  type: Components
  url: components/google-tag-manager-components.yml
- group: operate
  href: https://artifacts.apis.io/google-tag-manager/changelog/google-tag-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-tag-manager-changelog.yml
- group: auth
  href: https://artifacts.apis.io/google-tag-manager/security/google-tag-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-tag-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-tag-manager/security/google-tag-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-tag-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-tag-manager/authentication/google-tag-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-tag-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-tag-manager/scopes/google-tag-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-tag-manager-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-tag-manager/overview
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-audit-container-versions-workflow.yml
  title: Google Tag Manager Audit Container Versions
  type: Arazzo
  url: arazzo/google-tag-manager-audit-container-versions-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-bootstrap-live-container-workflow.yml
  title: Google Tag Manager Bootstrap a Live Container
  type: Arazzo
  url: arazzo/google-tag-manager-bootstrap-live-container-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-build-and-publish-tag-workflow.yml
  title: Google Tag Manager Build and Publish a Tag End to End
  type: Arazzo
  url: arazzo/google-tag-manager-build-and-publish-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-grant-user-permission-workflow.yml
  title: Google Tag Manager Grant a User Permission
  type: Arazzo
  url: arazzo/google-tag-manager-grant-user-permission-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-inspect-live-version-workflow.yml
  title: Google Tag Manager Inspect the Live Container Version
  type: Arazzo
  url: arazzo/google-tag-manager-inspect-live-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-list-and-get-workspace-workflow.yml
  title: Google Tag Manager List and Get a Workspace
  type: Arazzo
  url: arazzo/google-tag-manager-list-and-get-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-provision-tagged-container-workflow.yml
  title: Google Tag Manager Provision a Tagged Container
  type: Arazzo
  url: arazzo/google-tag-manager-provision-tagged-container-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-safe-update-tag-workflow.yml
  title: Google Tag Manager Safely Update a Tag
  type: Arazzo
  url: arazzo/google-tag-manager-safe-update-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-sync-and-version-workspace-workflow.yml
  title: Google Tag Manager Sync and Version a Workspace
  type: Arazzo
  url: arazzo/google-tag-manager-sync-and-version-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-trigger-fired-tag-workflow.yml
  title: Google Tag Manager Wire a Trigger-Fired Tag
  type: Arazzo
  url: arazzo/google-tag-manager-trigger-fired-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-variable-backed-tag-workflow.yml
  title: Google Tag Manager Build a Variable-Backed Tag
  type: Arazzo
  url: arazzo/google-tag-manager-variable-backed-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-tag-manager/arazzo/google-tag-manager-version-and-publish-workspace-workflow.yml
  title: Google Tag Manager Version and Publish a Workspace
  type: Arazzo
  url: arazzo/google-tag-manager-version-and-publish-workspace-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/tag-platform
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/tag-platform/tag-manager/api/v2/devguide
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/tag-platform/tag-manager/api/v2/authorization
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/tag-platform/tag-manager
- group: company
  title: ''
  type: Blog
  url: https://blog.google/products/marketingplatform/
- group: build
  title: ''
  type: SDKs
  url: https://developers.google.com/tag-platform/tag-manager/api/v2/libraries
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/tagmanager
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Signup
  url: https://tagmanager.google.com/
- group: start
  title: ''
  type: Login
  url: https://tagmanager.google.com/
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.google.com/tag-platform/tag-manager/api/v2/limits-quotas
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.google.com/tagmanager/answer/4620708
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/google-tag-manager
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/googlemarketingplatform
- group: design
  href: https://artifacts.apis.io/google-tag-manager/rules/google-tag-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-tag-manager-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/google-tag-manager/terms/google-tag-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-tag-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/privacy/google-tag-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-tag-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/compliance/google-tag-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/google-tag-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/google-tag-manager/eligibility/google-tag-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-tag-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-tag-manager/ai-preferences/google-tag-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-tag-manager-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-tag-manager/data-license/google-tag-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-tag-manager-data-license.yml
created: '2024-01-01'
description: 'Google Tag Manager is a tag management system that lets teams deploy and update measurement codes and related code fragments — collectively known as tags — on a website, mobile app, or server-side container without editing site code on every change. The Tag Manager API v2 exposes that configuration programmatically: accounts, containers, workspaces, tags, triggers, variables, container versions, and user permissions, across web, iOS, Android, AMP, and server-side usage contexts. Changes are staged in a workspace, frozen into an immutable container version, and then published to live traffic, with fingerprint-based optimistic concurrency guarding every write. Access is OAuth 2.0 only, with seven granular scopes separating read, edit, publish, and user-management rights.'
examples:
- key_count: 1
  name: Google Tag Manager V2 Account Access Example
  slug: google-tag-manager-v2-account-access-example
- key_count: 6
  name: Google Tag Manager V2 Account Example
  slug: google-tag-manager-v2-account-example
- key_count: 2
  name: Google Tag Manager V2 Account Features Example
  slug: google-tag-manager-v2-account-features-example
- key_count: 2
  name: Google Tag Manager V2 Condition Example
  slug: google-tag-manager-v2-condition-example
- key_count: 1
  name: Google Tag Manager V2 Consent Settings Example
  slug: google-tag-manager-v2-consent-settings-example
- key_count: 2
  name: Google Tag Manager V2 Container Access Example
  slug: google-tag-manager-v2-container-access-example
- key_count: 12
  name: Google Tag Manager V2 Container Example
  slug: google-tag-manager-v2-container-example
- key_count: 14
  name: Google Tag Manager V2 Container Features Example
  slug: google-tag-manager-v2-container-features-example
- key_count: 12
  name: Google Tag Manager V2 Container Version Example
  slug: google-tag-manager-v2-container-version-example
- key_count: 9
  name: Google Tag Manager V2 Container Version Header Example
  slug: google-tag-manager-v2-container-version-header-example
- key_count: 2
  name: Google Tag Manager V2 Create Container Version Request Version Options Example
  slug: google-tag-manager-v2-create-container-version-request-version-options-example
- key_count: 2
  name: Google Tag Manager V2 Create Container Version Response Example
  slug: google-tag-manager-v2-create-container-version-response-example
- key_count: 1
  name: Google Tag Manager V2 Entity Example
  slug: google-tag-manager-v2-entity-example
- key_count: 1
  name: Google Tag Manager V2 Format Value Example
  slug: google-tag-manager-v2-format-value-example
- key_count: 2
  name: Google Tag Manager V2 Get Workspace Status Response Example
  slug: google-tag-manager-v2-get-workspace-status-response-example
- key_count: 2
  name: Google Tag Manager V2 List Accounts Response Example
  slug: google-tag-manager-v2-list-accounts-response-example
- key_count: 2
  name: Google Tag Manager V2 List Container Versions Response Example
  slug: google-tag-manager-v2-list-container-versions-response-example
- key_count: 2
  name: Google Tag Manager V2 List Containers Response Example
  slug: google-tag-manager-v2-list-containers-response-example
- key_count: 2
  name: Google Tag Manager V2 List Tags Response Example
  slug: google-tag-manager-v2-list-tags-response-example
- key_count: 2
  name: Google Tag Manager V2 List Triggers Response Example
  slug: google-tag-manager-v2-list-triggers-response-example
- key_count: 2
  name: Google Tag Manager V2 List User Permissions Response Example
  slug: google-tag-manager-v2-list-user-permissions-response-example
- key_count: 2
  name: Google Tag Manager V2 List Variables Response Example
  slug: google-tag-manager-v2-list-variables-response-example
- key_count: 2
  name: Google Tag Manager V2 List Workspaces Response Example
  slug: google-tag-manager-v2-list-workspaces-response-example
- key_count: 0
  name: Google Tag Manager V2 Merge Conflict Example
  slug: google-tag-manager-v2-merge-conflict-example
- key_count: 6
  name: Google Tag Manager V2 Parameter Example
  slug: google-tag-manager-v2-parameter-example
- key_count: 1
  name: Google Tag Manager V2 Publish Container Version Response Example
  slug: google-tag-manager-v2-publish-container-version-response-example
- key_count: 0
  name: Google Tag Manager V2 Revert Tag Response Example
  slug: google-tag-manager-v2-revert-tag-response-example
- key_count: 0
  name: Google Tag Manager V2 Revert Trigger Response Example
  slug: google-tag-manager-v2-revert-trigger-response-example
- key_count: 0
  name: Google Tag Manager V2 Revert Variable Response Example
  slug: google-tag-manager-v2-revert-variable-response-example
- key_count: 2
  name: Google Tag Manager V2 Setup Tag Example
  slug: google-tag-manager-v2-setup-tag-example
- key_count: 2
  name: Google Tag Manager V2 Sync Status Example
  slug: google-tag-manager-v2-sync-status-example
- key_count: 1
  name: Google Tag Manager V2 Sync Workspace Response Example
  slug: google-tag-manager-v2-sync-workspace-response-example
- key_count: 22
  name: Google Tag Manager V2 Tag Example
  slug: google-tag-manager-v2-tag-example
- key_count: 2
  name: Google Tag Manager V2 Teardown Tag Example
  slug: google-tag-manager-v2-teardown-tag-example
- key_count: 15
  name: Google Tag Manager V2 Trigger Example
  slug: google-tag-manager-v2-trigger-example
- key_count: 4
  name: Google Tag Manager V2 User Permission Example
  slug: google-tag-manager-v2-user-permission-example
- key_count: 16
  name: Google Tag Manager V2 Variable Example
  slug: google-tag-manager-v2-variable-example
- key_count: 8
  name: Google Tag Manager V2 Workspace Example
  slug: google-tag-manager-v2-workspace-example
features:
- description: List and manage Google Tag Manager accounts with full access control.
  name: Account Management
- description: Create, update, delete, and configure containers for web, mobile, and server-side tagging.
  name: Container Management
- description: Create and manage workspaces for collaborative tag development with conflict resolution.
  name: Workspace Management
- description: Create, update, delete, and revert tags with full parameter and firing trigger configuration.
  name: Tag Configuration
- description: Define triggers that control when and how tags fire based on events and conditions.
  name: Trigger Configuration
- description: Create and manage variables that provide dynamic values to tags and triggers.
  name: Variable Management
- description: Create, publish, and manage container versions with rollback capabilities.
  name: Version Control
- description: Manage user access and permissions at the account and container level.
  name: User Permissions
- description: Build custom server-side tags, clients, and variables for server-to-server data collection.
  name: Server-Side Tagging
- description: Structured data layer for passing information between your website and Tag Manager.
  name: Data Layer
finops:
- has_sources: true
  method: derived
  name: Google Tag Manager Finops
  primary_unit: ''
  service_category: ''
  slug: google-tag-manager-finops
  template: true
image: https://www.gstatic.com/analytics-suite/header/suite/v2/ic_tag_manager.svg
integrations:
- description: Native integration with Google Analytics 4 for event tracking and measurement.
  name: Google Analytics
- description: Deploy Google Ads conversion tracking and remarketing tags with built-in templates.
  name: Google Ads
- description: Integrate with Campaign Manager, Display & Video 360, and Search Ads 360.
  name: Google Marketing Platform
- description: Deploy and manage Facebook Pixel tracking with community template support.
  name: Facebook Pixel
- description: Integrate with consent management platforms for privacy-compliant tag firing.
  name: Consent Management Platforms
json_schemas:
- name: Google Tag Manager Container
  property_count: 13
  slug: google-tag-manager-container
- name: AccountAccess
  property_count: 1
  slug: google-tag-manager-v2-account-access
- name: AccountFeatures
  property_count: 2
  slug: google-tag-manager-v2-account-features
- name: Account
  property_count: 6
  slug: google-tag-manager-v2-account
- name: Condition
  property_count: 2
  slug: google-tag-manager-v2-condition
- name: ConsentSettings
  property_count: 1
  slug: google-tag-manager-v2-consent-settings
- name: ContainerAccess
  property_count: 2
  slug: google-tag-manager-v2-container-access
- name: ContainerFeatures
  property_count: 14
  slug: google-tag-manager-v2-container-features
- name: Container
  property_count: 12
  slug: google-tag-manager-v2-container
- name: ContainerVersionHeader
  property_count: 9
  slug: google-tag-manager-v2-container-version-header
- name: ContainerVersion
  property_count: 12
  slug: google-tag-manager-v2-container-version
- name: CreateContainerVersionRequestVersionOptions
  property_count: 2
  slug: google-tag-manager-v2-create-container-version-request-version-options
- name: CreateContainerVersionResponse
  property_count: 2
  slug: google-tag-manager-v2-create-container-version-response
- name: Entity
  property_count: 1
  slug: google-tag-manager-v2-entity
- name: FormatValue
  property_count: 1
  slug: google-tag-manager-v2-format-value
- name: GetWorkspaceStatusResponse
  property_count: 2
  slug: google-tag-manager-v2-get-workspace-status-response
- name: ListAccountsResponse
  property_count: 2
  slug: google-tag-manager-v2-list-accounts-response
- name: ListContainerVersionsResponse
  property_count: 2
  slug: google-tag-manager-v2-list-container-versions-response
- name: ListContainersResponse
  property_count: 2
  slug: google-tag-manager-v2-list-containers-response
- name: ListTagsResponse
  property_count: 2
  slug: google-tag-manager-v2-list-tags-response
- name: ListTriggersResponse
  property_count: 2
  slug: google-tag-manager-v2-list-triggers-response
- name: ListUserPermissionsResponse
  property_count: 2
  slug: google-tag-manager-v2-list-user-permissions-response
- name: ListVariablesResponse
  property_count: 2
  slug: google-tag-manager-v2-list-variables-response
- name: ListWorkspacesResponse
  property_count: 2
  slug: google-tag-manager-v2-list-workspaces-response
- name: MergeConflict
  property_count: 0
  slug: google-tag-manager-v2-merge-conflict
- name: Parameter
  property_count: 6
  slug: google-tag-manager-v2-parameter
- name: PublishContainerVersionResponse
  property_count: 1
  slug: google-tag-manager-v2-publish-container-version-response
- name: RevertTagResponse
  property_count: 0
  slug: google-tag-manager-v2-revert-tag-response
- name: RevertTriggerResponse
  property_count: 0
  slug: google-tag-manager-v2-revert-trigger-response
- name: RevertVariableResponse
  property_count: 0
  slug: google-tag-manager-v2-revert-variable-response
- name: SetupTag
  property_count: 2
  slug: google-tag-manager-v2-setup-tag
- name: SyncStatus
  property_count: 2
  slug: google-tag-manager-v2-sync-status
- name: SyncWorkspaceResponse
  property_count: 1
  slug: google-tag-manager-v2-sync-workspace-response
- name: Tag
  property_count: 22
  slug: google-tag-manager-v2-tag
- name: TeardownTag
  property_count: 2
  slug: google-tag-manager-v2-teardown-tag
- name: Trigger
  property_count: 15
  slug: google-tag-manager-v2-trigger
- name: UserPermission
  property_count: 4
  slug: google-tag-manager-v2-user-permission
- name: Variable
  property_count: 16
  slug: google-tag-manager-v2-variable
- name: Workspace
  property_count: 8
  slug: google-tag-manager-v2-workspace
json_structures:
- name: Google Tag Manager V2 Account Access Structure
  property_count: 1
  slug: google-tag-manager-v2-account-access-structure
- name: Google Tag Manager V2 Account Features Structure
  property_count: 2
  slug: google-tag-manager-v2-account-features-structure
- name: Google Tag Manager V2 Account Structure
  property_count: 6
  slug: google-tag-manager-v2-account-structure
- name: Google Tag Manager V2 Condition Structure
  property_count: 2
  slug: google-tag-manager-v2-condition-structure
- name: Google Tag Manager V2 Consent Settings Structure
  property_count: 1
  slug: google-tag-manager-v2-consent-settings-structure
- name: Google Tag Manager V2 Container Access Structure
  property_count: 2
  slug: google-tag-manager-v2-container-access-structure
- name: Google Tag Manager V2 Container Features Structure
  property_count: 14
  slug: google-tag-manager-v2-container-features-structure
- name: Google Tag Manager V2 Container Structure
  property_count: 12
  slug: google-tag-manager-v2-container-structure
- name: Google Tag Manager V2 Container Version Header Structure
  property_count: 9
  slug: google-tag-manager-v2-container-version-header-structure
- name: Google Tag Manager V2 Container Version Structure
  property_count: 12
  slug: google-tag-manager-v2-container-version-structure
- name: Google Tag Manager V2 Create Container Version Request Version Options Structure
  property_count: 2
  slug: google-tag-manager-v2-create-container-version-request-version-options-structure
- name: Google Tag Manager V2 Create Container Version Response Structure
  property_count: 2
  slug: google-tag-manager-v2-create-container-version-response-structure
- name: Google Tag Manager V2 Entity Structure
  property_count: 1
  slug: google-tag-manager-v2-entity-structure
- name: Google Tag Manager V2 Format Value Structure
  property_count: 1
  slug: google-tag-manager-v2-format-value-structure
- name: Google Tag Manager V2 Get Workspace Status Response Structure
  property_count: 2
  slug: google-tag-manager-v2-get-workspace-status-response-structure
- name: Google Tag Manager V2 List Accounts Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-accounts-response-structure
- name: Google Tag Manager V2 List Container Versions Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-container-versions-response-structure
- name: Google Tag Manager V2 List Containers Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-containers-response-structure
- name: Google Tag Manager V2 List Tags Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-tags-response-structure
- name: Google Tag Manager V2 List Triggers Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-triggers-response-structure
- name: Google Tag Manager V2 List User Permissions Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-user-permissions-response-structure
- name: Google Tag Manager V2 List Variables Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-variables-response-structure
- name: Google Tag Manager V2 List Workspaces Response Structure
  property_count: 2
  slug: google-tag-manager-v2-list-workspaces-response-structure
- name: Google Tag Manager V2 Merge Conflict Structure
  property_count: 0
  slug: google-tag-manager-v2-merge-conflict-structure
- name: Google Tag Manager V2 Parameter Structure
  property_count: 6
  slug: google-tag-manager-v2-parameter-structure
- name: Google Tag Manager V2 Publish Container Version Response Structure
  property_count: 1
  slug: google-tag-manager-v2-publish-container-version-response-structure
- name: Google Tag Manager V2 Revert Tag Response Structure
  property_count: 0
  slug: google-tag-manager-v2-revert-tag-response-structure
- name: Google Tag Manager V2 Revert Trigger Response Structure
  property_count: 0
  slug: google-tag-manager-v2-revert-trigger-response-structure
- name: Google Tag Manager V2 Revert Variable Response Structure
  property_count: 0
  slug: google-tag-manager-v2-revert-variable-response-structure
- name: Google Tag Manager V2 Setup Tag Structure
  property_count: 2
  slug: google-tag-manager-v2-setup-tag-structure
- name: Google Tag Manager V2 Sync Status Structure
  property_count: 2
  slug: google-tag-manager-v2-sync-status-structure
- name: Google Tag Manager V2 Sync Workspace Response Structure
  property_count: 1
  slug: google-tag-manager-v2-sync-workspace-response-structure
- name: Google Tag Manager V2 Tag Structure
  property_count: 22
  slug: google-tag-manager-v2-tag-structure
- name: Google Tag Manager V2 Teardown Tag Structure
  property_count: 2
  slug: google-tag-manager-v2-teardown-tag-structure
- name: Google Tag Manager V2 Trigger Structure
  property_count: 15
  slug: google-tag-manager-v2-trigger-structure
- name: Google Tag Manager V2 User Permission Structure
  property_count: 4
  slug: google-tag-manager-v2-user-permission-structure
- name: Google Tag Manager V2 Variable Structure
  property_count: 16
  slug: google-tag-manager-v2-variable-structure
- name: Google Tag Manager V2 Workspace Structure
  property_count: 8
  slug: google-tag-manager-v2-workspace-structure
jsonld:
- class_count: 8
  name: Google Tag Manager Context
  property_count: 8
  slug: google-tag-manager-context
- class_count: 0
  name: Google Tag Manager V2 Context
  property_count: 0
  slug: google-tag-manager-v2-context
layout: provider
modified: '2026-08-13'
name: Google Tag Manager
nav: Providers
network: true
overview: 'Google Tag Manager is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, and 1 more. Tagged areas include Analytics, Conversion Tracking, Marketing, Tag Management, and Tracking.


  The Google Tag Manager catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Tag Manager''s developer surface includes sandbox, pricing, API reference, changelog, authentication, developer portal, getting-started guide, and 73 more developer resources.'
plans:
- name: Google Tag Manager Plans Pricing
  plan_count: 2
  slug: google-tag-manager-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Google Tag Manager Rate Limits
  slug: google-tag-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Tag Manager — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-tag-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Google Tag Manager API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 6
  slug: google-tag-manager-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Google Tag Manager API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 5
  slug: google-tag-manager-spectral-rules
scopes:
- name: Google Tag Manager Scopes
  scope_count: 7
  slug: google-tag-manager-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.2
  coverage:
    artifact_dirs: 52
    catalog_earned: 75.4
    catalog_earned_first_party: 16.0
    catalog_gap: 39.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 45.5
    contract_quality: 78.1
    developer_ergonomics: 68.0
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-tag-manager/google-tag-manager-2026-06-20T182239.png
security:
- kind: authentication
  name: Google Tag Manager Authentication
  slug: google-tag-manager-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Tag Manager Domain Security
  slug: google-tag-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Tag Manager Vulnerability Disclosure
  slug: google-tag-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Tag Manager Trust Center
  slug: google-tag-manager-trust-center
  summary_line: ISO/IEC 27001
skill_count: 6
skills:
- name: audit-live-container
  slug: google-tag-manager-audit-live-container
  url: https://artifacts.apis.io/google-tag-manager/skills/google-tag-manager-audit-live-container.md
- name: build-and-publish-tag
  slug: google-tag-manager-build-and-publish-tag
  url: https://artifacts.apis.io/google-tag-manager/skills/google-tag-manager-build-and-publish-tag.md
- name: manage-user-permissions
  slug: google-tag-manager-manage-user-permissions
  url: https://artifacts.apis.io/google-tag-manager/skills/google-tag-manager-manage-user-permissions.md
- name: provision-container
  slug: google-tag-manager-provision-container
  url: https://artifacts.apis.io/google-tag-manager/skills/google-tag-manager-provision-container.md
- name: safe-update-and-revert
  slug: google-tag-manager-safe-update-and-revert
  url: https://artifacts.apis.io/google-tag-manager/skills/google-tag-manager-safe-update-and-revert.md
- name: sync-and-resolve-workspace
  slug: google-tag-manager-sync-and-resolve-workspace
  url: https://artifacts.apis.io/google-tag-manager/skills/google-tag-manager-sync-and-resolve-workspace.md
slug: google-tag-manager
tags:
- Analytics
- Conversion Tracking
- Marketing
- Tag Management
- Tracking
use_cases:
- description: Deploy and manage marketing and analytics tags without modifying website code.
  name: Marketing Tag Deployment
- description: Track conversions across multiple advertising platforms with centralized tag management.
  name: Conversion Tracking
- description: Implement consent-based tag firing and data collection policies for GDPR and CCPA compliance.
  name: Privacy Compliance
- description: Deploy and manage A/B testing tags and experiment configurations across web properties.
  name: A/B Testing
- description: Process data server-side for improved performance, accuracy, and privacy compliance.
  name: Server-Side Data Collection
website: https://marketingplatform.google.com/about/tag-manager/
---
