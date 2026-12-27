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
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 192
  human_in_the_loop: 9
  name: Keboola Agentic Access
  operation_count: 327
  slug: keboola-agentic-access
  summary_line: 327 operations · 192 acting · 9 human-in-the-loop
api_count: 14
apis:
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Actions API from Keboola — 1 operation(s) for actions.
  name: Keboola Actions API
  slug: keboola-actions-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Admin Apps API from Keboola — 5 operation(s) for admin apps.
  name: Keboola Admin Apps API
  slug: keboola-admin-apps-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Admin Stacks API from Keboola — 1 operation(s) for admin stacks.
  name: Keboola Admin Stacks API
  slug: keboola-admin-stacks-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Admin Users API from Keboola — 5 operation(s) for admin users.
  name: Keboola Admin Users API
  slug: keboola-admin-users-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Admin Vendors API from Keboola — 3 operation(s) for admin vendors.
  name: Keboola Admin Vendors API
  slug: keboola-admin-vendors-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: App (component) management for a vendor.
  name: Keboola App API
  slug: keboola-app-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Authentication, account confirmation and MFA.
  name: Keboola Auth API
  slug: keboola-auth-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Authorize API from Keboola — 2 operation(s) for authorize.
  name: Keboola Authorize API
  slug: keboola-authorize-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The configuration API from Keboola — 26 operation(s) for configuration.
  name: Keboola Configuration API
  slug: keboola-configuration-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Configurations Jobs API from Keboola — 1 operation(s) for configurations jobs.
  name: Keboola Configurations Jobs API
  slug: keboola-configurations-jobs-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Consumers API from Keboola — 2 operation(s) for consumers.
  name: Keboola Consumers API
  slug: keboola-consumers-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Credentials API from Keboola — 3 operation(s) for credentials.
  name: Keboola Credentials API
  slug: keboola-credentials-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Credits API from Keboola — 1 operation(s) for credits.
  name: Keboola Credits API
  slug: keboola-credits-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Inspect and purge soft-deleted projects.
  name: Keboola Deleted Projects API
  slug: keboola-deleted-projects-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Description API from Keboola — 7 operation(s) for description.
  name: Keboola Description API
  slug: keboola-description-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  conformant_ops: 0
  description: The Documentation API from Keboola — 9 operation(s) for documentation.
  name: Keboola Documentation API
  slug: keboola-documentation-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Duration API from Keboola — 3 operation(s) for duration.
  name: Keboola Duration API
  slug: keboola-duration-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Encrypt API from Keboola — 1 operation(s) for encrypt.
  name: Keboola Encrypt API
  slug: keboola-encrypt-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  conformant_ops: 0
  description: The health API from Keboola — 1 operation(s) for health.
  name: Keboola Health API
  slug: keboola-health-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Import operations
  name: Keboola Import API
  slug: keboola-import-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Internal API from Keboola — 2 operation(s) for internal.
  name: Keboola Internal API
  slug: keboola-internal-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The jobs API from Keboola — 13 operation(s) for jobs.
  name: Keboola Jobs API
  slug: keboola-jobs-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Latest Configurations Jobs API from Keboola — 1 operation(s) for latest configurations jobs.
  name: Keboola Latest Configurations Jobs API
  slug: keboola-latest-configurations-jobs-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage maintainer records, their members and invitations.
  name: Keboola Maintainers API
  slug: keboola-maintainers-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Marketplaces API from Keboola — 2 operation(s) for marketplaces.
  name: Keboola Marketplaces API
  slug: keboola-marketplaces-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Migrate API from Keboola — 1 operation(s) for migrate.
  name: Keboola Migrate API
  slug: keboola-migrate-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Endpoints scoped to the current user — invitations, join requests and session tokens.
  name: Keboola My Account API
  slug: keboola-my-account-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Orchestration Rerun Plan API from Keboola — 1 operation(s) for orchestration rerun plan.
  name: Keboola Orchestration Rerun Plan API
  slug: keboola-orchestration-rerun-plan-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage organizations, their members and invitations.
  name: Keboola Organizations API
  slug: keboola-organizations-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  conformant_ops: 2
  description: The Others API from Keboola — 2 operation(s) for others.
  name: Keboola Others API
  slug: keboola-others-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Project Jobs Stats API from Keboola — 1 operation(s) for project jobs stats.
  name: Keboola Project Jobs Stats API
  slug: keboola-project-jobs-stats-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage projects, project members, invitations, join requests and per-project settings.
  name: Keboola Projects API
  slug: keboola-projects-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated read access to published apps and vendors.
  name: Keboola Public API
  slug: keboola-public-api-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The queries API from Keboola — 1 operation(s) for queries.
  name: Keboola Queries API
  slug: keboola-queries-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Resolve Config Variables API from Keboola — 1 operation(s) for resolve config variables.
  name: Keboola Resolve Config Variables API
  slug: keboola-resolve-config-variables-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The schedules API from Keboola — 4 operation(s) for schedules.
  name: Keboola Schedules API
  slug: keboola-schedules-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  conformant_ops: 0
  description: The service API from Keboola — 1 operation(s) for service.
  name: Keboola Service API
  slug: keboola-service-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The SQL Editor API from Keboola — 13 operation(s) for sql editor.
  name: Keboola SQL Editor API
  slug: keboola-sql-editor-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Run Keboola Connection CLI commands asynchronously via the commands queue.
  name: Keboola SUPER - Commands API
  slug: keboola-super-commands-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage feature flags and assign features to projects, users or organizations.
  name: Keboola SUPER - Features API
  slug: keboola-super-features-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage S3, GCS and ABS file storage backends and their credentials.
  name: Keboola SUPER - File Storage Management API
  slug: keboola-super-file-storage-management-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Read-only access to Kubernetes service accounts discovered in the stack.
  name: Keboola SUPER - Kubernetes API
  slug: keboola-super-kubernetes-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage Snowflake, BigQuery and other storage backends used by projects.
  name: Keboola SUPER - Storage Backends Management API
  slug: keboola-super-storage-backends-management-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage UI applications and their deployed versions.
  name: Keboola SUPER - UI Management API
  slug: keboola-super-ui-management-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The test API from Keboola — 1 operation(s) for test.
  name: Keboola Test API
  slug: keboola-test-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Inspect the manage token used for the request.
  name: Keboola Token Verification API
  slug: keboola-token-verification-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Manage Keboola users by super admins.
  name: Keboola Users API
  slug: keboola-users-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: The Variables API from Keboola — 4 operation(s) for variables.
  name: Keboola Variables API
  slug: keboola-variables-api
- baseURL: https://connection.keboola.com/v2/storage
  baseurl_source: declared
  description: Vendor membership and service accounts.
  name: Keboola Vendor API
  slug: keboola-vendor-api
artifact_total: 527
collections:
- collection_type: open
  name: AI Service Actions API
  slug: open-keboola-actions-api
- collection_type: open
  name: AI Service Actions Admin Apps API
  slug: open-keboola-admin-apps-api
- collection_type: open
  name: AI Service Actions Admin Stacks API
  slug: open-keboola-admin-stacks-api
- collection_type: open
  name: AI Service Actions Admin Users API
  slug: open-keboola-admin-users-api
- collection_type: open
  name: AI Service Actions Admin Vendors API
  slug: open-keboola-admin-vendors-api
