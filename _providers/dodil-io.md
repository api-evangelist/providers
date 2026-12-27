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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.6
  scored_at: '2026-12-26'
api_count: 9
apis:
- baseURL: https://api.dodil.io
  baseurl_source: declared
  description: 'Serverless apps (Compute), remote image builds, secrets and managed OpenAI/Cohere-compatible model inference (chat, embeddings, rerank, transcription, infer) on the Ignite HTTP/JSON gateway. Contract '
  name: Dodil Ignite API
  slug: ignite-api
- baseURL: https://api.dodil.io
  baseurl_source: declared
  description: 'Typed workflow and agent engine: scripts, drafts and versions, durable cloud threads, results, tools, env and templates through the ScriptumService HTTP gateway. Contract generated from the public doc'
  name: Dodil Scriptum API
  slug: scriptum-api
- baseURL: https://api.data.dodil.io
  baseurl_source: declared
  description: 'DataK3 control plane: buckets, objects, CORS and bucket policies, ingest pipelines, sources, rules, credentials, templates and hybrid vector search. Contract generated from the public documentation by'
  name: Dodil DataK3 API
  slug: k3-api
- baseURL: https://table.uk-lon-1.dodil.io
  baseurl_source: declared
  description: 'SQL-over-HTTP door of the DataK3 Tables plane (dodil.tables.v1.Tables): execute any SQL statement and run reads against a bucket database. Contract generated from the public documentation by API Evang'
  name: Dodil DataK3 Tables API
  slug: k3-tables-api
- baseURL: https://git.dodil.io
  baseurl_source: declared
  description: 'REST control plane of the Dodil git gateway: repositories, branches, refs, diffs, branch protection, visibility, SSH keys and CI checks with durable logs. Contract generated from the public documentat'
  name: Dodil Git API
  slug: git-api
- baseURL: https://registry.dodil.io
  baseurl_source: declared
  description: 'Control plane of the Docker Registry v2-compatible container registry: repositories, artifacts, tags, vulnerability reports and visibility. Contract generated from the public documentation by API Evan'
  name: Dodil Registry API
  slug: registry-api
- baseURL: https://api.dodil.io/v1/appid
  baseurl_source: declared
  description: 'AppID control plane for the sign-in pools behind the apps you build: pools, connections, key rotation, user stores, users, roles, sessions and tenants. Contract generated from the public documentation'
  name: Dodil AppID API
  slug: appid-api
- baseURL: https://appid.dodil.io/{org}/{pool}
  baseurl_source: declared
  description: 'Per-pool public issuer surface reached by browsers and end users: token, signup, recover, reset, verify and logout. Intentionally not behind api.dodil.io. Contract generated from the public documentat'
  name: Dodil AppID Issuer API
  slug: appid-issuer-api
- description: Hosted, multi-tenant Model Context Protocol server (streamable HTTP) whose tools mirror the dodil CLI across Ignite, DataK3, Git, Registry, Scriptum, AppID and organization admin. Sign-in is OAuth 2.1
  name: Dodil MCP Server
  slug: mcp
artifact_total: 66
common:
- group: build
  href: https://artifacts.apis.io/dodil-io/mcp/dodil-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dodil-io-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/dodil-io/rate-limits/dodil-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dodil-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dodil-io/plans/dodil-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dodil-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dodil-io/rules/dodil-io-rules.yml
  title: ''
  type: Spectral
  url: rules/dodil-io-rules.yml
- group: design
  href: https://artifacts.apis.io/dodil-io/json-ld/dodil-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dodil-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/dodil-io/vocabulary/dodil-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dodil-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dodil-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dodil-io/data-model/dodil-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dodil-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/dodil-io/cli/dodil-io-cli.yml
  title: ''
  type: CLI
  url: cli/dodil-io-cli.yml
- group: design
  href: https://artifacts.apis.io/dodil-io/conventions/dodil-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dodil-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dodil-io/security/dodil-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dodil-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dodil-io/security/dodil-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dodil-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dodil-io/authentication/dodil-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dodil-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dodil.io/ignite/07-feature-status
- group: design
  href: https://artifacts.apis.io/dodil-io/lifecycle/dodil-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dodil-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dodil-io/errors/dodil-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dodil-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dodil-io/conformance/dodil-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dodil-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dodil-io/llms/dodil-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dodil-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/dodil-io/mcp/dodil-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dodil-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dodil-io/well-known/dodil-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dodil-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dodil-io/hosts/dodil-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dodil-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dodil-io/integrations/dodil-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dodil-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dodil-io/vendors/dodil-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dodil-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dodil-io/packages/dodil-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dodil-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dodil-io/packages/dodil-io-packages.yml
  title: ''
  type: Packages
  url: packages/dodil-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://dodil.io/legal/security
