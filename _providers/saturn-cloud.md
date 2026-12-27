---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 174
  human_in_the_loop: 8
  name: Saturn Cloud Agentic Access
  operation_count: 339
  slug: saturn-cloud-agentic-access
  summary_line: 339 operations · 174 acting · 8 human-in-the-loop
api_count: 2
apis:
- description: Dedicated and serverless inference endpoints that speak the OpenAI HTTP API (chat completions, models, videos). Each endpoint has its own URL; add /v1 for an OpenAI client base URL and send a Saturn C
  name: Saturn Cloud Inference Endpoints
  slug: inference-endpoints
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The active API from Saturn Cloud, for active.
  name: Saturn Cloud Active API
  slug: saturn-cloud-active-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The api_status API from Saturn Cloud, for api_status.
  name: Saturn Cloud API Status API
  slug: saturn-cloud-api-status-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The api_tokens API from Saturn Cloud, for api_tokens.
  name: Saturn Cloud API Tokens API
  slug: saturn-cloud-api-tokens-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The artifacts API from Saturn Cloud, for artifacts.
  name: Saturn Cloud Artifacts API
  slug: saturn-cloud-artifacts-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The authorization API from Saturn Cloud, for authorization.
  name: Saturn Cloud Authorization API
  slug: saturn-cloud-authorization-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The clusters API from Saturn Cloud, for clusters.
  name: Saturn Cloud Clusters API
  slug: saturn-cloud-clusters-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The current_user API from Saturn Cloud, for current_user.
  name: Saturn Cloud Current User API
  slug: saturn-cloud-current-user-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The dask_clusters API from Saturn Cloud, for dask_clusters.
  name: Saturn Cloud Dask Clusters API
  slug: saturn-cloud-dask-clusters-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The datasets API from Saturn Cloud, for datasets.
  name: Saturn Cloud Datasets API
  slug: saturn-cloud-datasets-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The deployments API from Saturn Cloud, for deployments.
  name: Saturn Cloud Deployments API
  slug: saturn-cloud-deployments-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The external_repo_attachments API from Saturn Cloud, for external_repo_attachments.
  name: Saturn Cloud External Repo Attachments API
  slug: saturn-cloud-external-repo-attachments-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The external_repos API from Saturn Cloud, for external_repos.
  name: Saturn Cloud External Repos API
  slug: saturn-cloud-external-repos-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The feedback API from Saturn Cloud, for feedback.
  name: Saturn Cloud Feedback API
  slug: saturn-cloud-feedback-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The fine-tuning jobs API from Saturn Cloud, for fine-tuning jobs.
  name: Saturn Cloud fine-tuning jobs API
  slug: saturn-cloud-fine-tuning-jobs-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The github_pats API from Saturn Cloud, for github_pats.
  name: Saturn Cloud Github Pats API
  slug: saturn-cloud-github-pats-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The groups API from Saturn Cloud, for groups.
  name: Saturn Cloud Groups API
  slug: saturn-cloud-groups-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The image_tags API from Saturn Cloud, for image_tags.
  name: Saturn Cloud Image Tags API
  slug: saturn-cloud-image-tags-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The images API from Saturn Cloud, for images.
  name: Saturn Cloud Images API
  slug: saturn-cloud-images-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The inference endpoints API from Saturn Cloud, for inference endpoints.
  name: Saturn Cloud inference endpoints API
  slug: saturn-cloud-inference-endpoints-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The info API from Saturn Cloud, for info.
  name: Saturn Cloud Info API
  slug: saturn-cloud-info-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The invitations API from Saturn Cloud, for invitations.
  name: Saturn Cloud Invitations API
  slug: saturn-cloud-invitations-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The jobs API from Saturn Cloud, for jobs.
  name: Saturn Cloud Jobs API
  slug: saturn-cloud-jobs-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The limits API from Saturn Cloud, for limits.
  name: Saturn Cloud Limits API
  slug: saturn-cloud-limits-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The notifications API from Saturn Cloud, for notifications.
  name: Saturn Cloud Notifications API
  slug: saturn-cloud-notifications-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The object_storage API from Saturn Cloud, for object_storage.
  name: Saturn Cloud Object Storage API
  slug: saturn-cloud-object-storage-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The orgs API from Saturn Cloud, for orgs.
  name: Saturn Cloud Orgs API
  slug: saturn-cloud-orgs-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The recipes API from Saturn Cloud, for recipes.
  name: Saturn Cloud Recipes API
  slug: saturn-cloud-recipes-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The secrets API from Saturn Cloud, for secrets.
  name: Saturn Cloud Secrets API
  slug: saturn-cloud-secrets-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The service_account_entitlements API from Saturn Cloud, for service_account_entitlements.
  name: Saturn Cloud Service Account Entitlements API
  slug: saturn-cloud-service-account-entitlements-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The service_accounts API from Saturn Cloud, for service_accounts.
  name: Saturn Cloud Service Accounts API
  slug: saturn-cloud-service-accounts-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The shared_folder_attachments API from Saturn Cloud, for shared_folder_attachments.
  name: Saturn Cloud Shared Folder Attachments API
  slug: saturn-cloud-shared-folder-attachments-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The shared_folders API from Saturn Cloud, for shared_folders.
  name: Saturn Cloud Shared Folders API
  slug: saturn-cloud-shared-folders-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The ssh_private_keys API from Saturn Cloud, for ssh_private_keys.
  name: Saturn Cloud Ssh Private Keys API
  slug: saturn-cloud-ssh-private-keys-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The ssh_public_keys API from Saturn Cloud, for ssh_public_keys.
  name: Saturn Cloud Ssh Public Keys API
  slug: saturn-cloud-ssh-public-keys-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The token_factory API from Saturn Cloud, for token_factory.
  name: Saturn Cloud Token Factory API
  slug: saturn-cloud-token-factory-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The token_factory_credentials API from Saturn Cloud, for token_factory_credentials.
  name: Saturn Cloud Token Factory Credentials API
  slug: saturn-cloud-token-factory-credentials-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The users API from Saturn Cloud, for users.
  name: Saturn Cloud Users API
  slug: saturn-cloud-users-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The vms API from Saturn Cloud, for vms.
  name: Saturn Cloud Vms API
  slug: saturn-cloud-vms-api