- collection_type: open
  name: AI Service Actions App API
  slug: open-keboola-app-api
- collection_type: open
  name: AI Service Actions Auth API
  slug: open-keboola-auth-api
- collection_type: open
  name: AI Service Actions Authorize API
  slug: open-keboola-authorize-api
- collection_type: open
  name: AI Service Actions Branch metadata API
  slug: open-keboola-branch-metadata-api
- collection_type: open
  name: AI Service Actions Buckets API
  slug: open-keboola-buckets-api
- collection_type: open
  name: AI Service Actions Columns API
  slug: open-keboola-columns-api
- collection_type: open
  name: AI Service Actions Component Configuration Metadata API
  slug: open-keboola-component-configuration-metadata-api
- collection_type: open
  name: AI Service Actions Component Configuration Row Versions API
  slug: open-keboola-component-configuration-row-versions-api
- collection_type: open
  name: AI Service Actions Component Configuration Rows API
  slug: open-keboola-component-configuration-rows-api
- collection_type: open
  name: AI Service Actions Component Configuration Versions API
  slug: open-keboola-component-configuration-versions-api
- collection_type: open
  name: AI Service Actions Component Configurations API
  slug: open-keboola-component-configurations-api
- collection_type: open
  name: AI Service Actions Components API
  slug: open-keboola-components-api
- collection_type: open
  name: AI Service Actions configuration API
  slug: open-keboola-configuration-api
- collection_type: open
  name: AI Service Actions Configurations Jobs API
  slug: open-keboola-configurations-jobs-api
- collection_type: open
  name: AI Service Actions Consumers API
  slug: open-keboola-consumers-api
- collection_type: open
  name: AI Service Actions Credentials API
  slug: open-keboola-credentials-api
- collection_type: open
  name: AI Service Actions Credits API
  slug: open-keboola-credits-api
- collection_type: open
  name: AI Service Actions Data Apps API
  slug: open-keboola-data-apps-api
- collection_type: open
  name: AI Service Actions Deleted Projects API
  slug: open-keboola-deleted-projects-api
- collection_type: open
  name: AI Service Actions Description API
  slug: open-keboola-description-api
- collection_type: open
  name: AI Service Actions Documentation API
  slug: open-keboola-documentation-api
- collection_type: open
  name: AI Service Actions Duration API
  slug: open-keboola-duration-api
- collection_type: open
  name: AI Service Actions Encrypt API
  slug: open-keboola-encrypt-api
- collection_type: open
  name: AI Service Actions Events API
  slug: open-keboola-events-api
- collection_type: open
  name: AI Service Actions Files API
  slug: open-keboola-files-api
- collection_type: open
  name: AI Service Actions Git API
  slug: open-keboola-git-api
- collection_type: open
  name: AI Service Actions health API
  slug: open-keboola-health-api
- collection_type: open
  name: AI Service Actions import API
  slug: open-keboola-import-api
- collection_type: open
  name: AI Service Actions Internal API
  slug: open-keboola-internal-api
- collection_type: open
  name: AI Service Actions jobs API
  slug: open-keboola-jobs-api
- collection_type: open
  name: AI Service Actions Latest Configurations Jobs API
  slug: open-keboola-latest-configurations-jobs-api
- collection_type: open
  name: AI Service Actions Maintainers API
  slug: open-keboola-maintainers-api
- collection_type: open
  name: AI Service Actions Marketplaces API
  slug: open-keboola-marketplaces-api
- collection_type: open
  name: AI Service Actions Merge Requests API
  slug: open-keboola-merge-requests-api
- collection_type: open
  name: AI Service Actions Migrate API
  slug: open-keboola-migrate-api
- collection_type: open
  name: AI Service Actions My Account API
  slug: open-keboola-my-account-api
- collection_type: open
  name: AI Service Actions Notifications API
  slug: open-keboola-notifications-api
- collection_type: open
  name: AI Service Actions Orchestration Rerun Plan API
  slug: open-keboola-orchestration-rerun-plan-api
- collection_type: open
  name: AI Service Actions Organizations API
  slug: open-keboola-organizations-api
- collection_type: open
  name: AI Service Actions Others API
  slug: open-keboola-others-api
- collection_type: open
  name: AI Service Actions Project Jobs Stats API
  slug: open-keboola-project-jobs-stats-api
- collection_type: open
  name: AI Service Actions Project Subscriptions API
  slug: open-keboola-project-subscriptions-api
- collection_type: open
  name: AI Service Actions Projects API
  slug: open-keboola-projects-api
- collection_type: open
  name: AI Service Actions Public API API
  slug: open-keboola-public-api-api
- collection_type: open
  name: AI Service Actions queries API
  slug: open-keboola-queries-api
- collection_type: open
  name: AI Service Actions Resolve Config Variables API
  slug: open-keboola-resolve-config-variables-api
- collection_type: open
  name: AI Service Actions Runtimes API
  slug: open-keboola-runtimes-api
- collection_type: open
  name: AI Service Actions Sandboxes API
  slug: open-keboola-sandboxes-api
- collection_type: open
  name: AI Service Actions schedules API
  slug: open-keboola-schedules-api
- collection_type: open
  name: AI Service Actions Search API
  slug: open-keboola-search-api
- collection_type: open
  name: AI Actions service API
  slug: open-keboola-service-api
- collection_type: open
  name: AI Service Actions Shared Buckets API
  slug: open-keboola-shared-buckets-api
- collection_type: open
  name: AI Service Actions SQL Editor API
  slug: open-keboola-sql-editor-api
- collection_type: open
  name: AI Service Actions Storage API
  slug: open-keboola-storage-api
- collection_type: open
  name: AI Service Actions Storage Buckets API
  slug: open-keboola-storage-buckets-api
- collection_type: open
  name: AI Service Actions Storage Jobs API
  slug: open-keboola-storage-jobs-api
- collection_type: open
  name: AI Service Actions SUPER - Commands API
  slug: open-keboola-super-commands-api
- collection_type: open
  name: AI Service Actions SUPER - Features API
  slug: open-keboola-super-features-api
- collection_type: open
  name: AI Service Actions SUPER - File Storage Management API
  slug: open-keboola-super-file-storage-management-api
- collection_type: open
  name: AI Service Actions SUPER - Kubernetes API
  slug: open-keboola-super-kubernetes-api
- collection_type: open
  name: AI Service Actions SUPER - Storage Backends Management API
  slug: open-keboola-super-storage-backends-management-api
- collection_type: open
  name: AI Service Actions SUPER - UI Management API
  slug: open-keboola-super-ui-management-api
- collection_type: open
  name: AI Service Actions Tables API
  slug: open-keboola-tables-api
- collection_type: open
  name: AI Service Actions test API
  slug: open-keboola-test-api
- collection_type: open
  name: AI Service Actions Tickets API
  slug: open-keboola-tickets-api
- collection_type: open
  name: AI Service Actions Token Verification API
  slug: open-keboola-token-verification-api
- collection_type: open
  name: AI Service Actions Tokens API
  slug: open-keboola-tokens-api
- collection_type: open
  name: AI Service Actions Triggers API
  slug: open-keboola-triggers-api
- collection_type: open
  name: AI Service Actions Users API
  slug: open-keboola-users-api