- group: auth
  href: https://artifacts.apis.io/dodil-io/security/dodil-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dodil-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dodil.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dodil.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dodil.io
- group: commercial
  title: ''
  type: Pricing
  url: https://dodil.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.dodil.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dodilio
- group: start
  title: ''
  type: SignUp
  url: https://register.dodil.io
- group: start
  title: ''
  type: Login
  url: https://console.dodil.io
- group: operate
  title: ''
  type: Roadmap
  url: https://dodil.io/progress
- group: operate
  title: ''
  type: Support
  url: https://dodil.io/community
- group: operate
  title: ''
  type: Contact
  url: https://dodil.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dodil.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dodil.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://dodil.io/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dodil.io/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://dodil.io/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://dodil.io/legal/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.dodil.io/mcp
  - status: 200
    url: https://dodil.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Dodil (styled DODIL) is an AI-native cloud operated by Circle Technologies Pte. Ltd. (Singapore) and run from London: Ignite serverless apps and OpenAI/Cohere-compatible model inference, DataK3 (objects, HTAP tables, vector and graph on one copy of the data, reachable over S3, Postgres, Bolt, Qdrant, Pinecone and GraphQL wire adapters), Scriptum typed workflows and agents, Git with CI, a Docker Registry v2-compatible container registry and AppID sign-in for the apps you build. Every service is a strongly-typed gRPC API exposed over HTTP/JSON, discoverable through gRPC server reflection, with a unified dodil CLI and a hosted OAuth-protected MCP server at mcp.dodil.io.'
image: https://dodil.io/og-image.png
json_schemas:
- name: GetAdminTemplatesTemplateidResponse2
  property_count: 12
  slug: dodil-io-get-admin-templates-templateid-response2
- name: GetApiV1OrgsOrgslugReposNameResponse
  property_count: 13
  slug: dodil-io-get-api-v1-orgs-orgslug-repos-name-response
- name: GetApiV1ReposRepoidChecksResponse
  property_count: 11
  slug: dodil-io-get-api-v1-repos-repoid-checks-response
- name: GetApiV1ReposRepoidResponse
  property_count: 13
  slug: dodil-io-get-api-v1-repos-repoid-response
- name: GetOrgRepoArtifactsReferenceTagsResponse
  property_count: 6
  slug: dodil-io-get-org-repo-artifacts-reference-tags-response
- name: GetOrgRepoArtifactsReferenceVulnerabilitiesResponse
  property_count: 11
  slug: dodil-io-get-org-repo-artifacts-reference-vulnerabilities-response
- name: GetOrgRepoArtifactsResponse
  property_count: 9
  slug: dodil-io-get-org-repo-artifacts-response
- name: GetOrgResponse
  property_count: 9
  slug: dodil-io-get-org-response
- name: GetPoolsPoolResponse
  property_count: 15
  slug: dodil-io-get-pools-pool-response
- name: GetV1IgniteAppOrganizationnameAppnameStatsExecutionsResponse
  property_count: 3
  slug: dodil-io-get-v1-ignite-app-organizationname-appname-stats-executions-response
- name: GetV1IgnitePublicCatalogNameResponse
  property_count: 11
  slug: dodil-io-get-v1-ignite-public-catalog-name-response
- name: GetV1ScriptumScriptsNameDraftResponse
  property_count: 7
  slug: dodil-io-get-v1-scriptum-scripts-name-draft-response
- name: GetV1ScriptumScriptsNameResponse
  property_count: 11
  slug: dodil-io-get-v1-scriptum-scripts-name-response
- name: GetV1ScriptumThreadsThreadidResponse
  property_count: 13
  slug: dodil-io-get-v1-scriptum-threads-threadid-response
- name: GetV1ScriptumThreadsThreadidResultResponse
  property_count: 11
  slug: dodil-io-get-v1-scriptum-threads-threadid-result-response
- name: PatchBucketRulesRuleidRequest
  property_count: 13
  slug: dodil-io-patch-bucket-rules-ruleid-request
- name: PatchOrgRepoVisibilityRequest
  property_count: 1
  slug: dodil-io-patch-org-repo-visibility-request
- name: PatchPoolsPoolResponse
  property_count: 14
  slug: dodil-io-patch-pools-pool-response
- name: PatchV1IgniteAppOrganizationnameAppnameConfigRequest
  property_count: 13
  slug: dodil-io-patch-v1-ignite-app-organizationname-appname-config-request
- name: PostAdminBucketsResponse
  property_count: 2
  slug: dodil-io-post-admin-buckets-response
- name: PostAdminTemplatesResponse
  property_count: 1
  slug: dodil-io-post-admin-templates-response
- name: PostApiV1ReposResponse
  property_count: 13
  slug: dodil-io-post-api-v1-repos-response
- name: PostBucketIngestJobsJobidRetryResponse2
  property_count: 17
  slug: dodil-io-post-bucket-ingest-jobs-jobid-retry-response2
