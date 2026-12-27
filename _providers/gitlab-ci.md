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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 632
  human_in_the_loop: 25
  name: GitLab CI/CD Agentic Access
  operation_count: 1140
  slug: gitlab-ci-agentic-access
  summary_line: 1140 operations · 632 acting · 25 human-in-the-loop
api_count: 3
apis:
- description: GitLab's GraphQL API at /api/graphql. Many CI/CD entities (Pipeline, CiJob, CiRunner, MergeRequest pipelines) are exposed via GraphQL queries and mutations.
  name: GitLab GraphQL API
  slug: graphql
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to access requests
  name: GitLab CI/CD access_requests API
  slug: gitlab-ci-access-requests-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about access_tokens
  name: GitLab CI/CD access_tokens API
  slug: gitlab-ci-access-tokens-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about agents
  name: GitLab CI/CD Agents API
  slug: gitlab-ci-agents-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about alert_managements
  name: GitLab CI/CD Alert Management API
  slug: gitlab-ci-alert-management-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about applications
  name: GitLab CI/CD Applications API
  slug: gitlab-ci-applications-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about attestations
  name: GitLab CI/CD Attestations API
  slug: gitlab-ci-attestations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about audit_events
  name: GitLab CI/CD Audit Events API
  slug: gitlab-ci-audit-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about avatars
  name: GitLab CI/CD Avatars API
  slug: gitlab-ci-avatars-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about award_emoji
  name: GitLab CI/CD Award Emoji API
  slug: gitlab-ci-award-emoji-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about badges
  name: GitLab CI/CD Badges API
  slug: gitlab-ci-badges-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about batched_background_migrations
  name: GitLab CI/CD Batched Background Migrations API
  slug: gitlab-ci-batched-background-migrations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about branches
  name: GitLab CI/CD Branches API
  slug: gitlab-ci-branches-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about broadcast_messages
  name: GitLab CI/CD Broadcast Messages API
  slug: gitlab-ci-broadcast-messages-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about chaos
  name: GitLab CI/CD Chaos API
  slug: gitlab-ci-chaos-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about ci_catalogs
  name: GitLab CI/CD Ci Catalog API
  slug: gitlab-ci-ci-catalog-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about ci_jobs
  name: GitLab CI/CD Ci Jobs API
  slug: gitlab-ci-ci-jobs-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to linting a CI config file
  name: GitLab CI/CD Ci Lint API
  slug: gitlab-ci-ci-lint-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations to manage job concurrency with resource groups
  name: GitLab CI/CD Ci Resource Groups API
  slug: gitlab-ci-ci-resource-groups-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about ci_runners
  name: GitLab CI/CD Ci Runners API
  slug: gitlab-ci-ci-runners-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about ci_triggers
  name: GitLab CI/CD Ci Triggers API
  slug: gitlab-ci-ci-triggers-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to CI/CD variables
  name: GitLab CI/CD Ci Variables API
  slug: gitlab-ci-ci-variables-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to the GitLab agent for Kubernetes
  name: GitLab CI/CD Cluster Agents API
  slug: gitlab-ci-cluster-agents-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to clusters
  name: GitLab CI/CD Clusters API
  slug: gitlab-ci-clusters-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about commit_statuses
  name: GitLab CI/CD Commit Statuses API
  slug: gitlab-ci-commit-statuses-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about commits
  name: GitLab CI/CD Commits API
  slug: gitlab-ci-commits-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to container registry
  name: GitLab CI/CD Container Registry API
  slug: gitlab-ci-container-registry-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about custom_attributes
  name: GitLab CI/CD Custom Attributes API
  slug: gitlab-ci-custom-attributes-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about database_dictionaries
  name: GitLab CI/CD Database Dictionary API
  slug: gitlab-ci-database-dictionary-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations to manage dependency proxy for a groups
  name: GitLab CI/CD Dependency Proxy API
  slug: gitlab-ci-dependency-proxy-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about deploy_resources
  name: GitLab CI/CD Deploy Resources API
  slug: gitlab-ci-deploy-resources-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about draft_notes
  name: GitLab CI/CD Draft Notes API
  slug: gitlab-ci-draft-notes-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to environments
  name: GitLab CI/CD Environments API
  slug: gitlab-ci-environments-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about error_trackings
  name: GitLab CI/CD Error Tracking API
  slug: gitlab-ci-error-tracking-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about events
  name: GitLab CI/CD Events API
  slug: gitlab-ci-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to feature flags
  name: GitLab CI/CD Feature Flags API
  slug: gitlab-ci-feature-flags-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to managing Flipper-based feature flags
  name: GitLab CI/CD Features API
  slug: gitlab-ci-features-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about files
  name: GitLab CI/CD Files API
  slug: gitlab-ci-files-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to deploy freeze periods
  name: GitLab CI/CD Freeze Periods API
  slug: gitlab-ci-freeze-periods-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to Geo
  name: GitLab CI/CD Geo API
  slug: gitlab-ci-geo-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about gitlab_pages
  name: GitLab CI/CD Gitlab Pages API
  slug: gitlab-ci-gitlab-pages-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about glqls
  name: GitLab CI/CD Glql API
  slug: gitlab-ci-glql-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about group_import_and_exports
  name: GitLab CI/CD Group Import And Export API
  slug: gitlab-ci-group-import-and-export-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about groups
  name: GitLab CI/CD Groups API
  slug: gitlab-ci-groups-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about hooks
  name: GitLab CI/CD Hooks API
  slug: gitlab-ci-hooks-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about imports
  name: GitLab CI/CD Imports API
  slug: gitlab-ci-imports-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about instances
  name: GitLab CI/CD Instance API
  slug: gitlab-ci-instance-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to integrations
  name: GitLab CI/CD Integrations API
  slug: gitlab-ci-integrations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about internal_operations
  name: GitLab CI/CD Internal Operations API
  slug: gitlab-ci-internal-operations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about invitations
  name: GitLab CI/CD Invitations API
  slug: gitlab-ci-invitations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about issues
  name: GitLab CI/CD Issues API
  slug: gitlab-ci-issues-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to JiraConnect subscriptions
  name: GitLab CI/CD Jira Connect Subscriptions API
  slug: gitlab-ci-jira-connect-subscriptions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about job_artifacts
  name: GitLab CI/CD Job Artifacts API
  slug: gitlab-ci-job-artifacts-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about jobs
  name: GitLab CI/CD Jobs API
  slug: gitlab-ci-jobs-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about keys
  name: GitLab CI/CD Keys API
  slug: gitlab-ci-keys-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about ldaps
  name: GitLab CI/CD Ldap API
  slug: gitlab-ci-ldap-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about markdowns
  name: GitLab CI/CD Markdown API
  slug: gitlab-ci-markdown-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about members
  name: GitLab CI/CD Members API
  slug: gitlab-ci-members-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about merge_request_approvals
  name: GitLab CI/CD Merge Request Approvals API
  slug: gitlab-ci-merge-request-approvals-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to merge requests
  name: GitLab CI/CD Merge Requests API
  slug: gitlab-ci-merge-requests-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to metadata of the GitLab instance
  name: GitLab CI/CD Metadata API
  slug: gitlab-ci-metadata-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about metric_images
  name: GitLab CI/CD Metric Images API
  slug: gitlab-ci-metric-images-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about metrics
  name: GitLab CI/CD Metrics API
  slug: gitlab-ci-metrics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about migrations
  name: GitLab CI/CD Migrations API
  slug: gitlab-ci-migrations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to Model registry
  name: GitLab CI/CD Ml Model Registry API
  slug: gitlab-ci-ml-model-registry-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about namespaces
  name: GitLab CI/CD Namespaces API
  slug: gitlab-ci-namespaces-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about offline_transfers
  name: GitLab CI/CD Offline Transfers API
  slug: gitlab-ci-offline-transfers-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about organizations
  name: GitLab CI/CD Organizations API
  slug: gitlab-ci-organizations-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about packages
  name: GitLab CI/CD Packages API
  slug: gitlab-ci-packages-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about pipeline_schedules
  name: GitLab CI/CD Pipeline Schedules API
  slug: gitlab-ci-pipeline-schedules-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about pipelines
  name: GitLab CI/CD Pipelines API
  slug: gitlab-ci-pipelines-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to plan limits
  name: GitLab CI/CD Plan Limits API
  slug: gitlab-ci-plan-limits-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to importing projects
  name: GitLab CI/CD Project Import API
  slug: gitlab-ci-project-import-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about project_snapshots
  name: GitLab CI/CD Project Snapshots API
  slug: gitlab-ci-project-snapshots-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about project_templates
  name: GitLab CI/CD Project Templates API
  slug: gitlab-ci-project-templates-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about project_topics
  name: GitLab CI/CD Project Topics API
  slug: gitlab-ci-project-topics-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to projects
  name: GitLab CI/CD Projects API
  slug: gitlab-ci-projects-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about projects_job_token_scopes
  name: GitLab CI/CD Projects Job Token Scope API
  slug: gitlab-ci-projects-job-token-scope-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about protected_branches
  name: GitLab CI/CD Protected Branches API
  slug: gitlab-ci-protected-branches-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about protected_tags
  name: GitLab CI/CD Protected Tags API
  slug: gitlab-ci-protected-tags-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to PyPI packages
  name: GitLab CI/CD Pypi Packages API
  slug: gitlab-ci-pypi-packages-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to releases
  name: GitLab CI/CD Releases API
  slug: gitlab-ci-releases-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about remote_mirrors
  name: GitLab CI/CD Remote Mirrors API
  slug: gitlab-ci-remote-mirrors-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about repositories
  name: GitLab CI/CD Repositories API
  slug: gitlab-ci-repositories-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about resource_events
  name: GitLab CI/CD Resource Events API
  slug: gitlab-ci-resource-events-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about runners
  name: GitLab CI/CD Runners API
  slug: gitlab-ci-runners-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about searches
  name: GitLab CI/CD Search API
  slug: gitlab-ci-search-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about secure_files
  name: GitLab CI/CD Secure Files API
  slug: gitlab-ci-secure-files-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about snippets
  name: GitLab CI/CD Snippets API
  slug: gitlab-ci-snippets-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about submodules
  name: GitLab CI/CD Submodules API
  slug: gitlab-ci-submodules-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations related to suggestions
  name: GitLab CI/CD Suggestions API
  slug: gitlab-ci-suggestions-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about tags
  name: GitLab CI/CD Tags API
  slug: gitlab-ci-tags-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about terraforms
  name: GitLab CI/CD Terraform API
  slug: gitlab-ci-terraform-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about unleashes
  name: GitLab CI/CD Unleash API
  slug: gitlab-ci-unleash-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about usage_data
  name: GitLab CI/CD Usage Data API
  slug: gitlab-ci-usage-data-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about users
  name: GitLab CI/CD Users API
  slug: gitlab-ci-users-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about web_commits
  name: GitLab CI/CD Web Commits API
  slug: gitlab-ci-web-commits-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Operations about wikis
  name: GitLab CI/CD Wikis API
  slug: gitlab-ci-wikis-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to administer the ActiveContext indexing infrastructure, including its connections, collection options, the namespaces enabled for code indexing, and the dead queue. These endpoints requi
  name: GitLab CI/CD Active context API
  slug: gitlab-ci-active-context-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to control what percentage of namespaces are indexed for [advanced search](https://docs.gitlab.com/integration/advanced_search/elasticsearch/), rolling indexing forward or back.
  name: GitLab CI/CD Advanced search rollout API
  slug: gitlab-ci-advanced-search-rollout-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to send audit events for an external agent session in a project. Each request accepts a batch of up to 500 events. GitLab validates the events and removes duplicates. GitLab stores or str
  name: GitLab CI/CD Ai agent audit events API
  slug: gitlab-ci-ai-agent-audit-events-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to register an external agent identity for a project, so that agent sessions can be attributed to a user and a machine. Registration returns the existing record if one already exists, or '
  name: GitLab CI/CD Ai agent identities API
  slug: gitlab-ci-ai-agent-identities-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to create, complete, and list external agent sessions in a project. > [!note] > The availability of this feature is controlled by a feature flag. > While the feature flag is disabled, req
  name: GitLab CI/CD Ai agent sessions API
  slug: gitlab-ci-ai-agent-sessions-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve analytics about a group's activity, a project's deployment frequency, and product analytics data. For more information about the group metrics, see [group activity analytics](
  name: GitLab CI/CD Analytics API
  slug: gitlab-ci-analytics-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage the [merge request approval rules](https://docs.gitlab.com/user/project/merge_requests/approvals/rules/) defined for a project or a group, where the rules of a group apply to th
  name: GitLab CI/CD Approval rules API
  slug: gitlab-ci-approval-rules-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Operations related to authn.
  name: GitLab CI/CD Authn API
  slug: gitlab-ci-authn-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about batched_background_operations
  name: GitLab CI/CD Batched Background Operations API
  slug: gitlab-ci-batched-background-operations-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [issue boards](https://docs.gitlab.com/user/project/issue_board/) and their lists, for both projects and [groups](https://docs.gitlab.com/user/project/issue_board/#group-issue-b
  name: GitLab CI/CD Boards API
  slug: gitlab-ci-boards-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve [code review analytics](https://docs.gitlab.com/user/analytics/code_review_analytics/) for a project.
  name: GitLab CI/CD Code review analytics API
  slug: gitlab-ci-code-review-analytics-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to administer the [Zoekt](https://docs.gitlab.com/integration/zoekt/) nodes that power [exact code search](https://docs.gitlab.com/user/search/exact_code_search/), including which namespa
  name: GitLab CI/CD Code search API
  slug: gitlab-ci-code-search-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Operations related to Code Suggestions.
  name: GitLab CI/CD Code Suggestions API
  slug: gitlab-ci-code-suggestions-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to manage the security policy settings for an instance, and to set the status of compliance controls that are evaluated by an external service. Managing security policy settings requires '
  name: GitLab CI/CD Compliance policy settings API
  slug: gitlab-ci-compliance-policy-settings-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: '> [!note] > These endpoints are an [experiment](https://docs.gitlab.com/policy/development_stages_support/). Use this API to inspect and checksum the records that an instance stores for a given model.'
  name: GitLab CI/CD Data management API
  slug: gitlab-ci-data-management-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to retrieve a project''s dependencies and to export [dependency lists](https://docs.gitlab.com/user/application_security/dependency_list/) for a project, group, or pipeline. Every call to '
  name: GitLab CI/CD Dependency management API
  slug: gitlab-ci-dependency-management-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [discussions](https://docs.gitlab.com/user/discussions/). This includes [comments, threads](https://docs.gitlab.com/user/discussions/), and system notes about changes to an obje
  name: GitLab CI/CD Discussions API
  slug: gitlab-ci-discussions-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve [DORA metrics](https://docs.gitlab.com/user/analytics/dora_metrics/) for groups and projects. Additional metrics are available through the [GraphQL API](https://docs.gitlab.co
  name: GitLab CI/CD DORA metrics API
  slug: gitlab-ci-dora-metrics-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to see how far GitLab is in re-encrypting data with a new encryption key. This API is read-only. It reads the status GitLab keeps for each rotation, so it stays available after the backgr
  name: GitLab CI/CD Encryption key rotations API
  slug: gitlab-ci-encryption-key-rotations-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage the [enterprise users](https://docs.gitlab.com/user/enterprise_user/) of a top-level group, including disabling two-factor authentication for them. These endpoints work only for
  name: GitLab CI/CD Enterprise users API
  slug: gitlab-ci-enterprise-users-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: '> [!warning] > The Epics REST API was [deprecated](https://gitlab.com/gitlab-org/gitlab/-/issues/460668) in GitLab 17.0 > and is planned for removal in v5 of the API. From GitLab 17.4 to 18.0, if > [t'
  name: GitLab CI/CD Epics API
  slug: gitlab-ci-epics-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve the A/B experiments running on an instance. This API is for internal use only, requires you to be a [GitLab team member](https://gitlab.com/groups/gitlab-com/-/group_members),
  name: GitLab CI/CD Experiments API
  slug: gitlab-ci-experiments-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to manage [external status checks](https://docs.gitlab.com/user/project/merge_requests/status_checks/). When you retry a failed status check, a successful request returns `202 Accepted`. '
  name: GitLab CI/CD External status checks API
  slug: gitlab-ci-external-status-checks-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to generate responses for [GitLab Duo Chat](https://docs.gitlab.com/user/gitlab_duo_chat/) and other GitLab Duo features. On GitLab.com, these endpoints are for internal use only. On GitL
  name: GitLab CI/CD GitLab Duo API
  slug: gitlab-ci-gitlab-duo-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to create and manage [flows](https://docs.gitlab.com/user/duo_agent_platform/flows/) in the [GitLab Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/). Flows are combin
  name: GitLab CI/CD GitLab Duo workflows API
  slug: gitlab-ci-gitlab-duo-workflows-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage OAuth applications owned by a group. The `/groups/:id/applications` endpoints require the Owner role for the group.
  name: GitLab CI/CD Group applications API
  slug: gitlab-ci-group-applications-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage the credentials that members of a top-level group hold, including their personal access tokens, resource access tokens, and SSH keys. You can list these credentials, revoke them
  name: GitLab CI/CD Group credentials inventory API
  slug: gitlab-ci-group-credentials-inventory-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve [iterations](https://docs.gitlab.com/user/group/iterations/) for a group or a project. Projects no longer have their own iterations, but you can use the project endpoint to re
  name: GitLab CI/CD Iterations API
  slug: gitlab-ci-iterations-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about jira_forge_installations
  name: GitLab CI/CD Jira Forge Installation API
  slug: gitlab-ci-jira-forge-installation-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about jira_forge_subscriptions
  name: GitLab CI/CD Jira Forge Subscriptions API
  slug: gitlab-ci-jira-forge-subscriptions-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Operations related to jira forge user delegation.
  name: GitLab CI/CD Jira forge user delegation API
  slug: gitlab-ci-jira-forge-user-delegation-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to list the namespaces enabled for the knowledge graph, and to enable or disable an individual namespace. These endpoints require administrator access to the instance.
  name: GitLab CI/CD Knowledge graph API
  slug: gitlab-ci-knowledge-graph-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [labels](https://docs.gitlab.com/user/project/labels/) for both projects and groups. For the difference between the two, see [types of labels](https://docs.gitlab.com/user/proje
  name: GitLab CI/CD Labels API
  slug: gitlab-ci-labels-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to add, retrieve, and delete the license that [activates GitLab Enterprise Edition](https://docs.gitlab.com/administration/license_file/). These endpoints require administrator access to '
  name: GitLab CI/CD Licenses API
  slug: gitlab-ci-licenses-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to connect Model Context Protocol (MCP) clients to the GitLab MCP server.
  name: GitLab CI/CD MCP API
  slug: gitlab-ci-mcp-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to interact with member roles for your GitLab.com groups or entire GitLab Self-Managed instance. Instance member role endpoints require administrator access. Group member role endpoints r
  name: GitLab CI/CD Member roles API
  slug: gitlab-ci-member-roles-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve the [merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains/) of a project. These endpoints require the Developer, Maintainer, or Owner role, and support [offset-base
  name: GitLab CI/CD Merge trains API
  slug: gitlab-ci-merge-trains-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [milestones](https://docs.gitlab.com/user/project/milestones/) for both projects and groups.
  name: GitLab CI/CD Milestones API
  slug: gitlab-ci-milestones-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to track machine learning experiments, runs, and metrics, and to manage the [model registry](https://docs.gitlab.com/user/project/ml/model_registry/). These endpoints implement the MLflow
  name: GitLab CI/CD ML Ops API
  slug: gitlab-ci-mlops-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to register mobile devices to receive push notifications for the authenticated user's [to-do items](https://docs.gitlab.com/user/todos/). Every push notification corresponds to a to-do it
  name: GitLab CI/CD Mobile push subscriptions API
  slug: gitlab-ci-mobile-push-subscriptions-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to manage the comments and system records attached to GitLab content. You can: - Create and modify comments on issues, merge requests, epics, snippets, commits, and wiki pages. - Retrieve'
  name: GitLab CI/CD Notes API
  slug: gitlab-ci-notes-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve and update [notification settings](https://docs.gitlab.com/user/profile/notifications/) globally for your account, or for an individual group or project, which overrides the g
  name: GitLab CI/CD Notification settings API
  slug: gitlab-ci-notification-settings-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to query [GitLab Orbit](https://docs.gitlab.com/orbit/), which indexes a group's software development lifecycle. It runs queries and named queries, searches for entities, and retrieves en
  name: GitLab CI/CD Orbit API
  slug: gitlab-ci-orbit-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_cargos
  name: GitLab CI/CD Packages Cargo API
  slug: gitlab-ci-packages-cargo-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_composers
  name: GitLab CI/CD Packages Composer API
  slug: gitlab-ci-packages-composer-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_conans
  name: GitLab CI/CD Packages Conan API
  slug: gitlab-ci-packages-conan-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_debians
  name: GitLab CI/CD Packages Debian API
  slug: gitlab-ci-packages-debian-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_helms
  name: GitLab CI/CD Packages Helm API
  slug: gitlab-ci-packages-helm-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_npms
  name: GitLab CI/CD Packages Npm API
  slug: gitlab-ci-packages-npm-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_nugets
  name: GitLab CI/CD Packages Nuget API
  slug: gitlab-ci-packages-nuget-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_pypis
  name: GitLab CI/CD Packages Pypi API
  slug: gitlab-ci-packages-pypi-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_rpms
  name: GitLab CI/CD Packages Rpm API
  slug: gitlab-ci-packages-rpm-api
- baseURL: https://gitlab.com
  baseurl_source: declared
  description: Operations about packages_rubygems
  name: GitLab CI/CD Packages Rubygem API
  slug: gitlab-ci-packages-rubygem-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to interact with the Swift package registry. Generally these endpoints are used by Swift Package Manager itself and are not meant for manual consumption. For more information, see the [pa
  name: 'GitLab CI/CD Packages: Swift API'
  slug: gitlab-ci-packages-swift-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [project aliases](https://docs.gitlab.com/user/project/working_with_projects/#project-aliases). After you create an alias for a project, users can clone the repository with that
  name: GitLab CI/CD Project alias API
  slug: gitlab-ci-project-alias-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve and change a project's [merge request approval configuration](https://docs.gitlab.com/user/project/merge_requests/approvals/settings/), such as the number of approvals a merge
  name: GitLab CI/CD Project approvals API
  slug: gitlab-ci-project-approvals-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to interact with the Google Cloud integration. For more information, see [GitLab and Google Cloud integration](https://docs.gitlab.com/ci/gitlab_google_cloud_integration/).
  name: GitLab CI/CD Project Google Cloud integration API
  slug: gitlab-ci-project-google-cloud-integration-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage project [pull mirroring](https://docs.gitlab.com/user/project/repository/mirror/pull/). > [!warning] > Configuring pull mirroring with the `mirror` and `import_url` attributes o
  name: GitLab CI/CD Project mirrors API
  slug: gitlab-ci-project-mirrors-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [protected environments](https://docs.gitlab.com/ci/environments/protected_environments/) for a project, and [protected environments for a group](https://docs.gitlab.com/ci/envi
  name: GitLab CI/CD Protected environments API
  slug: gitlab-ci-protected-environments-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to manage the SAML and SCIM identities linked to users in a group. Prerequisites for the SCIM endpoints: - You must enable [group SSO](https://docs.gitlab.com/user/group/saml_sso/). - You'
  name: GitLab CI/CD Provider identities API
  slug: gitlab-ci-provider-identities-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [push rules](https://docs.gitlab.com/user/project/repository/push_rules/) for a project, and [group push rules](https://docs.gitlab.com/user/project/repository/push_rules/#group
  name: GitLab CI/CD Push rules API
  slug: gitlab-ci-push-rules-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to subscribe to and unsubscribe from [issues](https://docs.gitlab.com/user/project/issues/), [merge requests](https://docs.gitlab.com/user/project/merge_requests/), and [labels](https://d
  name: GitLab CI/CD Resource subscriptions API
  slug: gitlab-ci-resource-subscriptions-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Operations related to rollouts.
  name: GitLab CI/CD Rollouts API
  slug: gitlab-ci-rollouts-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to create, list, rotate, and revoke the authentication tokens that runner controllers use to authenticate with a GitLab instance and manage runners. These endpoints require administrator '
  name: GitLab CI/CD Runner controller tokens API
  slug: gitlab-ci-runner-controller-tokens-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage the runner controllers that handle CI/CD job admission control, and the scopes assigned to them. Runner controllers connect to the job router and evaluate jobs against custom po
  name: GitLab CI/CD Runner controllers API
  slug: gitlab-ci-runner-controllers-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage the [SAML group links](https://docs.gitlab.com/user/group/saml_sso/group_sync/) that map a group in your identity provider to a GitLab group, and to the role its members receive
  name: GitLab CI/CD SAML group links API
  slug: gitlab-ci-saml-group-links-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to scan a single file for vulnerabilities and return the [SAST](https://docs.gitlab.com/user/application_security/sast/) results in real time.
  name: GitLab CI/CD Security scans API
  slug: gitlab-ci-security-scans-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to interact with [service accounts](https://docs.gitlab.com/user/profile/service_accounts/). The number of service accounts you can create depends on your subscription and offering: - On '
  name: GitLab CI/CD Service accounts API
  slug: gitlab-ci-service-accounts-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to retrieve information about the current state of Sidekiq, including its jobs, queues, and processes, and to delete jobs from a queue.
  name: GitLab CI/CD Sidekiq API
  slug: gitlab-ci-sidekiq-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to upload the SBOM produced by a CI/CD job, download the resulting scan, and reuse a scan that already exists for the same SBOM.
  name: GitLab CI/CD Software composition analysis API
  slug: gitlab-ci-software-composition-analysis-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to schedule and track [repository storage moves](https://docs.gitlab.com/administration/operations/moving_repositories/) for groups, projects, and snippets. Project moves cover wiki and d
  name: GitLab CI/CD Storage moves API
  slug: gitlab-ci-storage-moves-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: 'Use this API to retrieve the file templates available to an entire instance: - [Dockerfile templates](https://gitlab.com/gitlab-org/gitlab-foss/-/tree/master/vendor/Dockerfile) - [`.gitignore` templat'
  name: GitLab CI/CD Templates API
  slug: gitlab-ci-templates-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to list [to-do items](https://docs.gitlab.com/user/todos/), mark them as done, and create a to-do item for an issue or a merge request.
  name: GitLab CI/CD To Dos API
  slug: gitlab-ci-to-dos-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to exchange a token for a short-lived JWT that is scoped to a single GitLab service audience.
  name: GitLab CI/CD Token exchange API
  slug: gitlab-ci-token-exchange-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to synchronize Visual Studio Code settings, so that a user's editor preferences follow them between VS Code and the [Web IDE](https://docs.gitlab.com/user/project/web_ide/).
  name: GitLab CI/CD VS Code API
  slug: gitlab-ci-vscode-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: '> [!warning] > These endpoints are in the process of being deprecated and are considered unstable. > The response payload may be subject to change or breakage across GitLab releases. Use the > [GraphQ'
  name: GitLab CI/CD Vulnerabilities API
  slug: gitlab-ci-vulnerabilities-api
- baseURL: https://gitlab.com/api/graphql
  baseurl_source: declared
  description: Use this API to manage [work items](https://docs.gitlab.com/user/work_items/) in a project, a group, or a namespace. Work items are the core elements for planning and tracking work, and cover [types](
  name: GitLab CI/CD Work items API
  slug: gitlab-ci-work-items-api
artifact_total: 412
collections:
- collection_type: open
  name: GitLab access_requests API
  slug: open-gitlab-ci-access-requests-api
- collection_type: open
  name: GitLab access_requests access_tokens API
  slug: open-gitlab-ci-access-tokens-api
- collection_type: open
  name: GitLab access_requests agents API
  slug: open-gitlab-ci-agents-api
- collection_type: open
  name: GitLab access_requests alert_management API
  slug: open-gitlab-ci-alert-management-api
- collection_type: open
  name: GitLab access_requests applications API
  slug: open-gitlab-ci-applications-api
- collection_type: open
  name: GitLab access_requests attestations API
  slug: open-gitlab-ci-attestations-api
- collection_type: open
  name: GitLab access_requests audit_events API
  slug: open-gitlab-ci-audit-events-api
- collection_type: open
  name: GitLab access_requests avatars API
  slug: open-gitlab-ci-avatars-api
- collection_type: open
  name: GitLab access_requests award_emoji API
  slug: open-gitlab-ci-award-emoji-api
- collection_type: open
  name: GitLab access_requests badges API
  slug: open-gitlab-ci-badges-api
- collection_type: open
  name: GitLab access_requests batched_background_migrations API
  slug: open-gitlab-ci-batched-background-migrations-api
- collection_type: open
  name: GitLab access_requests branches API
  slug: open-gitlab-ci-branches-api
- collection_type: open
  name: GitLab access_requests broadcast_messages API
  slug: open-gitlab-ci-broadcast-messages-api
- collection_type: open
  name: GitLab access_requests chaos API
  slug: open-gitlab-ci-chaos-api
- collection_type: open
  name: GitLab access_requests ci_catalog API
  slug: open-gitlab-ci-ci-catalog-api
- collection_type: open
  name: GitLab access_requests ci_jobs API
  slug: open-gitlab-ci-ci-jobs-api
- collection_type: open
  name: GitLab access_requests ci_lint API
  slug: open-gitlab-ci-ci-lint-api
- collection_type: open
  name: GitLab access_requests ci_resource_groups API
  slug: open-gitlab-ci-ci-resource-groups-api
- collection_type: open
  name: GitLab access_requests ci_runners API
  slug: open-gitlab-ci-ci-runners-api
- collection_type: open
  name: GitLab access_requests ci_triggers API
  slug: open-gitlab-ci-ci-triggers-api
- collection_type: open
  name: GitLab access_requests ci_variables API
  slug: open-gitlab-ci-ci-variables-api
- collection_type: open
  name: GitLab access_requests cluster_agents API
  slug: open-gitlab-ci-cluster-agents-api
- collection_type: open
  name: GitLab access_requests clusters API
  slug: open-gitlab-ci-clusters-api
- collection_type: open
  name: GitLab access_requests commit_statuses API
  slug: open-gitlab-ci-commit-statuses-api
- collection_type: open
  name: GitLab access_requests commits API
  slug: open-gitlab-ci-commits-api
- collection_type: open
  name: GitLab access_requests container_registry API
  slug: open-gitlab-ci-container-registry-api
- collection_type: open
  name: GitLab access_requests custom_attributes API
  slug: open-gitlab-ci-custom-attributes-api
- collection_type: open
  name: GitLab access_requests database_dictionary API
  slug: open-gitlab-ci-database-dictionary-api
- collection_type: open
  name: GitLab access_requests dependency_proxy API
  slug: open-gitlab-ci-dependency-proxy-api
- collection_type: open
  name: GitLab access_requests deploy_resources API
  slug: open-gitlab-ci-deploy-resources-api
- collection_type: open
  name: GitLab access_requests draft_notes API
  slug: open-gitlab-ci-draft-notes-api
- collection_type: open
  name: GitLab access_requests environments API
  slug: open-gitlab-ci-environments-api
- collection_type: open
  name: GitLab access_requests error_tracking API
  slug: open-gitlab-ci-error-tracking-api
- collection_type: open
  name: GitLab access_requests events API
  slug: open-gitlab-ci-events-api
- collection_type: open
  name: GitLab access_requests feature_flags API
  slug: open-gitlab-ci-feature-flags-api
- collection_type: open
  name: GitLab access_requests features API
  slug: open-gitlab-ci-features-api
- collection_type: open
  name: GitLab access_requests files API
  slug: open-gitlab-ci-files-api
- collection_type: open
  name: GitLab access_requests freeze_periods API
  slug: open-gitlab-ci-freeze-periods-api
- collection_type: open
  name: GitLab access_requests geo API
  slug: open-gitlab-ci-geo-api
- collection_type: open
  name: GitLab access_requests gitlab_pages API
  slug: open-gitlab-ci-gitlab-pages-api
- collection_type: open
  name: GitLab access_requests glql API
  slug: open-gitlab-ci-glql-api
- collection_type: open
  name: GitLab access_requests group_import_and_export API
  slug: open-gitlab-ci-group-import-and-export-api
- collection_type: open
  name: GitLab access_requests groups API
  slug: open-gitlab-ci-groups-api
- collection_type: open
  name: GitLab access_requests hooks API
  slug: open-gitlab-ci-hooks-api
- collection_type: open
  name: GitLab access_requests imports API
  slug: open-gitlab-ci-imports-api
- collection_type: open
  name: GitLab access_requests instance API
  slug: open-gitlab-ci-instance-api
- collection_type: open
  name: GitLab access_requests integrations API
  slug: open-gitlab-ci-integrations-api
- collection_type: open
  name: GitLab access_requests internal_operations API
  slug: open-gitlab-ci-internal-operations-api
- collection_type: open
  name: GitLab access_requests invitations API
  slug: open-gitlab-ci-invitations-api
- collection_type: open
  name: GitLab access_requests issues API
  slug: open-gitlab-ci-issues-api
- collection_type: open
  name: GitLab access_requests jira_connect_subscriptions API
  slug: open-gitlab-ci-jira-connect-subscriptions-api
- collection_type: open
  name: GitLab access_requests job_artifacts API
  slug: open-gitlab-ci-job-artifacts-api
- collection_type: open
  name: GitLab access_requests jobs API
  slug: open-gitlab-ci-jobs-api
- collection_type: open
  name: GitLab access_requests keys API
  slug: open-gitlab-ci-keys-api
- collection_type: open
  name: GitLab access_requests ldap API
  slug: open-gitlab-ci-ldap-api
- collection_type: open
  name: GitLab access_requests markdown API
  slug: open-gitlab-ci-markdown-api
- collection_type: open
  name: GitLab access_requests members API
  slug: open-gitlab-ci-members-api
- collection_type: open
  name: GitLab access_requests merge_request_approvals API
  slug: open-gitlab-ci-merge-request-approvals-api
- collection_type: open
  name: GitLab access_requests merge_requests API
  slug: open-gitlab-ci-merge-requests-api
- collection_type: open
  name: GitLab access_requests metadata API
  slug: open-gitlab-ci-metadata-api
- collection_type: open
  name: GitLab access_requests metric_images API
  slug: open-gitlab-ci-metric-images-api
- collection_type: open
  name: GitLab access_requests metrics API
  slug: open-gitlab-ci-metrics-api
- collection_type: open
  name: GitLab access_requests migrations API
  slug: open-gitlab-ci-migrations-api
- collection_type: open
  name: GitLab access_requests ml_model_registry API
  slug: open-gitlab-ci-ml-model-registry-api
- collection_type: open
  name: GitLab access_requests namespaces API
  slug: open-gitlab-ci-namespaces-api
- collection_type: open
  name: GitLab access_requests offline_transfers API
  slug: open-gitlab-ci-offline-transfers-api
- collection_type: open
  name: GitLab access_requests organizations API
  slug: open-gitlab-ci-organizations-api
- collection_type: open
  name: GitLab access_requests packages API
  slug: open-gitlab-ci-packages-api
- collection_type: open
  name: GitLab access_requests pipeline_schedules API
  slug: open-gitlab-ci-pipeline-schedules-api
- collection_type: open
  name: GitLab access_requests pipelines API
  slug: open-gitlab-ci-pipelines-api
- collection_type: open
  name: GitLab access_requests plan_limits API
  slug: open-gitlab-ci-plan-limits-api
- collection_type: open
  name: GitLab access_requests project_import API
  slug: open-gitlab-ci-project-import-api
- collection_type: open
  name: GitLab access_requests project_snapshots API
  slug: open-gitlab-ci-project-snapshots-api
- collection_type: open
  name: GitLab access_requests project_templates API
  slug: open-gitlab-ci-project-templates-api
- collection_type: open
  name: GitLab access_requests project_topics API
  slug: open-gitlab-ci-project-topics-api
- collection_type: open
  name: GitLab access_requests projects API
  slug: open-gitlab-ci-projects-api
- collection_type: open
  name: GitLab access_requests projects_job_token_scope API
  slug: open-gitlab-ci-projects-job-token-scope-api
- collection_type: open
  name: GitLab access_requests protected_branches API
  slug: open-gitlab-ci-protected-branches-api
- collection_type: open
  name: GitLab access_requests protected_tags API
  slug: open-gitlab-ci-protected-tags-api
- collection_type: open
  name: GitLab access_requests pypi_packages API
  slug: open-gitlab-ci-pypi-packages-api
- collection_type: open
  name: GitLab access_requests releases API
  slug: open-gitlab-ci-releases-api
- collection_type: open
  name: GitLab access_requests remote_mirrors API
  slug: open-gitlab-ci-remote-mirrors-api
- collection_type: open
  name: GitLab access_requests repositories API
  slug: open-gitlab-ci-repositories-api
- collection_type: open
  name: GitLab access_requests resource_events API
  slug: open-gitlab-ci-resource-events-api
- collection_type: open
  name: GitLab access_requests runners API
  slug: open-gitlab-ci-runners-api
- collection_type: open
  name: GitLab access_requests search API
  slug: open-gitlab-ci-search-api
- collection_type: open
  name: GitLab access_requests secure_files API
  slug: open-gitlab-ci-secure-files-api
- collection_type: open
  name: GitLab access_requests snippets API
  slug: open-gitlab-ci-snippets-api
- collection_type: open
  name: GitLab access_requests submodules API
  slug: open-gitlab-ci-submodules-api
- collection_type: open
  name: GitLab access_requests suggestions API
  slug: open-gitlab-ci-suggestions-api
- collection_type: open
  name: GitLab access_requests tags API
  slug: open-gitlab-ci-tags-api
- collection_type: open
  name: GitLab access_requests terraform API
  slug: open-gitlab-ci-terraform-api
- collection_type: open
  name: GitLab access_requests unleash API
  slug: open-gitlab-ci-unleash-api
- collection_type: open
  name: GitLab access_requests usage_data API
  slug: open-gitlab-ci-usage-data-api
- collection_type: open
  name: GitLab access_requests users API
  slug: open-gitlab-ci-users-api
- collection_type: open
  name: GitLab access_requests web_commits API
  slug: open-gitlab-ci-web-commits-api
- collection_type: open
  name: GitLab access_requests wikis API
  slug: open-gitlab-ci-wikis-api
- collection_type: open
  name: GitLab API
  slug: open-gitlab-ci
common:
- group: design
  href: https://artifacts.apis.io/gitlab-ci/rules/gitlab-ci-rules.yml
  title: ''
  type: Spectral
  url: rules/gitlab-ci-rules.yml
- group: design
  href: https://artifacts.apis.io/gitlab-ci/json-ld/gitlab-ci-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gitlab-ci-context.jsonld
- group: design
  href: https://artifacts.apis.io/gitlab-ci/vocabulary/gitlab-ci-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitlab-ci-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gitlab-ci/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gitlab-ci/data-model/gitlab-ci-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitlab-ci-data-model.yml
- group: design
  href: https://artifacts.apis.io/gitlab-ci/conventions/gitlab-ci-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gitlab-ci-conventions.yml
- group: design
  href: https://artifacts.apis.io/gitlab-ci/conventions/gitlab-ci-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitlab-ci-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gitlab.com/
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/gitlab/
- group: design
  href: https://artifacts.apis.io/gitlab-ci/errors/gitlab-ci-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitlab-ci-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitlab-ci/conformance/gitlab-ci-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitlab-ci-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gitlab-ci/mcp/gitlab-ci-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitlab-ci-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gitlab-ci/well-known/gitlab-ci-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitlab-ci-well-known.yml
- group: other
  href: https://artifacts.apis.io/gitlab-ci/hosts/gitlab-ci-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gitlab-ci-hosts.yml
- group: other
  href: https://artifacts.apis.io/gitlab-ci/vendors/gitlab-ci-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gitlab-ci-vendors.yml
- group: build
  href: https://artifacts.apis.io/gitlab-ci/packages/gitlab-ci-packages.yml
  title: ''
  type: SDKs
  url: packages/gitlab-ci-packages.yml
- group: build
  href: https://artifacts.apis.io/gitlab-ci/packages/gitlab-ci-packages.yml
  title: ''
  type: Packages
  url: packages/gitlab-ci-packages.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-ci/scopes/gitlab-ci-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitlab-ci-scopes.yml
- group: other
  href: https://artifacts.apis.io/gitlab-ci/capabilities/gitlab-ci-capability-edges.yml
  title: GitLab CI/CD Business Capability Map
  type: X-CapabilityMap
  url: capabilities/gitlab-ci-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gitlab-ci/agentic-access/gitlab-ci-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitlab-ci-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-ci/security/gitlab-ci-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gitlab-ci-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-ci/security/gitlab-ci-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitlab-ci-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-ci/security/gitlab-ci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitlab-ci-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-ci/authentication/gitlab-ci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitlab-ci-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://about.gitlab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitlab.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://about.gitlab.com/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://gitlab.com/gitlab-org/gitlab
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitlab.com/
- group: commercial
  href: https://artifacts.apis.io/gitlab-ci/plans/gitlab-ci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitlab-ci-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gitlab-ci/rate-limits/gitlab-ci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitlab-ci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitlab-ci/finops/gitlab-ci-finops.yml
  title: ''
  type: FinOps
  url: finops/gitlab-ci-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.gitlab.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://about.gitlab.com/atom.xml
created: '2026-05-08'
description: GitLab CI/CD is the built-in continuous integration, delivery and deployment platform for GitLab. The CI/CD surface area within GitLab's REST API v4 covers pipelines, jobs, pipeline schedules, pipeline triggers, runners, agents, releases, environments, deployments, package and container registries, and the security/dependency scanners. GitLab also exposes a GraphQL API.
finops:
- has_sources: true
  method: derived
  name: GitLab CI/CD Finops
  primary_unit: user
  service_category: ''
  slug: gitlab-ci-finops
  template: false
graphqls:
- description: GitLab's GraphQL API at /api/graphql. Many CI/CD entities (Pipeline, CiJob, CiRunner, MergeRequest pipelines) are exposed via GraphQL queries and mutations.
  name: GitLab CI/CD GraphQL API
  slug: gitlab-ci-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitlab-ci.png
json_schemas:
- name: API_Entities_AccessRequester
  property_count: 11
  slug: gitlab-ci-api-entities-access-requester
- name: API_Entities_Application
  property_count: 6
  slug: gitlab-ci-api-entities-application
- name: API_Entities_ApplicationWithSecret
  property_count: 7
  slug: gitlab-ci-api-entities-application-with-secret
- name: API_Entities_AuditEvent
  property_count: 7
  slug: gitlab-ci-api-entities-audit-event
- name: API_Entities_Avatar
  property_count: 1
  slug: gitlab-ci-api-entities-avatar
- name: API_Entities_AwardEmoji
  property_count: 8
  slug: gitlab-ci-api-entities-award-emoji
- name: API_Entities_Badge
  property_count: 7
  slug: gitlab-ci-api-entities-badge
- name: API_Entities_BasicBadgeDetails
  property_count: 5
  slug: gitlab-ci-api-entities-basic-badge-details
- name: API_Entities_BatchedBackgroundMigration
  property_count: 8
  slug: gitlab-ci-api-entities-batched-background-migration
- name: API_Entities_Branch
  property_count: 9
  slug: gitlab-ci-api-entities-branch
- name: API_Entities_Ci_Catalog_Resources_Version
  property_count: 1
  slug: gitlab-ci-api-entities-ci-catalog-resources-version
- name: API_Entities_Ci_JobBasic
  property_count: 20
  slug: gitlab-ci-api-entities-ci-job-basic
- name: API_Entities_Ci_JobRouter_DiscoveryInformation
  property_count: 1
  slug: gitlab-ci-api-entities-ci-job-router-discovery-information
- name: API_Entities_Ci_Job
  property_count: 27
  slug: gitlab-ci-api-entities-ci-job
- name: API_Entities_Ci_Lint_Result
  property_count: 6
  slug: gitlab-ci-api-entities-ci-lint-result
- name: API_Entities_Ci_Pipeline
  property_count: 22
  slug: gitlab-ci-api-entities-ci-pipeline
- name: API_Entities_Ci_ResetTokenResult
  property_count: 2
  slug: gitlab-ci-api-entities-ci-reset-token-result
- name: API_Entities_Ci_ResourceGroup
  property_count: 5
  slug: gitlab-ci-api-entities-ci-resource-group
- name: API_Entities_Ci_RunnerRegistrationDetails
  property_count: 3
  slug: gitlab-ci-api-entities-ci-runner-registration-details
- name: API_Entities_Clusters_Agent
  property_count: 6
  slug: gitlab-ci-api-entities-clusters-agent
- name: API_Entities_Clusters_AgentTokenBasic
  property_count: 7
  slug: gitlab-ci-api-entities-clusters-agent-token-basic
- name: API_Entities_Clusters_AgentToken
  property_count: 8
  slug: gitlab-ci-api-entities-clusters-agent-token
- name: API_Entities_Clusters_AgentTokenWithToken
  property_count: 9
  slug: gitlab-ci-api-entities-clusters-agent-token-with-token
- name: API_Entities_CommitDetail
  property_count: 19
  slug: gitlab-ci-api-entities-commit-detail
- name: API_Entities_CommitNote
  property_count: 6
  slug: gitlab-ci-api-entities-commit-note
- name: API_Entities_Commit
  property_count: 15
  slug: gitlab-ci-api-entities-commit
- name: API_Entities_CommitStatus
  property_count: 14
  slug: gitlab-ci-api-entities-commit-status
- name: API_Entities_ContainerRegistry_Repository
  property_count: 12
  slug: gitlab-ci-api-entities-container-registry-repository
- name: API_Entities_ContainerRegistry_TagDetails
  property_count: 8
  slug: gitlab-ci-api-entities-container-registry-tag-details
- name: API_Entities_ContainerRegistry_Tag
  property_count: 3
  slug: gitlab-ci-api-entities-container-registry-tag
- name: API_Entities_CustomAttribute
  property_count: 2
  slug: gitlab-ci-api-entities-custom-attribute
- name: API_Entities_DeployKey
  property_count: 11
  slug: gitlab-ci-api-entities-deploy-key
- name: API_Entities_DeployKeysProject
  property_count: 12
  slug: gitlab-ci-api-entities-deploy-keys-project
- name: API_Entities_DeploymentExtended
  property_count: 13
  slug: gitlab-ci-api-entities-deployment-extended
- name: API_Entities_Dictionary_Table
  property_count: 3
  slug: gitlab-ci-api-entities-dictionary-table
- name: API_Entities_Diff
  property_count: 11
  slug: gitlab-ci-api-entities-diff
- name: API_Entities_DraftNote
  property_count: 9
  slug: gitlab-ci-api-entities-draft-note
- name: API_Entities_EnvironmentBasic
  property_count: 6
  slug: gitlab-ci-api-entities-environment-basic
- name: API_Entities_Environment
  property_count: 16
  slug: gitlab-ci-api-entities-environment
- name: API_Entities_ErrorTracking_ClientKey
  property_count: 4
  slug: gitlab-ci-api-entities-error-tracking-client-key
- name: API_Entities_ErrorTracking_ProjectSetting
  property_count: 5
  slug: gitlab-ci-api-entities-error-tracking-project-setting
- name: API_Entities_Event
  property_count: 16
  slug: gitlab-ci-api-entities-event
- name: API_Entities_Feature_Definition
  property_count: 10
  slug: gitlab-ci-api-entities-feature-definition
- name: API_Entities_FeatureFlag
  property_count: 8
  slug: gitlab-ci-api-entities-feature-flag
- name: API_Entities_FeatureFlag_UserList
  property_count: 9
  slug: gitlab-ci-api-entities-feature-flag-user-list
- name: API_Entities_Member
  property_count: 21
  slug: gitlab-ci-api-entities-member
- name: API_Entities_MergeRequestBasic
  property_count: 55
  slug: gitlab-ci-api-entities-merge-request-basic
- name: API_Entities_MetricImage
  property_count: 6
  slug: gitlab-ci-api-entities-metric-image
- name: API_Entities_PersonalAccessToken
  property_count: 11
  slug: gitlab-ci-api-entities-personal-access-token
- name: API_Entities_PersonalAccessTokenWithLastUsedIps
  property_count: 12
  slug: gitlab-ci-api-entities-personal-access-token-with-last-used-ips
- name: API_Entities_PersonalAccessTokenWithToken
  property_count: 12
  slug: gitlab-ci-api-entities-personal-access-token-with-token
- name: API_Entities_ResourceAccessTokenWithToken
  property_count: 15
  slug: gitlab-ci-api-entities-resource-access-token-with-token
- name: API_Entities_SupplyChain_Attestation
  property_count: 12
  slug: gitlab-ci-api-entities-supply-chain-attestation
- name: API_Entities_System_BroadcastMessage
  property_count: 12
  slug: gitlab-ci-api-entities-system-broadcast-message
- name: API_Entities_Trigger
  property_count: 8
  slug: gitlab-ci-api-entities-trigger
- name: patchApiV4ProjectsIdErrorTrackingSettings
  property_count: 2
  slug: gitlab-ci-patch-api-v4-projects-id-error-tracking-settings
- name: postApiV4AdminCiVariables
  property_count: 7
  slug: gitlab-ci-post-api-v4-admin-ci-variables
- name: postApiV4AdminClustersAdd
  property_count: 8
  slug: gitlab-ci-post-api-v4-admin-clusters-add
- name: postApiV4Applications
  property_count: 4
  slug: gitlab-ci-post-api-v4-applications
- name: postApiV4BroadcastMessages
  property_count: 10
  slug: gitlab-ci-post-api-v4-broadcast-messages
- name: postApiV4FeaturesName
  property_count: 11
  slug: gitlab-ci-post-api-v4-features-name
- name: postApiV4GroupsIdAccessTokensSelfRotate
  property_count: 1
  slug: gitlab-ci-post-api-v4-groups-id-access-tokens-self-rotate
- name: postApiV4GroupsIdBadges
  property_count: 3
  slug: gitlab-ci-post-api-v4-groups-id-badges
- name: postApiV4GroupsIdClustersUser
  property_count: 8
  slug: gitlab-ci-post-api-v4-groups-id-clusters-user
- name: postApiV4GroupsIdDeployTokens
  property_count: 4
  slug: gitlab-ci-post-api-v4-groups-id-deploy-tokens
- name: postApiV4GroupsIdEpicsEpicIidAwardEmoji
  property_count: 1
  slug: gitlab-ci-post-api-v4-groups-id-epics-epic-iid-award-emoji
- name: postApiV4GroupsIdEpicsEpicIidNotesNoteIdAwardEmoji
  property_count: 1
  slug: gitlab-ci-post-api-v4-groups-id-epics-epic-iid-notes-note-id-award-emoji
- name: postApiV4GroupsIdVariables
  property_count: 9
  slug: gitlab-ci-post-api-v4-groups-id-variables
- name: postApiV4PersonalAccessTokensSelfRotate
  property_count: 1
  slug: gitlab-ci-post-api-v4-personal-access-tokens-self-rotate
- name: postApiV4ProjectsIdBadges
  property_count: 3
  slug: gitlab-ci-post-api-v4-projects-id-badges
- name: postApiV4ProjectsIdCatalogPublish
  property_count: 2
  slug: gitlab-ci-post-api-v4-projects-id-catalog-publish
- name: postApiV4ProjectsIdCiLint
  property_count: 4
  slug: gitlab-ci-post-api-v4-projects-id-ci-lint
- name: postApiV4ProjectsIdClusterAgentsAgentIdTokens
  property_count: 2
  slug: gitlab-ci-post-api-v4-projects-id-cluster-agents-agent-id-tokens
- name: postApiV4ProjectsIdClusterAgents
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-cluster-agents
- name: postApiV4ProjectsIdClustersUser
  property_count: 8
  slug: gitlab-ci-post-api-v4-projects-id-clusters-user
- name: postApiV4ProjectsIdDeployTokens
  property_count: 4
  slug: gitlab-ci-post-api-v4-projects-id-deploy-tokens
- name: postApiV4ProjectsIdEnvironmentsEnvironmentIdStop
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-environments-environment-id-stop
- name: postApiV4ProjectsIdEnvironments
  property_count: 8
  slug: gitlab-ci-post-api-v4-projects-id-environments
- name: postApiV4ProjectsIdEnvironmentsStopStale
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-environments-stop-stale
- name: postApiV4ProjectsIdFeatureFlags
  property_count: 5
  slug: gitlab-ci-post-api-v4-projects-id-feature-flags
- name: postApiV4ProjectsIdFeatureFlagsUserLists
  property_count: 2
  slug: gitlab-ci-post-api-v4-projects-id-feature-flags-user-lists
- name: postApiV4ProjectsIdIssuesIssueIidAwardEmoji
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-issues-issue-iid-award-emoji
- name: postApiV4ProjectsIdIssuesIssueIidNotesNoteIdAwardEmoji
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-issues-issue-iid-notes-note-id-award-emoji
- name: postApiV4ProjectsIdJobsJobIdCancel
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-jobs-job-id-cancel
- name: postApiV4ProjectsIdJobsJobIdPlay
  property_count: 2
  slug: gitlab-ci-post-api-v4-projects-id-jobs-job-id-play
- name: postApiV4ProjectsIdJobsJobIdRetry
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-jobs-job-id-retry
- name: postApiV4ProjectsIdMergeRequestsMergeRequestIidAwardEmoji
  property_count: 1
  slug: gitlab-ci-post-api-v4-projects-id-merge-requests-merge-request-iid-award-emoji
- name: postApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotes
  property_count: 5
  slug: gitlab-ci-post-api-v4-projects-id-merge-requests-merge-request-iid-draft-notes
- name: postApiV4ProjectsId_refRef_triggerPipeline
  property_count: 3
  slug: gitlab-ci-post-api-v4-projects-id-ref-ref-trigger-pipeline
- name: postApiV4ProjectsIdRepositoryBranches
  property_count: 2
  slug: gitlab-ci-post-api-v4-projects-id-repository-branches
- name: postApiV4ProjectsIdRepositoryCommitsShaComments
  property_count: 4
  slug: gitlab-ci-post-api-v4-projects-id-repository-commits-sha-comments
- name: postApiV4ProjectsIdStatusesSha
  property_count: 8
  slug: gitlab-ci-post-api-v4-projects-id-statuses-sha
- name: postApiV4ProjectsIdTriggers
  property_count: 2
  slug: gitlab-ci-post-api-v4-projects-id-triggers
- name: postApiV4ProjectsIdVariables
  property_count: 9
  slug: gitlab-ci-post-api-v4-projects-id-variables
- name: postApiV4RunnersResetAuthenticationToken
  property_count: 1
  slug: gitlab-ci-post-api-v4-runners-reset-authentication-token
- name: postApiV4Runners
  property_count: 12
  slug: gitlab-ci-post-api-v4-runners
- name: postApiV4RunnersVerify
  property_count: 2
  slug: gitlab-ci-post-api-v4-runners-verify
- name: putApiV4AdminBatchedBackgroundMigrationsIdPause
  property_count: 1
  slug: gitlab-ci-put-api-v4-admin-batched-background-migrations-id-pause
- name: putApiV4AdminBatchedBackgroundMigrationsIdResume
  property_count: 1
  slug: gitlab-ci-put-api-v4-admin-batched-background-migrations-id-resume
- name: putApiV4AdminCiVariablesKey
  property_count: 6
  slug: gitlab-ci-put-api-v4-admin-ci-variables-key
- name: putApiV4AdminClustersClusterId
  property_count: 8
  slug: gitlab-ci-put-api-v4-admin-clusters-cluster-id
- name: putApiV4BroadcastMessagesId
  property_count: 10
  slug: gitlab-ci-put-api-v4-broadcast-messages-id
- name: putApiV4GroupsIdAccessRequestsUserIdApprove
  property_count: 1
  slug: gitlab-ci-put-api-v4-groups-id-access-requests-user-id-approve
- name: putApiV4GroupsIdBadgesBadgeId
  property_count: 3
  slug: gitlab-ci-put-api-v4-groups-id-badges-badge-id
- name: putApiV4GroupsIdClustersClusterId
  property_count: 8
  slug: gitlab-ci-put-api-v4-groups-id-clusters-cluster-id
- name: putApiV4GroupsIdCustomAttributesKey
  property_count: 1
  slug: gitlab-ci-put-api-v4-groups-id-custom-attributes-key
- name: putApiV4GroupsIdVariablesKey
  property_count: 7
  slug: gitlab-ci-put-api-v4-groups-id-variables-key
- name: putApiV4ProjectsIdAccessRequestsUserIdApprove
  property_count: 1
  slug: gitlab-ci-put-api-v4-projects-id-access-requests-user-id-approve
- name: putApiV4ProjectsIdBadgesBadgeId
  property_count: 3
  slug: gitlab-ci-put-api-v4-projects-id-badges-badge-id
- name: putApiV4ProjectsIdClustersClusterId
  property_count: 8
  slug: gitlab-ci-put-api-v4-projects-id-clusters-cluster-id
- name: putApiV4ProjectsIdCustomAttributesKey
  property_count: 1
  slug: gitlab-ci-put-api-v4-projects-id-custom-attributes-key
- name: putApiV4ProjectsIdEnvironmentsEnvironmentId
  property_count: 7
  slug: gitlab-ci-put-api-v4-projects-id-environments-environment-id
- name: putApiV4ProjectsIdErrorTrackingSettings
  property_count: 2
  slug: gitlab-ci-put-api-v4-projects-id-error-tracking-settings
- name: putApiV4ProjectsIdFeatureFlagsFeatureFlagName
  property_count: 4
  slug: gitlab-ci-put-api-v4-projects-id-feature-flags-feature-flag-name
- name: putApiV4ProjectsIdFeatureFlagsUserListsIid
  property_count: 2
  slug: gitlab-ci-put-api-v4-projects-id-feature-flags-user-lists-iid
- name: putApiV4ProjectsIdMergeRequestsMergeRequestIidDraftNotesDraftNoteId
  property_count: 2
  slug: gitlab-ci-put-api-v4-projects-id-merge-requests-merge-request-iid-draft-notes-draft-note-id
- name: putApiV4ProjectsIdRepositoryBranchesBranchProtect
  property_count: 2
  slug: gitlab-ci-put-api-v4-projects-id-repository-branches-branch-protect
- name: putApiV4ProjectsIdResourceGroupsKey
  property_count: 1
  slug: gitlab-ci-put-api-v4-projects-id-resource-groups-key
- name: putApiV4ProjectsIdTriggersTriggerId
  property_count: 1
  slug: gitlab-ci-put-api-v4-projects-id-triggers-trigger-id
- name: putApiV4ProjectsIdVariablesKey
  property_count: 8
  slug: gitlab-ci-put-api-v4-projects-id-variables-key
json_structures:
- name: GitLab CI/CD Structure
  property_count: 0
  slug: gitlab-ci-structure
jsonld:
- class_count: 120
  name: Gitlab Ci Context
  property_count: 374
  slug: gitlab-ci-context
layout: provider
mcp_servers:
- description: Remote MCP server at gitlab.com over HTTP.
  name: GitLab CI/CD MCP Server
  slug: gitlab-ci
modified: '2026-05-19'
name: GitLab CI/CD
nav: Providers
network: true
overview: 'GitLab CI/CD publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 175 APIs, including access_requests API, access_tokens API, Agents API, and 172 more. Tagged areas include DevOps, CI/CD, Pipelines, GitLab, and DevSecOps.


  The GitLab CI/CD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GitLab CI/CD''s developer surface includes authentication, documentation, pricing, GitHub presence, engineering blog, and 29 more developer resources.'
plans:
- name: GitLab CI/CD Plans Pricing
  plan_count: 9
  slug: gitlab-ci-plans-pricing
- name: GitLab CI/CD Price Estimates
  plan_count: 0
  slug: gitlab-ci-price-estimates
random_paper: 36
rate_limits:
- limit_count: 2
  name: GitLab CI/CD Rate Limits
  slug: gitlab-ci-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: GitLab CI/CD API Rules
  rule_count: 68
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 27
  slug: gitlab-ci-rules
scopes:
- name: GitLab CI/CD Scopes
  scope_count: 9
  slug: gitlab-ci-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 15.1
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.2
  coverage:
    artifact_dirs: 38
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.7
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 70.5
    developer_ergonomics: 39.0
    discoverability: 80.0
    operational_transparency: 47.6
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 34.5
      total: 174
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/gitlab-ci/gitlab-ci-2026-06-20T181847.png
security:
- kind: authentication
  name: GitLab CI/CD Authentication
  slug: gitlab-ci-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GitLab CI/CD Domain Security
  slug: gitlab-ci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitLab CI/CD Vulnerability Disclosure
  slug: gitlab-ci-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: GitLab CI/CD Trust Center
  slug: gitlab-ci-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, CSA STAR
skill_count: 4
skills:
- name: gitlab-ci-ci-jobs-run
  slug: gitlab-ci-ci-jobs-run
  url: https://artifacts.apis.io/gitlab-ci/skills/gitlab-ci-ci-jobs-run.md
- name: gitlab-ci-create-and-monitor-pipeline
  slug: gitlab-ci-create-and-monitor-pipeline
  url: https://artifacts.apis.io/gitlab-ci/skills/gitlab-ci-create-and-monitor-pipeline.md
- name: gitlab-ci-download-job-artifact
  slug: gitlab-ci-download-job-artifact
  url: https://artifacts.apis.io/gitlab-ci/skills/gitlab-ci-download-job-artifact.md
- name: gitlab-ci-pipeline-schedule-run
  slug: gitlab-ci-pipeline-schedule-run
  url: https://artifacts.apis.io/gitlab-ci/skills/gitlab-ci-pipeline-schedule-run.md
slug: gitlab-ci
tags:
- DevOps
- CI/CD
- Pipelines
- GitLab
- DevSecOps
- Runners
- Container Registry
- Developer Tools
website: https://about.gitlab.com/
---