- collection_type: open
  name: AI Service Actions Validate API
  slug: open-keboola-validate-api
- collection_type: open
  name: AI Service Actions Variables API
  slug: open-keboola-variables-api
- collection_type: open
  name: AI Service Actions Vendor API
  slug: open-keboola-vendor-api
- collection_type: open
  name: AI Service Actions Webalize API
  slug: open-keboola-webalize-api
- collection_type: open
  name: AI Service Actions Workspaces API
  slug: open-keboola-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/keboola/capabilities/keboola-capability-edges.yml
  title: Keboola Business Capability Map
  type: CapabilityMap
  url: capabilities/keboola-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keboola/agentic-access/keboola-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keboola-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keboola/security/keboola-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keboola-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keboola/security/keboola-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keboola-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keboola/security/keboola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keboola-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keboola/authentication/keboola-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keboola-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.keboola.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.keboola.com/
- group: docs
  title: ''
  type: UserDocumentation
  url: https://help.keboola.com/
- group: start
  title: ''
  type: APIPortal
  url: https://api.keboola.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/keboola
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keboola
- group: company
  title: ''
  type: Blog
  url: https://www.keboola.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keboola.com/business-solutions/pay-as-you-go-pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keboola.com/
- group: other
  title: ''
  type: X
  url: https://x.com/keboola
- group: build
  title: ''
  type: CLI
  url: https://developers.keboola.com/cli/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/keboola/mcp-server
- group: build
  title: ''
  type: PythonSDK
  url: https://pypi.org/project/kbcstorage
- group: start
  title: ''
  type: ComponentRegistry
  url: https://components.keboola.com/
- group: commercial
  href: https://artifacts.apis.io/keboola/plans/keboola-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keboola-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keboola/rate-limits/keboola-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keboola-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keboola/finops/keboola-finops.yml
  title: ''
  type: FinOps
  url: finops/keboola-finops.yml
- group: other
  href: https://artifacts.apis.io/keboola/compliance/keboola-compliance.yml
  title: ''
  type: Attestations
  url: compliance/keboola-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/keboola/crm-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/keboola/ai-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/keboola/agnes-infra-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/keboola/agnes-demo-marketplace
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.keboola.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://keboola.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Keboola is a data operations platform providing a comprehensive REST API for managing data pipelines, storage buckets, transformations, configurations, orchestrations, and component jobs. The platform enables teams to build, automate, and scale data workflows across multiple cloud backends including Snowflake, BigQuery, and DuckDB, with support for 700+ data connectors.
examples:
- key_count: 1
  name: Ai Api Healthcheck Response 200
  slug: ai-api-healthCheck-response-200
- key_count: 3
  name: Ai Api Index Response 200
  slug: ai-api-index-response-200
- key_count: 3
  name: Billing Api Marketplaces.Confirmsubscription Request
  slug: billing-api-marketplaces.confirmSubscription-request
- key_count: 2
  name: Billing Api Marketplaces.Resolvetoken Request
  slug: billing-api-marketplaces.resolveToken-request
- key_count: 11
  name: Billing Api Marketplaces.Resolvetoken Response 200
  slug: billing-api-marketplaces.resolveToken-response-200
- key_count: 11
  name: Editor Api Getsqleditorsessioncredentials Response 200
  slug: editor-api-getSqlEditorSessionCredentials-response-200
- key_count: 1
  name: Editor Api Getsqleditorsessionschema Response 200
  slug: editor-api-getSqlEditorSessionSchema-response-200
- key_count: 1
  name: Editor Api Gettableddl Response 200
  slug: editor-api-getTableDDL-response-200
- key_count: 1
  name: Editor Api Healthcheck Response 200
  slug: editor-api-healthCheck-response-200
- key_count: 3
  name: Editor Api Index Response 200
  slug: editor-api-index-response-200
- key_count: 1
  name: Encryption Api Encryptdata Request
  slug: encryption-api-encryptData-request
- key_count: 1
  name: Encryption Api Encryptdata Response 200
  slug: encryption-api-encryptData-response-200
- key_count: 1
  name: Encryption Api Healthcheck Response 200
  slug: encryption-api-healthCheck-response-200
- key_count: 3
  name: Encryption Api Index Response 200
  slug: encryption-api-index-response-200
- key_count: 11
  name: Notifications Api Createsubscription Request
  slug: notifications-api-createSubscription-request
- key_count: 1
  name: Notifications Api Postevent Request
  slug: notifications-api-postEvent-request
- key_count: 3
  name: Notifications Api Postnotification Request
  slug: notifications-api-postNotification-request
- key_count: 2
  name: Oauth Broker Api Healthcheck Response 200
  slug: oauth-broker-api-healthCheck-response-200
- key_count: 9
  name: Queue Api Createjob Request
  slug: queue-api-createJob-request
- key_count: 3
  name: Sandboxes Api Getappproxyconfig Response 200
  slug: sandboxes-api-getAppProxyConfig-response-200
- key_count: 2
  name: Sandboxes Api Healthcheck Response 200
  slug: sandboxes-api-healthCheck-response-200
- key_count: 2
  name: Scheduler Api Activate Request
  slug: scheduler-api-activate-request
- key_count: 2
  name: Vault Api Createvariable Request
  slug: vault-api-createVariable-request
- key_count: 2
  name: Vault Api Healthcheck Response 200
  slug: vault-api-healthCheck-response-200
finops:
- has_sources: true
  method: derived
  name: Keboola Finops
  primary_unit: project
  service_category: ''
  slug: keboola-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keboola.png
json_schemas:
- name: AddMaintainerAdministratorRequest
  property_count: 2
  slug: keboola-addmaintaineradministratorrequest
- name: AggregatedSink
  property_count: 14
  slug: keboola-aggregatedsink
- name: AggregatedSource
  property_count: 13
  slug: keboola-aggregatedsource
- name: AggregatedSourcesResult
  property_count: 4
  slug: keboola-aggregatedsourcesresult
- name: AggregatedStatistics
  property_count: 3
  slug: keboola-aggregatedstatistics
- name: App
  property_count: 10
  slug: keboola-app
- name: AppRun
  property_count: 11
  slug: keboola-apprun
- name: AskDocsQuestionRequest
  property_count: 1
  slug: keboola-askdocsquestionrequest
- name: AssignFeatureRequest
  property_count: 1
  slug: keboola-assignfeaturerequest
- name: AssignStorageBackendRequest
  property_count: 1
  slug: keboola-assignstoragebackendrequest
- name: AuthBridgeStorageTokenResolveRequest
  property_count: 1
  slug: keboola-authbridgestoragetokenresolverequest
- name: AuthBridgeStorageTokenResolveResponse
  property_count: 6
  slug: keboola-authbridgestoragetokenresolveresponse
- name: BackendConfigurationRequest
  property_count: 1
  slug: keboola-backendconfigurationrequest
- name: BatchDeleteRequest
  property_count: 1
  slug: keboola-batchdeleterequest
- name: BigqueryAddColumnToTableRequest
  property_count: 2
  slug: keboola-bigqueryaddcolumntotablerequest
- name: BigQueryBucketListingDetailResponse
  property_count: 3
  slug: keboola-bigquerybucketlistingdetailresponse