- name: PostBucketRulesRequest
  property_count: 14
  slug: dodil-io-post-bucket-rules-request
- name: PostLogoutRequest
  property_count: 1
  slug: dodil-io-post-logout-request
- name: PostPoolsPoolRotateKeysResponse
  property_count: 14
  slug: dodil-io-post-pools-pool-rotate-keys-response
- name: PostPoolsPoolUserStoreMigrateAbortResponse
  property_count: 14
  slug: dodil-io-post-pools-pool-user-store-migrate-abort-response
- name: PostPoolsPoolUserStoreMigrateResponse
  property_count: 15
  slug: dodil-io-post-pools-pool-user-store-migrate-response
- name: PostPoolsPoolUserStoreResponse
  property_count: 14
  slug: dodil-io-post-pools-pool-user-store-response
- name: PostRecoverRequest
  property_count: 1
  slug: dodil-io-post-recover-request
- name: PostResetRequest
  property_count: 2
  slug: dodil-io-post-reset-request
- name: PostSignupRequest
  property_count: 2
  slug: dodil-io-post-signup-request
- name: PostTokenRequest
  property_count: 9
  slug: dodil-io-post-token-request
- name: PostTokenResponse
  property_count: 5
  slug: dodil-io-post-token-response
- name: PostV1DatabasesDbSqlQueryRequest
  property_count: 1
  slug: dodil-io-post-v1-databases-db-sql-query-request
- name: PostV1DatabasesDbSqlQueryResponse
  property_count: 6
  slug: dodil-io-post-v1-databases-db-sql-query-response
- name: PostV1IgniteAppOrganizationnameAppnameInvokeResponse
  property_count: 3
  slug: dodil-io-post-v1-ignite-app-organizationname-appname-invoke-response
- name: PostV1IgniteAppOrganizationnameRequest
  property_count: 17
  slug: dodil-io-post-v1-ignite-app-organizationname-request
- name: PostV1ModelsResponse
  property_count: 2
  slug: dodil-io-post-v1-models-response
- name: PostV1ScriptumThreadsThreadidResultRequest
  property_count: 3
  slug: dodil-io-post-v1-scriptum-threads-threadid-result-request
- name: PostV1ScriptumThreadsThreadidResultResponse
  property_count: 12
  slug: dodil-io-post-v1-scriptum-threads-threadid-result-response
- name: PostV1SqlExecuteRequest
  property_count: 1
  slug: dodil-io-post-v1-sql-execute-request
- name: PostV1SqlExecuteResponse
  property_count: 7
  slug: dodil-io-post-v1-sql-execute-response
- name: PutApiV1ReposRepoidDefaultBranchResponse
  property_count: 13
  slug: dodil-io-put-api-v1-repos-repoid-default-branch-response
- name: PutApiV1ReposRepoidProtectionRequest
  property_count: 7
  slug: dodil-io-put-api-v1-repos-repoid-protection-request
jsonld:
- class_count: 61
  name: Dodil Io Context
  property_count: 90
  slug: dodil-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dodil.io over streamable HTTP requiring OAuth; 30 tools listed.
  name: Dodil MCP server
  slug: io-dodil-dodil
modified: '2026-12-25'
name: Dodil
nav: Providers
network: true
overview: 'Dodil is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Ignite API, Scriptum API, DataK3 API, and 6 more. Tagged areas include Company, Cloud Computing, Serverless, Database, and Vector Search.


  The Dodil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dodil''s developer surface includes CLI, authentication, documentation, pricing, engineering blog, signup flow, support, and 37 more developer resources.'
plans:
- name: Dodil Plans Pricing
  plan_count: 13
  slug: dodil-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Dodil Rate Limits
  slug: dodil-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Dodil API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: dodil-io-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    base: 49.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 60.5
    discoverability: 80.0
    operational_transparency: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dodil Authentication
  slug: dodil-io-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Dodil Domain Security
  slug: dodil-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dodil Vulnerability Disclosure
  slug: dodil-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Dodil Trust Center
  slug: dodil-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: deploy-ignite-app
  slug: dodil-io-deploy-ignite-app
  url: https://artifacts.apis.io/dodil-io/skills/dodil-io-deploy-ignite-app.md
- name: dodil
  slug: dodil-io-dodil
  url: https://artifacts.apis.io/dodil-io/skills/dodil-io-dodil.md
- name: rag-vector-search
  slug: dodil-io-rag-vector-search
  url: https://artifacts.apis.io/dodil-io/skills/dodil-io-rag-vector-search.md
slug: dodil-io
tags:
- Company
- Cloud Computing
- Serverless
- Database
- Vector Search
- Inference
- Workflows
- Version Control
- Container Registry
- Identity
- MCP
website: https://dodil.io/
---