- baseURL: https://app.community.saturnenterprise.io
  baseurl_source: declared
  description: The workspaces API from Saturn Cloud, for workspaces.
  name: Saturn Cloud Workspaces API
  slug: saturn-cloud-workspaces-api
artifact_total: 59
common:
- group: build
  href: https://artifacts.apis.io/saturn-cloud/integrations/saturn-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/saturn-cloud-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/saturn-cloud/agentic-access/saturn-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saturn-cloud-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/saturn-cloud/rate-limits/saturn-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saturn-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saturn-cloud/plans/saturn-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saturn-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saturn-cloud/rules/saturn-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/saturn-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/saturn-cloud/json-ld/saturn-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saturn-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/saturn-cloud/vocabulary/saturn-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saturn-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saturn-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saturn-cloud/data-model/saturn-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saturn-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/saturn-cloud/cli/saturn-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/saturn-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/saturn-cloud/changelog/saturn-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/saturn-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/saturn-cloud/conventions/saturn-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saturn-cloud-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://saturncloud.io/security/
- group: auth
  href: https://artifacts.apis.io/saturn-cloud/security/saturn-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saturn-cloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/saturn-cloud/authentication/saturn-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saturn-cloud-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://saturncloud.io/docs/release-notes/2026/2026.02.01/
- group: design
  href: https://artifacts.apis.io/saturn-cloud/lifecycle/saturn-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/saturn-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/saturn-cloud/conformance/saturn-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saturn-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saturn-cloud/llms/saturn-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saturn-cloud-llms.txt
- group: build
  href: https://artifacts.apis.io/saturn-cloud/mcp/saturn-cloud-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/saturn-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/saturn-cloud/mcp/saturn-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saturn-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/saturn-cloud/hosts/saturn-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saturn-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/saturn-cloud/vendors/saturn-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saturn-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/saturn-cloud/packages/saturn-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/saturn-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/saturn-cloud/packages/saturn-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/saturn-cloud-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://saturncloud.io/security/