- name: BigQueryColumnsDefinitionUpdateRequest
  property_count: 0
  slug: keboola-bigquerycolumnsdefinitionupdaterequest
- name: BigQueryListingSection
  property_count: 2
  slug: keboola-bigquerylistingsection
- name: BucketCreateResponse
  property_count: 25
  slug: keboola-bucketcreateresponse
- name: BucketDetailRequest
  property_count: 1
  slug: keboola-bucketdetailrequest
- name: BucketDetailResponse
  property_count: 29
  slug: keboola-bucketdetailresponse
- name: BucketGetTablesRequest
  property_count: 1
  slug: keboola-bucketgettablesrequest
- name: BucketListingCreateJobParams
  property_count: 7
  slug: keboola-bucketlistingcreatejobparams
- name: BucketListingCreateJobResult
  property_count: 4
  slug: keboola-bucketlistingcreatejobresult
- name: BucketListingDeleteJobParams
  property_count: 3
  slug: keboola-bucketlistingdeletejobparams
- name: BucketListingDeleteResponse
  property_count: 14
  slug: keboola-bucketlistingdeleteresponse
- name: BucketListingDetailResponse
  property_count: 5
  slug: keboola-bucketlistingdetailresponse
- name: BucketListingUpdateJobParams
  property_count: 7
  slug: keboola-bucketlistingupdatejobparams
- name: BucketListingUpdateJobResponse
  property_count: 4
  slug: keboola-bucketlistingupdatejobresponse
- name: BucketOwnerDetailResponse
  property_count: 3
  slug: keboola-bucketownerdetailresponse
- name: BucketOwnerUpdateRequest
  property_count: 2
  slug: keboola-bucketownerupdaterequest
- name: BucketRegisterGuideRequest
  property_count: 3
  slug: keboola-bucketregisterguiderequest
- name: BucketRegisterGuideResponse
  property_count: 1
  slug: keboola-bucketregisterguideresponse
- name: BucketShareDeleteResponse
  property_count: 14
  slug: keboola-bucketsharedeleteresponse
- name: BucketShareOrganizationProjectResponse
  property_count: 14
  slug: keboola-bucketshareorganizationprojectresponse
- name: BucketShareOrganizationResponse
  property_count: 14
  slug: keboola-bucketshareorganizationresponse
- name: By
  property_count: 5
  slug: keboola-by
- name: CancelProjectDeletionRequest
  property_count: 1
  slug: keboola-cancelprojectdeletionrequest
- name: Catalog
  property_count: 3
  slug: keboola-catalog
- name: CloneLoadRequest
  property_count: 0
  slug: keboola-cloneloadrequest
- name: Column
  property_count: 2
  slug: keboola-column
- name: ColumnCreateRequest
  property_count: 2
  slug: keboola-columncreaterequest
- name: ComponentArrayRead
  property_count: 28
  slug: keboola-componentarrayread
- name: ComponentDocsResponse
  property_count: 15
  slug: keboola-componentdocsresponse
- name: ComponentSuggestion
  property_count: 2
  slug: keboola-componentsuggestion
- name: ComponentSuggestionRequest
  property_count: 1
  slug: keboola-componentsuggestionrequest
- name: ComponentSuggestionsFeedbackSubject
  property_count: 2
  slug: keboola-componentsuggestionsfeedbacksubject
- name: ConfigurationDescriptionRequest
  property_count: 4
  slug: keboola-configurationdescriptionrequest
- name: ConfigurationDiffResponse
  property_count: 3
  slug: keboola-configurationdiffresponse
- name: ConfigurationMergeRequest
  property_count: 4
  slug: keboola-configurationmergerequest
- name: ConfigurationRowDiffResponse
  property_count: 3
  slug: keboola-configurationrowdiffresponse
- name: ConfigurationRowVersionResponse
  property_count: 10
  slug: keboola-configurationrowversionresponse
- name: ConfigurationVersionDescription
  property_count: 2
  slug: keboola-configurationversiondescription
- name: ConfigurationVersionRequest
  property_count: 6
  slug: keboola-configurationversionrequest
- name: ConfigurationVersionResponse
  property_count: 10
  slug: keboola-configurationversionresponse
- name: Consumer
  property_count: 10
  slug: keboola-consumer
- name: CreateBucketListingRequest
  property_count: 3
  slug: keboola-createbucketlistingrequest
- name: CreateBucketRequest
  property_count: 6
  slug: keboola-createbucketrequest
- name: CreateBucketSharingToProjectsRequest
  property_count: 0
  slug: keboola-createbucketsharingtoprojectsrequest
- name: CreateBucketSharingToUsersRequest
  property_count: 0
  slug: keboola-createbucketsharingtousersrequest
- name: CreateConfigurationRequest
  property_count: 0
  slug: keboola-createconfigurationrequest
- name: CreateConfigurationRowRequest
  property_count: 0
  slug: keboola-createconfigurationrowrequest
- name: CreateConfigurationRowVersionRequest
  property_count: 0
  slug: keboola-createconfigurationrowversionrequest
- name: CreateConfigurationVersionRequest
  property_count: 0
  slug: keboola-createconfigurationversionrequest
- name: CreateCredentialRequest
  property_count: 4
  slug: keboola-createcredentialrequest
- name: CreatedCredential
  property_count: 1
  slug: keboola-createdcredential
- name: CreatedEntity
  property_count: 2
  slug: keboola-createdentity
- name: CreateDevBranchRequest
  property_count: 0
  slug: keboola-createdevbranchrequest
- name: CreateEventRequest
  property_count: 0
  slug: keboola-createeventrequest
- name: CreateMaintainerInvitationRequest
  property_count: 1
  slug: keboola-createmaintainerinvitationrequest
- name: CreateMaintainerOrganizationRequest
  property_count: 2
  slug: keboola-createmaintainerorganizationrequest
- name: CreateMaintainerRequest
  property_count: 9
  slug: keboola-createmaintainerrequest
- name: CreateMetadataRequest
  property_count: 0
  slug: keboola-createmetadatarequest
- name: CreateMetadataWithProviderRequest
  property_count: 2
  slug: keboola-createmetadatawithproviderrequest
- name: CreateSnapshotRequest
  property_count: 1
  slug: keboola-createsnapshotrequest
- name: CreateSnowflakeBackendWithCertRequest
  property_count: 11
  slug: keboola-createsnowflakebackendwithcertrequest
- name: CreateSnowflakeStorageBackendResponse
  property_count: 20
  slug: keboola-createsnowflakestoragebackendresponse
- name: CreateSqlEditorSessionRequest
  property_count: 4
  slug: keboola-createsqleditorsessionrequest
- name: CreateTableAsyncFromFileRequest
  property_count: 9
  slug: keboola-createtableasyncfromfilerequest
- name: CreateTableAsyncFromSnapshotRequest
  property_count: 9
  slug: keboola-createtableasyncfromsnapshotrequest
- name: CreateTableAsyncFromTimeTravelRequest
  property_count: 10
  slug: keboola-createtableasyncfromtimetravelrequest
- name: CreateTableAsyncFromWorkspaceRequest
  property_count: 11
  slug: keboola-createtableasyncfromworkspacerequest
- name: CreateTableMetadataRequest
  property_count: 0
  slug: keboola-createtablemetadatarequest
- name: CreateTagRequest
  property_count: 0
  slug: keboola-createtagrequest
- name: CreateTriggerRequest
  property_count: 5
  slug: keboola-createtriggerrequest
- name: CreateWorkspaceRequest
  property_count: 8
  slug: keboola-createworkspacerequest
- name: Credential
  property_count: 6
  slug: keboola-credential
- name: CredentialList
  property_count: 1
  slug: keboola-credentiallist
- name: Credentials
  property_count: 9
  slug: keboola-credentials
- name: Credits
  property_count: 3
  slug: keboola-credits
- name: DeleteConfigurationRowRequest
  property_count: 0
  slug: keboola-deleteconfigurationrowrequest
- name: DeletedEntity
  property_count: 2
  slug: keboola-deletedentity
- name: DeletedProjectResponse
  property_count: 31
  slug: keboola-deletedprojectresponse
- name: DeletedProjectsListRequest
  property_count: 4
  slug: keboola-deletedprojectslistrequest
- name: DeletedProjectsListResponse
  property_count: 0
  slug: keboola-deletedprojectslistresponse
- name: DescribeConfigurationFeedbackSubject
  property_count: 5
  slug: keboola-describeconfigurationfeedbacksubject
- name: DisabledEntity
  property_count: 3
  slug: keboola-disabledentity
- name: DocsResponse
  property_count: 2
  slug: keboola-docsresponse
- name: DurationJob
  property_count: 5
  slug: keboola-durationjob
- name: DurationWorkspace
  property_count: 6
  slug: keboola-durationworkspace
- name: EnqueueCommandRequest
  property_count: 2
  slug: keboola-enqueuecommandrequest
- name: EnqueueCommandResponse
  property_count: 1
  slug: keboola-enqueuecommandresponse
- name: EntityVersions
  property_count: 2
  slug: keboola-entityversions
- name: Error
  property_count: 5
  slug: keboola-error
- name: ErrorExplanation
  property_count: 2
  slug: keboola-errorexplanation
- name: ErrorExplanationRequest
  property_count: 2
  slug: keboola-errorexplanationrequest
- name: EventName
  property_count: 0
  slug: keboola-eventname
- name: ExecuteQueryRequest
  property_count: 1
  slug: keboola-executequeryrequest
- name: ExecuteQueryResponse
  property_count: 3
  slug: keboola-executequeryresponse
- name: ExistingApp
  property_count: 18
  slug: keboola-existingapp
- name: ExplainFeedbackSubject
  property_count: 2
  slug: keboola-explainfeedbacksubject
- name: FeatureCreateRequest
  property_count: 6
  slug: keboola-featurecreaterequest
- name: FeatureListRequest
  property_count: 1
  slug: keboola-featurelistrequest
- name: FeatureListResponse
  property_count: 0
  slug: keboola-featurelistresponse
- name: FeatureResponse
  property_count: 8
  slug: keboola-featureresponse
- name: FeatureUpdateRequest
  property_count: 4
  slug: keboola-featureupdaterequest
- name: Feedback
  property_count: 4
  slug: keboola-feedback
- name: FileDeleteJobParams
  property_count: 4
  slug: keboola-filedeletejobparams
- name: FileDeleteResponse
  property_count: 14
  slug: keboola-filedeleteresponse
- name: FileResource
  property_count: 15
  slug: keboola-fileresource
- name: FileStorageAbsResponse
  property_count: 9
  slug: keboola-filestorageabsresponse
- name: FileStorageCreateAbsRequest
  property_count: 5
  slug: keboola-filestoragecreateabsrequest
- name: FileStorageCreateGcsRequest
  property_count: 4
  slug: keboola-filestoragecreategcsrequest
- name: FileStorageCreateS3Request
  property_count: 5
  slug: keboola-filestoragecreates3request
- name: FileStorageGcsResponse
  property_count: 10
  slug: keboola-filestoragegcsresponse
- name: FileStorageRotateAbsRequest
  property_count: 0
  slug: keboola-filestoragerotateabsrequest
- name: FileStorageRotateGcsRequest
  property_count: 0
  slug: keboola-filestoragerotategcsrequest
- name: FileStorageRotateS3Request
  property_count: 0
  slug: keboola-filestoragerotates3request
- name: FileStorageS3Response
  property_count: 9
  slug: keboola-filestorages3response
- name: FilterTriggerRequest
  property_count: 0
  slug: keboola-filtertriggerrequest
- name: GenerateNewIdResponse
  property_count: 1
  slug: keboola-generatenewidresponse
- name: GenericError
  property_count: 3
  slug: keboola-genericerror
- name: GetOutputTablesRequest
  property_count: 1
  slug: keboola-getoutputtablesrequest
- name: GetOutputTablesResponse
  property_count: 1
  slug: keboola-getoutputtablesresponse
- name: GetSnapshotsRequest
  property_count: 2
  slug: keboola-getsnapshotsrequest
- name: GitEntrypointsResponse
  property_count: 1
  slug: keboola-gitentrypointsresponse
- name: GitRepositoryResponse
  property_count: 1
  slug: keboola-gitrepositoryresponse
- name: GitRequest
  property_count: 0
  slug: keboola-gitrequest
- name: GitRequestPublic
  property_count: 2
  slug: keboola-gitrequestpublic
- name: GitRequestWithSshKey
  property_count: 3
  slug: keboola-gitrequestwithsshkey
- name: GitRequestWithUsernamePassword
  property_count: 4
  slug: keboola-gitrequestwithusernamepassword
- name: GlobalSearchRequest
  property_count: 0
  slug: keboola-globalsearchrequest
- name: handlers.CancelQueryJobRequest
  property_count: 1
  slug: keboola-handlers.cancelqueryjobrequest
- name: handlers.CancelQueryJobResponse
  property_count: 1
  slug: keboola-handlers.cancelqueryjobresponse
- name: handlers.Column
  property_count: 4
  slug: keboola-handlers.column
- name: handlers.IndexResponse
  property_count: 3
  slug: keboola-handlers.indexresponse
- name: handlers.JobStatusResponse
  property_count: 9
  slug: keboola-handlers.jobstatusresponse
- name: handlers.Operation
  property_count: 8
  slug: keboola-handlers.operation
- name: handlers.Profile
  property_count: 2
  slug: keboola-handlers.profile
- name: handlers.QueryHistoryResponse
  property_count: 1
  slug: keboola-handlers.queryhistoryresponse
- name: handlers.ResultResponse
  property_count: 6
  slug: keboola-handlers.resultresponse
- name: handlers.Statement
  property_count: 10
  slug: keboola-handlers.statement
- name: handlers.StatementWithWorkspaceInfo
  property_count: 13
  slug: keboola-handlers.statementwithworkspaceinfo
- name: handlers.SubmitJobResponse
  property_count: 2
  slug: keboola-handlers.submitjobresponse
- name: handlers.SubmitQueryJobRequest
  property_count: 6
  slug: keboola-handlers.submitqueryjobrequest
- name: httperrors.ErrorResponse
  property_count: 7
  slug: keboola-httperrors.errorresponse
- name: HTTPSource
  property_count: 1
  slug: keboola-httpsource
- name: ImportDataAsyncFromFileRequest
  property_count: 9
  slug: keboola-importdataasyncfromfilerequest