- group: auth
  href: https://artifacts.apis.io/saturn-cloud/security/saturn-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saturn-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saturncloud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://saturncloud.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.saturncloud.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://saturncloud.io/docs/inference/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://saturncloud.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saturncloud
- group: commercial
  title: ''
  type: Pricing
  url: https://saturncloud.io/plans/saturn_cloud_plans/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saturncloud.io/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saturncloud.io/legal/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://saturncloud.io/signup/
- group: operate
  title: ''
  type: Support
  url: https://saturncloud.io/help/
- group: operate
  title: ''
  type: ChangeLog
  url: https://saturncloud.io/docs/release-notes/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://saturncloud.io/legal/privacy-policy/
created: '2026-12-23'
description: Saturn Cloud is an AI and data science platform for running notebooks (Jupyter, RStudio), scheduled jobs, deployed models and dashboards, Dask clusters and GPU inference. Its Token Factory serves dedicated and serverless OpenAI-compatible inference endpoints, fine-tuning jobs and datasets on reserved GPUs. The Saturn Cloud API, the same API the web UI uses, exposes workspaces, jobs, deployments, recipes, images, secrets, organizations and inference endpoints, and the platform can be self-hosted as Saturn Enterprise on AWS, GCP, Azure, Oracle, Nebius, Crusoe or any Kubernetes cluster.
image: https://saturncloud.io/icons/saturncloud-logo-orange-white.png
json_schemas:
- name: AppInfo
  property_count: 24
  slug: saturn-cloud-app-info
- name: Deployment
  property_count: 36
  slug: saturn-cloud-deployment
- name: FineTuneJobView
  property_count: 17
  slug: saturn-cloud-fine-tune-job-view
- name: Job
  property_count: 34
  slug: saturn-cloud-job
- name: WorkspaceCreate
  property_count: 23
  slug: saturn-cloud-workspace-create
- name: Workspace
  property_count: 36
  slug: saturn-cloud-workspace
jsonld:
- class_count: 120
  name: Saturn Cloud Context
  property_count: 276
  slug: saturn-cloud-context
layout: provider
mcp_servers:
- description: Open-source MCP server bundled in the Saturn Cloud plugin for Claude Code. It exposes the Saturn Cloud API as tools (list resources, apply recipes, start/stop, schedule jobs, fetch logs, list instance
  name: Saturn Cloud MCP server (Claude Code plugin)
  slug: saturn-cloud-mcp-server-claude-code-plugin
modified: '2026-12-23'
name: Saturn Cloud
nav: Providers
network: true
overview: 'Saturn Cloud publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Active API, API Status API, API Tokens API, and 37 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Data Science, and GPU Cloud.


  The Saturn Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Saturn Cloud''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Saturn Cloud Plans Pricing
  plan_count: 24
  slug: saturn-cloud-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Saturn Cloud Rate Limits
  slug: saturn-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Saturn Cloud API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 10
  slug: saturn-cloud-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.85
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 28.2
      derived: 0
      marker_coverage: 12.8
      total: 39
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Saturn Cloud Authentication
  slug: saturn-cloud-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Saturn Cloud Domain Security
  slug: saturn-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Saturn Cloud Trust Center
  slug: saturn-cloud-trust-center
  summary_line: SOC 2 Type 1
skill_count: 4
skills:
- name: deploy-inference-endpoint
  slug: saturn-cloud-deploy-inference-endpoint
  url: https://artifacts.apis.io/saturn-cloud/skills/saturn-cloud-deploy-inference-endpoint.md
- name: manage-api-tokens
  slug: saturn-cloud-manage-api-tokens
  url: https://artifacts.apis.io/saturn-cloud/skills/saturn-cloud-manage-api-tokens.md
- name: manage-workspace-lifecycle
  slug: saturn-cloud-manage-workspace-lifecycle
  url: https://artifacts.apis.io/saturn-cloud/skills/saturn-cloud-manage-workspace-lifecycle.md
- name: run-and-schedule-job
  slug: saturn-cloud-run-and-schedule-job
  url: https://artifacts.apis.io/saturn-cloud/skills/saturn-cloud-run-and-schedule-job.md
slug: saturn-cloud
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Data Science
- GPU Cloud
- Inference
- Jupyter
- MLOps
- Kubernetes
website: https://www.saturncloud.io/
---