- name: ImportDataAsyncFromWorkspaceRequest
  property_count: 10
  slug: keboola-importdataasyncfromworkspacerequest
- name: IndexRequest
  property_count: 0
  slug: keboola-indexrequest
- name: InputMappingLoadDryRunResponse
  property_count: 3
  slug: keboola-inputmappingloaddryrunresponse
- name: InputMappingLoadRequest
  property_count: 2
  slug: keboola-inputmappingloadrequest
- name: Job
  property_count: 29
  slug: keboola-job
- name: JobResponse
  property_count: 14
  slug: keboola-jobresponse
- name: JobStatus
  property_count: 0
  slug: keboola-jobstatus
- name: JobType
  property_count: 0
  slug: keboola-jobtype
- name: KubernetesServiceAccountListResponse
  property_count: 0
  slug: keboola-kubernetesserviceaccountlistresponse
- name: KubernetesServiceAccountResponse
  property_count: 3
  slug: keboola-kubernetesserviceaccountresponse
- name: Level
  property_count: 5
  slug: keboola-level
- name: Levels
  property_count: 3
  slug: keboola-levels
- name: LinkBucketRequest
  property_count: 5
  slug: keboola-linkbucketrequest
- name: ListBucketsRequest
  property_count: 0
  slug: keboola-listbucketsrequest
- name: ListComponentsRequest
  property_count: 0
  slug: keboola-listcomponentsrequest
- name: ListFilesRequest
  property_count: 0
  slug: keboola-listfilesrequest
- name: ListRowVersionsRequest
  property_count: 0
  slug: keboola-listrowversionsrequest
- name: ListSharedBucketsRequest
  property_count: 1
  slug: keboola-listsharedbucketsrequest
- name: ListVersionsRequest
  property_count: 0
  slug: keboola-listversionsrequest
- name: LoadSessionRequest
  property_count: 2
  slug: keboola-loadsessionrequest
- name: MaintainerDetailResponse
  property_count: 0
  slug: keboola-maintainerdetailresponse
- name: MaintainerInvitationDetailResponse
  property_count: 4
  slug: keboola-maintainerinvitationdetailresponse
- name: MaintainerInvitationResponse
  property_count: 4
  slug: keboola-maintainerinvitationresponse
- name: MaintainerResponse
  property_count: 12
  slug: keboola-maintainerresponse
- name: ManageTokenVerifyResponse
  property_count: 12
  slug: keboola-managetokenverifyresponse
- name: MarketplaceSubscription
  property_count: 10
  slug: keboola-marketplacesubscription
- name: MergeRequestCreateRequest
  property_count: 8
  slug: keboola-mergerequestcreaterequest
- name: MergeRequestDetailRequest
  property_count: 1
  slug: keboola-mergerequestdetailrequest
- name: MergeRequestDetailResponse
  property_count: 1
  slug: keboola-mergerequestdetailresponse
- name: MergeRequestRejectRequest
  property_count: 1
  slug: keboola-mergerequestrejectrequest
- name: MergeRequestRejectRequest2
  property_count: 1
  slug: keboola-mergerequestrejectrequest2
- name: MergeRequestResponse
  property_count: 13
  slug: keboola-mergerequestresponse
- name: MergeRequestUpdateRequest
  property_count: 6
  slug: keboola-mergerequestupdaterequest
- name: MergeRequestWithChangeLogResponse
  property_count: 1
  slug: keboola-mergerequestwithchangelogresponse
- name: MetadataCreateRequest
  property_count: 1
  slug: keboola-metadatacreaterequest
- name: MetadataItemResponse
  property_count: 5
  slug: keboola-metadataitemresponse
- name: MetadataRequest
  property_count: 2
  slug: keboola-metadatarequest
- name: MigrateConfigurationPayload
  property_count: 6
  slug: keboola-migrateconfigurationpayload
- name: MigrateConfigurationSucceeded
  property_count: 3
  slug: keboola-migrateconfigurationsucceeded
- name: models.ActorType
  property_count: 0
  slug: keboola-models.actortype
- name: models.JobState
  property_count: 0
  slug: keboola-models.jobstate
- name: models.StatementState
  property_count: 0
  slug: keboola-models.statementstate
- name: NewProjectSubscription
  property_count: 5
  slug: keboola-newprojectsubscription
- name: Notification
  property_count: 1
  slug: keboola-notification
- name: NumericString
  property_count: 0
  slug: keboola-numericstring
- name: ObjectDescription
  property_count: 2
  slug: keboola-objectdescription
- name: ObjectListResponse
  property_count: 2
  slug: keboola-objectlistresponse
- name: OpenLineageCompleteEvent
  property_count: 6
  slug: keboola-openlineagecompleteevent
- name: OpenLineageEvent
  property_count: 0
  slug: keboola-openlineageevent
- name: OpenLineageEventList
  property_count: 0
  slug: keboola-openlineageeventlist
- name: OpenLineageStartEvent
  property_count: 6
  slug: keboola-openlineagestartevent
- name: OrganizationCreateProjectResponse
  property_count: 2
  slug: keboola-organizationcreateprojectresponse
- name: OrganizationDetailResponse
  property_count: 2
  slug: keboola-organizationdetailresponse
- name: OrganizationInvitationDetailResponse
  property_count: 4
  slug: keboola-organizationinvitationdetailresponse
- name: OrganizationInvitationResponse
  property_count: 4
  slug: keboola-organizationinvitationresponse
- name: OrganizationListResponse
  property_count: 8
  slug: keboola-organizationlistresponse
- name: OrganizationMetadataRequest
  property_count: 2
  slug: keboola-organizationmetadatarequest
- name: OrganizationResponse
  property_count: 7
  slug: keboola-organizationresponse
- name: OrganizationsListResponse
  property_count: 0
  slug: keboola-organizationslistresponse
- name: OrganizationWithProjectsResponse
  property_count: 1
  slug: keboola-organizationwithprojectsresponse
- name: OTLPSource
  property_count: 3
  slug: keboola-otlpsource
- name: PaginatedResponse
  property_count: 4
  slug: keboola-paginatedresponse
- name: ProjectBucketListingResponse
  property_count: 7
  slug: keboola-projectbucketlistingresponse
- name: ProjectCreditRequest
  property_count: 2
  slug: keboola-projectcreditrequest
- name: ProjectDetailResponse
  property_count: 4
  slug: keboola-projectdetailresponse
- name: ProjectInvitationDetailResponse
  property_count: 7
  slug: keboola-projectinvitationdetailresponse
- name: ProjectInvitationResponse
  property_count: 7
  slug: keboola-projectinvitationresponse
- name: ProjectJoinRequestDetailResponse
  property_count: 5
  slug: keboola-projectjoinrequestdetailresponse
- name: ProjectJoinRequestResponse
  property_count: 5
  slug: keboola-projectjoinrequestresponse
- name: ProjectPurgeRequest
  property_count: 1
  slug: keboola-projectpurgerequest
- name: ProjectResponse
  property_count: 27
  slug: keboola-projectresponse
- name: ProjectReviewersUpdateRequest
  property_count: 1
  slug: keboola-projectreviewersupdaterequest
- name: ProjectStats
  property_count: 1
  slug: keboola-projectstats
- name: ProjectSubscription
  property_count: 1
  slug: keboola-projectsubscription
- name: ProjectTemplateResponse
  property_count: 7
  slug: keboola-projecttemplateresponse
- name: ProjectUpdateRequest
  property_count: 8
  slug: keboola-projectupdaterequest
- name: PromptRequest
  property_count: 1
  slug: keboola-promptrequest
- name: PromptResponse
  property_count: 2
  slug: keboola-promptresponse
- name: RecipientChannel_Email
  property_count: 2
  slug: keboola-recipientchannel-email
- name: RecipientChannel_Webhook
  property_count: 2
  slug: keboola-recipientchannel-webhook
- name: RefreshJobParams
  property_count: 3
  slug: keboola-refreshjobparams
- name: RefreshJobResponse
  property_count: 27
  slug: keboola-refreshjobresponse
- name: RegisterExistingBucketRequest
  property_count: 0
  slug: keboola-registerexistingbucketrequest
- name: RegistrationRequest
  property_count: 2
  slug: keboola-registrationrequest
- name: ReloadSessionRequest
  property_count: 1
  slug: keboola-reloadsessionrequest
- name: ResetCredentialsResponse
  property_count: 2
  slug: keboola-resetcredentialsresponse
- name: ResetPasswordResponse
  property_count: 6
  slug: keboola-resetpasswordresponse
- name: RollbackConfigurationRowRequest
  property_count: 0
  slug: keboola-rollbackconfigurationrowrequest
- name: RollbackConfigurationVersionRequest
  property_count: 0
  slug: keboola-rollbackconfigurationversionrequest
- name: RunQueryRequest
  property_count: 1
  slug: keboola-runqueryrequest
- name: RunQueryResponse
  property_count: 2
  slug: keboola-runqueryresponse
- name: Runtime
  property_count: 11
  slug: keboola-runtime
- name: SandboxResponse
  property_count: 33
  slug: keboola-sandboxresponse
- name: Schedule
  property_count: 7
  slug: keboola-schedule
- name: ScheduleRefreshRequest
  property_count: 0
  slug: keboola-schedulerefreshrequest
- name: Schema
  property_count: 4
  slug: keboola
- name: SearchComponentConfigurationsRequest
  property_count: 0
  slug: keboola-searchcomponentconfigurationsrequest
- name: SearchTablesRequest
  property_count: 0
  slug: keboola-searchtablesrequest
- name: ServiceDetail
  property_count: 2
  slug: keboola-servicedetail
- name: SessionTokenResponse
  property_count: 6
  slug: keboola-sessiontokenresponse
- name: SetMaintainerMetadataRequest
  property_count: 2
  slug: keboola-setmaintainermetadatarequest
- name: SettingPatch
  property_count: 2
  slug: keboola-settingpatch
- name: SettingResult
  property_count: 8
  slug: keboola-settingresult
- name: SettingsResult
  property_count: 1
  slug: keboola-settingsresult
- name: SetWorkspacePublicKeyRequest
  property_count: 1
  slug: keboola-setworkspacepublickeyrequest
- name: ShareTokenRequest
  property_count: 0
  slug: keboola-sharetokenrequest
- name: Sink
  property_count: 13
  slug: keboola-sink
- name: SinkFile
  property_count: 9
  slug: keboola-sinkfile
- name: SinkFileStatistics
  property_count: 2
  slug: keboola-sinkfilestatistics
- name: SinksList
  property_count: 5
  slug: keboola-sinkslist
- name: SinkStatisticsFilesResult
  property_count: 1
  slug: keboola-sinkstatisticsfilesresult
- name: SinkStatisticsTotalResult
  property_count: 2
  slug: keboola-sinkstatisticstotalresult
- name: SnowflakeAddColumnToTableRequest
  property_count: 2
  slug: keboola-snowflakeaddcolumntotablerequest
- name: SnowflakeColumnsDefinitionUpdateRequest
  property_count: 0
  slug: keboola-snowflakecolumnsdefinitionupdaterequest
- name: Source
  property_count: 12
  slug: keboola-source
- name: SourcesList
  property_count: 4
  slug: keboola-sourceslist
- name: SourceTableResponse
  property_count: 4
  slug: keboola-sourcetableresponse
- name: SqlEditorSession
  property_count: 21
  slug: keboola-sqleditorsession
- name: StatsListRequest
  property_count: 0
  slug: keboola-statslistrequest
- name: StorageBackendBigqueryResponse
  property_count: 9
  slug: keboola-storagebackendbigqueryresponse
- name: StorageBackendCreateBigqueryRequest
  property_count: 6
  slug: keboola-storagebackendcreatebigqueryrequest
- name: StorageBackendDetailResponse
  property_count: 19
  slug: keboola-storagebackenddetailresponse
- name: StorageBackendListResponse
  property_count: 0
  slug: keboola-storagebackendlistresponse
- name: StorageBackendResponse
  property_count: 15
  slug: keboola-storagebackendresponse
- name: StorageBackendUpdateBigqueryRequest
  property_count: 4
  slug: keboola-storagebackendupdatebigqueryrequest
- name: StorageBackendUpdateRequest
  property_count: 7
  slug: keboola-storagebackendupdaterequest
- name: StorageJobsListQueryRequest
  property_count: 13
  slug: keboola-storagejobslistqueryrequest
- name: StreamCreateSinkRequestBody
  property_count: 6
  slug: keboola-streamcreatesinkrequestbody
- name: StreamCreateSourceRequestBody
  property_count: 4
  slug: keboola-streamcreatesourcerequestbody
- name: StreamUpdateSinkRequestBody
  property_count: 6
  slug: keboola-streamupdatesinkrequestbody
- name: StreamUpdateSinkSettingsRequestBody
  property_count: 2
  slug: keboola-streamupdatesinksettingsrequestbody
- name: StreamUpdateSourceRequestBody
  property_count: 4
  slug: keboola-streamupdatesourcerequestbody
- name: StreamUpdateSourceSettingsRequestBody
  property_count: 2
  slug: keboola-streamupdatesourcesettingsrequestbody
- name: Success
  property_count: 0
  slug: keboola-success
- name: SuggestedComponent
  property_count: 2
  slug: keboola-suggestedcomponent
- name: SwapJobParams
  property_count: 3
  slug: keboola-swapjobparams
- name: Table
  property_count: 7
  slug: keboola-table
- name: TableColumn
  property_count: 6
  slug: keboola-tablecolumn
- name: TableColumnTemplate
  property_count: 2
  slug: keboola-tablecolumntemplate
- name: TableCreateOrUpdateMetadataResponse
  property_count: 2
  slug: keboola-tablecreateorupdatemetadataresponse
- name: TableCreateResponse
  property_count: 26
  slug: keboola-tablecreateresponse
- name: TableDDLResponse
  property_count: 1
  slug: keboola-tableddlresponse
- name: TableDefinitions
  property_count: 1
  slug: keboola-tabledefinitions
- name: TableDefinitionUpdateJobParams
  property_count: 10
  slug: keboola-tabledefinitionupdatejobparams
- name: TableDefinitionUpdateRequest
  property_count: 3
  slug: keboola-tabledefinitionupdaterequest
- name: TableDetailResponse
  property_count: 31
  slug: keboola-tabledetailresponse
- name: TableExportJobResponse
  property_count: 1
  slug: keboola-tableexportjobresponse
- name: TableLifecycle
  property_count: 3
  slug: keboola-tablelifecycle
- name: TableMapping
  property_count: 1
  slug: keboola-tablemapping
- name: TableMetrics
  property_count: 2
  slug: keboola-tablemetrics
- name: TablePreviewRequest
  property_count: 3
  slug: keboola-tablepreviewrequest
- name: TablePreviewResponse
  property_count: 2
  slug: keboola-tablepreviewresponse
- name: TableResource
  property_count: 5
  slug: keboola-tableresource
- name: TableSink
  property_count: 3
  slug: keboola-tablesink
- name: TableSinkCreate
  property_count: 3
  slug: keboola-tablesinkcreate
- name: TableSinkUpdate
  property_count: 3
  slug: keboola-tablesinkupdate
- name: TablesListRequest
  property_count: 0
  slug: keboola-tableslistrequest
- name: TableSnapshotCreateJobResult
  property_count: 7
  slug: keboola-tablesnapshotcreatejobresult
- name: TableSwapRequest
  property_count: 1
  slug: keboola-tableswaprequest
- name: TableSwapResult
  property_count: 2
  slug: keboola-tableswapresult
- name: Task
  property_count: 11
  slug: keboola-task
- name: TaskOutputs
  property_count: 5
  slug: keboola-taskoutputs
- name: TestResult
  property_count: 4
  slug: keboola-testresult
- name: TestResultColumn
  property_count: 2
  slug: keboola-testresultcolumn
- name: TestResultRow
  property_count: 1
  slug: keboola-testresultrow
- name: TestResultTable
  property_count: 3
  slug: keboola-testresulttable
- name: TokenCreateLimitedRequest
  property_count: 2
  slug: keboola-tokencreatelimitedrequest
- name: TokenCreateRequest
  property_count: 11
  slug: keboola-tokencreaterequest
- name: TokenCreateResponse
  property_count: 21
  slug: keboola-tokencreateresponse
- name: TokenEventAttachmentResponse
  property_count: 8
  slug: keboola-tokeneventattachmentresponse
- name: TokenEventResponse
  property_count: 10
  slug: keboola-tokeneventresponse
- name: TokenEventsListResponse
  property_count: 0
  slug: keboola-tokeneventslistresponse
- name: TokenListResponse
  property_count: 23
  slug: keboola-tokenlistresponse
- name: TokenRefreshResponse
  property_count: 21
  slug: keboola-tokenrefreshresponse
- name: TokensListResponse
  property_count: 0
  slug: keboola-tokenslistresponse
- name: TokenVerifyResponse
  property_count: 26
  slug: keboola-tokenverifyresponse
- name: TriggerResponse
  property_count: 8
  slug: keboola-triggerresponse
- name: UiAppResponse
  property_count: 8
  slug: keboola-uiappresponse
- name: UiAppsListResponse
  property_count: 0
  slug: keboola-uiappslistresponse
- name: UiAppsRegistrationResponse
  property_count: 2
  slug: keboola-uiappsregistrationresponse
- name: UnloadSessionRequest
  property_count: 1
  slug: keboola-unloadsessionrequest
- name: UpdateBucketListingRequest
  property_count: 3
  slug: keboola-updatebucketlistingrequest
- name: UpdateBucketSharingRequest
  property_count: 0
  slug: keboola-updatebucketsharingrequest
- name: UpdateConfigurationRequest
  property_count: 0
  slug: keboola-updateconfigurationrequest
- name: UpdateConfigurationRowRequest
  property_count: 0
  slug: keboola-updateconfigurationrowrequest
- name: UpdateConfigurationRowStateRequest
  property_count: 0
  slug: keboola-updateconfigurationrowstaterequest
- name: UpdateConfigurationStateRequest
  property_count: 0
  slug: keboola-updateconfigurationstaterequest
- name: UpdateDevBranchRequest
  property_count: 0
  slug: keboola-updatedevbranchrequest
- name: UpdateMaintainerRequest
  property_count: 9
  slug: keboola-updatemaintainerrequest
- name: UpdateTokenRequest
  property_count: 0
  slug: keboola-updatetokenrequest
- name: UpdateTriggerRequest
  property_count: 5
  slug: keboola-updatetriggerrequest
- name: User
  property_count: 4
  slug: keboola-user
- name: UserResponse
  property_count: 7
  slug: keboola-userresponse
- name: ValidateColumnNamesRequest
  property_count: 1
  slug: keboola-validatecolumnnamesrequest
- name: Variable
  property_count: 5
  slug: keboola-variable
- name: VariableWithHash
  property_count: 1
  slug: keboola-variablewithhash
- name: Vendor
  property_count: 6
  slug: keboola-vendor
- name: Version
  property_count: 5
  slug: keboola-version
- name: WebalizeColumnNameRequest
  property_count: 1
  slug: keboola-webalizecolumnnamerequest
- name: WebalizeColumnNamesResponse
  property_count: 1
  slug: keboola-webalizecolumnnamesresponse
- name: WebalizeDisplayNameRequest
  property_count: 1
  slug: keboola-webalizedisplaynamerequest
- name: WebalizeDisplayNameResponse
  property_count: 1
  slug: keboola-webalizedisplaynameresponse
- name: WorkspaceDetailResponse
  property_count: 13
  slug: keboola-workspacedetailresponse
- name: WorkspaceDetailResponseWithSecret
  property_count: 13
  slug: keboola-workspacedetailresponsewithsecret
- name: WorkspaceStorageCredentialsCreateRequest
  property_count: 1
  slug: keboola-workspacestoragecredentialscreaterequest
- name: WorkspaceTableExportRequest
  property_count: 4
  slug: keboola-workspacetableexportrequest
jsonld:
- class_count: 4
  name: Keboola Context
  property_count: 42
  slug: keboola-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.keboola.com over HTTP.
  name: Keboola MCP Server
  slug: keboola
modified: '2026-09-16'
name: Keboola
nav: Providers
network: true
overview: 'Keboola publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Actions API, Admin Apps API, Admin Stacks API, and 46 more. Tagged areas include Data Platform, ETL, ELT, Data Pipeline, and Data Storage.


  The Keboola catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keboola''s developer surface includes authentication, documentation, engineering blog, pricing, CLI, and 25 more developer resources.'
plans:
- name: Keboola Plans Pricing
  plan_count: 2
  slug: keboola-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Keboola Rate Limits
  slug: keboola-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Keboola — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: keboola-jsonschema-spectral-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.3
    catalog_earned_first_party: 8.0
    catalog_gap: 52.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 9.8
    contract_quality: 59.2
    developer_ergonomics: 38.8
    discoverability: 80.0
    operational_transparency: 26.2
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 87.8
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/keboola/keboola-2026-06-20T183937.png
security:
- kind: authentication
  name: Keboola Authentication
  slug: keboola-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Keboola Domain Security
  slug: keboola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keboola Vulnerability Disclosure
  slug: keboola-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Keboola Trust Center
  slug: keboola-trust-center
  summary_line: SOC 2
slug: keboola
tags:
- Data Platform
- ETL
- ELT
- Data Pipeline
- Data Storage
- Transformation
- Orchestration
- Data Operations
- Cloud Data
- Snowflake
- BigQuery
website: https://www.keboola.com/
---
