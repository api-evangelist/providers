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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: JFrog Artifactory Agentic Access
  operation_count: 69
  slug: artifactory-agentic-access
  summary_line: 69 operations · 35 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Execute AQL queries to search for artifacts, builds, and entries
  name: JFrog Artifactory AQL Search API
  phrasing_intents:
  - id: executeAqlQuery
    intent: Run an AQL query over artifacts and builds
    question: How do I find all artifacts matching a file name pattern across repos?
  phrasing_ops: 1
  slug: artifactory-aql-search-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Artifactory-specific Docker API extensions
  name: JFrog Artifactory Extensions API
  phrasing_intents:
  - id: promoteDockerImage
    intent: Promote a Docker image between repos
    question: How do I promote a Docker image from staging to production?
  phrasing_ops: 1
  slug: artifactory-artifactory-extensions-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Deploy, retrieve, copy, move, and delete artifacts
  name: JFrog Artifactory Artifacts & Storage API
  phrasing_intents:
  - id: getStorageInfo
    intent: Get storage info for a file or folder
    question: What size and checksum does a file in my repository have?
  - id: retrieveArtifact
    intent: Download an artifact from a repository
    question: How do I download a binary artifact from a repository?
  - id: deployArtifact
    intent: Deploy an artifact to a repository
    question: How do I upload a new binary to a repository?
  - id: deleteArtifact
    intent: Delete an artifact or folder
    question: How do I remove a file from a repository?
  - id: copyArtifact
    intent: Copy an artifact or folder
    question: How do I copy a file from one repo to another?
  - id: moveArtifact
    intent: Move an artifact or folder
    question: How do I move a file from one repository to another?
  - id: getItemProperties
    intent: Get properties on a file or folder
    question: What properties are set on a file in my repository?
  - id: setItemProperties
    intent: Set properties on a file or folder
    question: How do I tag a file with properties like build number?
  phrasing_ops: 9
  slug: artifactory-artifacts-storage-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: API version check and health
  name: JFrog Artifactory Base API
  phrasing_intents:
  - id: checkApiVersion
    intent: Check the Docker registry API version
    question: Does this registry support the Docker Registry HTTP API V2?
  phrasing_ops: 1
  slug: artifactory-base-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Push and pull image layers (blobs)
  name: JFrog Artifactory Blobs API
  phrasing_intents:
  - id: getBlob
    intent: Download a Docker layer by digest
    question: How do I download a Docker layer from Artifactory by its digest?
  - id: checkBlobExists
    intent: Check whether a Docker layer exists
    question: Does a particular Docker layer digest already exist in the registry?
  - id: deleteBlob
    intent: Delete a Docker layer by digest
    question: How do I remove a Docker layer from the registry by its digest?
  - id: initiateUpload
    intent: Start a Docker layer upload session
    question: How do I start uploading a Docker layer to Artifactory?
  - id: uploadBlobChunk
    intent: Upload a chunk of a Docker layer
    question: How do I upload a chunk of a Docker layer during an upload session?
  - id: completeUpload
    intent: Finish a Docker layer upload session
    question: How do I finalize an in-progress Docker layer upload?
  - id: cancelUpload
    intent: Cancel an in-progress Docker layer upload
    question: How do I cancel a Docker layer upload that is still in progress?
  phrasing_ops: 7
  slug: artifactory-blobs-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Compare build versions
  name: JFrog Artifactory Build Diff API
  phrasing_intents:
  - id: getBuildDiff
    intent: Compare two versions of a build
    question: What changed between two versions of a build?
  phrasing_ops: 1
  slug: artifactory-build-diff-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Publish and retrieve build information
  name: JFrog Artifactory Build Info API
  phrasing_intents:
  - id: publishBuildInfo
    intent: Publish a build's info to Artifactory
    question: How does a CI/CD tool record the artifacts and dependencies a build produced?
  - id: getBuildRuns
    intent: List all runs of a build
    question: Which build runs exist for a given build name?
  - id: getBuildInfo
    intent: Get a build's modules, artifacts and dependencies
    question: What modules and artifacts did a specific build produce?
  phrasing_ops: 3
  slug: artifactory-build-info-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: List, delete, and manage builds
  name: JFrog Artifactory Build Management API
  phrasing_intents:
  - id: deleteBuild
    intent: Delete a build and its runs
    question: How do I delete a build and all its runs?
  - id: renameBuild
    intent: Rename a build
    question: How do I rename an existing build to a new name?
  - id: setBuildRetention
    intent: Set retention for a build
    question: How do I keep only the most recent builds of a given name?
  - id: getBuildRetention
    intent: Get a build's retention configuration
    question: What retention policy is set for a particular build?
  phrasing_ops: 4
  slug: artifactory-build-management-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Promote builds between repositories
  name: JFrog Artifactory Build Promotion API
  phrasing_intents:
  - id: promoteBuild
    intent: Promote a build to production
    question: How do I promote a staging build to production?
  phrasing_ops: 1
  slug: artifactory-build-promotion-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: List available repositories
  name: JFrog Artifactory Catalog API
  phrasing_intents:
  - id: listRepositories
    intent: List repositories in the Docker registry
    question: Which repositories exist in my Docker registry?
  phrasing_ops: 1
  slug: artifactory-catalog-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Push and pull image manifests
  name: JFrog Artifactory Manifests API
  phrasing_intents:
  - id: getManifest
    intent: Get a Docker image manifest
    question: How do I fetch the manifest of a Docker image by tag?
  - id: putManifest
    intent: Push a Docker image manifest
    question: How do I push a manifest for a Docker image I already uploaded layers for?
  - id: deleteManifest
    intent: Delete a Docker image manifest by digest
    question: Can I delete an image manifest using its digest?
  phrasing_ops: 3
  slug: artifactory-manifests-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Repository replication configuration and management
  name: JFrog Artifactory Replication API
  phrasing_intents:
  - id: getReplicationConfig
    intent: Get a repository's replication config
    question: What replication settings are configured for a repository?
  - id: createOrReplaceReplication
    intent: Create or replace a repository's replication
    question: How do I replicate a local repository to a remote URL?
  - id: deleteReplication
    intent: Delete a repository's replication config
    question: How do I stop replicating a repository?
  phrasing_ops: 3
  slug: artifactory-replication-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Create, read, update, and delete repositories
  name: JFrog Artifactory Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List all repositories
    question: Which repositories are configured in my Artifactory instance?
  - id: getRepository
    intent: Get a repository's configuration
    question: What type and layout does a particular repository have?
  - id: createOrReplaceRepository
    intent: Create or replace a repository
    question: How do I create a new repository or overwrite an existing one?
  - id: updateRepository
    intent: Update an existing repository
    question: How do I change the settings of a repository I already have?
  - id: deleteRepository
    intent: Delete a repository
    question: How do I remove a repository I no longer use?
  phrasing_ops: 5
  slug: artifactory-repositories-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Search for artifacts using various criteria
  name: JFrog Artifactory Search API
  phrasing_intents:
  - id: searchArtifactByName
    intent: Search artifacts by name
    question: How do I find a Maven artifact by its name?
  - id: searchByGAVC
    intent: Search Maven artifacts by coordinates
    question: How do I find a Maven artifact using groupId, artifactId and version?
  - id: searchByChecksum
    intent: Search artifacts by checksum
    question: How do I find an artifact from its SHA-256 checksum?
  - id: searchByProperty
    intent: Search artifacts by property
    question: How do I find artifacts tagged with a specific property?
  - id: searchByDate
    intent: Search artifacts by creation or modification date
    question: How do I find artifacts modified between two dates?
  - id: searchByCreationDate
    intent: Search artifacts by creation date
    question: How do I find artifacts created in a specific date range?
  phrasing_ops: 6
  slug: artifactory-search-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: Users, groups, permissions, and tokens
  name: JFrog Artifactory Security API
  phrasing_intents:
  - id: listUsers
    intent: List all users in Artifactory
    question: Which users exist in my Artifactory instance?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user account?
  - id: createOrReplaceUser
    intent: Create or replace a user
    question: How do I add a new user to Artifactory?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user account?
  - id: listGroups
    intent: List all groups
    question: What groups are defined in Artifactory?
  - id: getGroup
    intent: Get a security group's details
    question: What members and permissions does a particular user group have?
  - id: createOrReplaceGroup
    intent: Create or replace a group
    question: How do I add a new group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I remove a group?
  phrasing_ops: 16
  slug: artifactory-security-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: System health, version, and configuration management
  name: JFrog Artifactory System & Configuration API
  phrasing_intents:
  - id: systemPing
    intent: Check Artifactory system health
    question: Is Artifactory up and responding right now?
  - id: getSystemVersion
    intent: Get Artifactory version and addons
    question: Which version of Artifactory am I running?
  - id: getSystemConfiguration
    intent: Get the global system configuration
    question: Where can I see the full artifactory.config.xml?
  - id: updateSystemConfiguration
    intent: Patch the system configuration
    question: How do I change a global setting without replacing the whole config?
  - id: getLicenseInfo
    intent: Get the Artifactory license
    question: When does my Artifactory license expire?
  - id: getStorageSummary
    intent: Summarize storage usage across repos
    question: How much storage is Artifactory using across all repositories?
  phrasing_ops: 6
  slug: artifactory-system-configuration-api
- baseURL: https://artifactory.example.com/artifactory/api
  baseurl_source: declared
  description: The Tags API from JFrog Artifactory — 1 operation(s) for tags.
  name: JFrog Artifactory Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags for a Docker image
    question: What tags exist for my Docker image?
  phrasing_ops: 1
  slug: artifactory-tags-api
arazzos:
- description: Run an AQL query to find an artifact, then delete the first match if any.
  name: Artifactory AQL Find and Delete Artifact
  slug: artifactory-aql-find-and-delete-artifact-workflow
- description: Find an artifact by its SHA-256 checksum, then read its storage info.
  name: Artifactory Checksum Search and Retrieve
  slug: artifactory-checksum-search-retrieve-workflow
- description: Confirm a build exists, then diff it against a previous build number.
  name: Artifactory Compare Build Versions
  slug: artifactory-compare-build-versions-workflow
- description: Create a local repository then set up scheduled push replication for it.
  name: Artifactory Configure Repository Replication
  slug: artifactory-configure-repository-replication-workflow
- description: Create a group, then mint an access token scoped to that group for a user.
  name: Artifactory Create Group-Scoped Access Token
  slug: artifactory-create-group-scoped-access-token-workflow
- description: Create a group, create a user in that group, then read the user back to verify.
  name: Artifactory Create User and Verify Membership
  slug: artifactory-create-user-verify-membership-workflow
- description: Read a repository's config, confirm it exists, then delete it.
  name: Artifactory Decommission Repository
  slug: artifactory-decommission-repository-workflow
- description: Deploy an artifact, attach metadata properties to it, then find it by property.
  name: Artifactory Deploy, Tag, and Search Artifact
  slug: artifactory-deploy-tag-search-artifact-workflow
- description: Find a Maven artifact by GAVC coordinates, then set properties on it.
  name: Artifactory GAVC Search and Tag
  slug: artifactory-gavc-search-tag-workflow
- description: List an image's tags, then fetch the manifest for the first tag found.
  name: Artifactory Inspect Docker Image Manifest
  slug: artifactory-inspect-docker-image-manifest-workflow
- description: Move an artifact to a new repository path and verify the destination.
  name: Artifactory Move Artifact and Clean Up
  slug: artifactory-move-artifact-cleanup-workflow
- description: Create a user, create a group, and grant the group repository permissions.
  name: Artifactory Onboard User with Group and Permission
  slug: artifactory-onboard-user-group-permission-workflow
- description: Copy an artifact from a staging repository to a release repository and verify it.
  name: Artifactory Promote Artifact Across Repositories
  slug: artifactory-promote-artifact-across-repositories-workflow
- description: Promote a Docker image to a target repository, then list its tags to verify.
  name: Artifactory Promote Docker Image
  slug: artifactory-promote-docker-image-workflow
- description: Create a local repository, deploy an artifact into it, and verify the deployment.
  name: Artifactory Provision Repository and Deploy Artifact
  slug: artifactory-provision-repository-deploy-artifact-workflow
- description: Publish build info, list the build runs, then apply a retention policy.
  name: Artifactory Publish Build and Set Retention
  slug: artifactory-publish-build-set-retention-workflow
- description: Publish build info to Artifactory and promote the build to a release repository.
  name: Artifactory Publish and Promote Build
  slug: artifactory-publish-promote-build-workflow
- description: Confirm a build exists, rename it, then read the runs under its new name.
  name: Artifactory Rename Build and Verify
  slug: artifactory-rename-build-verify-workflow
artifact_total: 94
collections:
- collection_type: postman
  name: JFrog Artifactory Query Language (AQL) API
  slug: postman-artifactory-aql-api
- collection_type: postman
  name: JFrog Artifactory Docker Registry API
  slug: postman-artifactory-docker-registry-api
- collection_type: postman
  name: JFrog Artifactory REST API
  slug: postman-artifactory-rest-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) API
  slug: open-artifactory-aql-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search API
  slug: open-artifactory-aql-search-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Artifactory Extensions API
  slug: open-artifactory-artifactory-extensions-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Artifacts & Storage API
  slug: open-artifactory-artifacts-storage-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Base API
  slug: open-artifactory-base-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Blobs API
  slug: open-artifactory-blobs-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Build Diff API
  slug: open-artifactory-build-diff-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Build Info API
  slug: open-artifactory-build-info-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Build Management API
  slug: open-artifactory-build-management-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Build Promotion API
  slug: open-artifactory-build-promotion-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Catalog API
  slug: open-artifactory-catalog-api
- collection_type: open
  name: JFrog Artifactory Docker Registry API
  slug: open-artifactory-docker-registry-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Manifests API
  slug: open-artifactory-manifests-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Replication API
  slug: open-artifactory-replication-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Repositories API
  slug: open-artifactory-repositories-api
- collection_type: open
  name: JFrog Artifactory REST API
  slug: open-artifactory-rest-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search API
  slug: open-artifactory-search-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Security API
  slug: open-artifactory-security-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search System & Configuration API
  slug: open-artifactory-system-configuration-api
- collection_type: open
  name: JFrog Artifactory Query Language (AQL) AQL Search Tags API
  slug: open-artifactory-tags-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jfrog.com/terms-of-use/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jfrog.com/setup/llms.txt
- group: design
  href: https://artifacts.apis.io/artifactory/rules/artifactory-rules.yml
  title: ''
  type: Spectral
  url: rules/artifactory-rules.yml
- group: design
  href: https://artifacts.apis.io/artifactory/rules/artifactory-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/artifactory-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/artifactory/json-ld/artifactory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/artifactory-context.jsonld
- group: design
  href: https://artifacts.apis.io/artifactory/vocabulary/artifactory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/artifactory-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/artifactory/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/artifactory/conventions/artifactory-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/artifactory-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://jfrog.com/trust/
- group: auth
  href: https://artifacts.apis.io/artifactory/security/artifactory-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/artifactory-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.jfrog.com/releases/docs/artifactory-release-notes
- group: other
  href: https://artifacts.apis.io/artifactory/hosts/artifactory-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/artifactory-hosts.yml
- group: build
  href: https://artifacts.apis.io/artifactory/integrations/artifactory-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/artifactory-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/artifactory/vendors/artifactory-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/artifactory-vendors.yml
- group: build
  href: https://artifacts.apis.io/artifactory/packages/artifactory-packages.yml
  title: ''
  type: SDKs
  url: packages/artifactory-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://jfrog.com/about/press/
- group: other
  title: ''
  type: Leadership
  url: https://jfrog.com/about/management/
- group: commercial
  href: https://artifacts.apis.io/artifactory/finops/artifactory-finops.yml
  title: ''
  type: FinOps
  url: finops/artifactory-finops.yml
- group: operate
  href: https://artifacts.apis.io/artifactory/rate-limits/artifactory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artifactory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/artifactory/plans/artifactory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/artifactory-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.jfrog.com/
- group: other
  href: https://artifacts.apis.io/artifactory/capabilities/artifactory-capability-edges.yml
  title: JFrog Artifactory Business Capability Map
  type: X-CapabilityMap
  url: capabilities/artifactory-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/artifactory/agentic-access/artifactory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/artifactory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/artifactory/security/artifactory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/artifactory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/artifactory/security/artifactory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artifactory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/artifactory/authentication/artifactory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artifactory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/artifactory/security/artifactory-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/artifactory-trust-center.yml
- group: build
  href: https://artifacts.apis.io/artifactory/packages/artifactory-packages.yml
  title: ''
  type: Packages
  url: packages/artifactory-packages.yml
- group: agent
  href: https://artifacts.apis.io/artifactory/mcp/artifactory-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artifactory-mcp.yml
- group: agent
  href: https://artifacts.apis.io/artifactory/llms/artifactory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artifactory-llms.txt
- group: agent
  href: https://artifacts.apis.io/artifactory/well-known/artifactory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artifactory-well-known.yml
- group: auth
  href: https://artifacts.apis.io/artifactory/well-known/artifactory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/artifactory-security.txt
- group: design
  href: https://artifacts.apis.io/artifactory/conformance/artifactory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artifactory-conformance.yml
- group: design
  href: https://artifacts.apis.io/artifactory/errors/artifactory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artifactory-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artifactory/lifecycle/artifactory-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artifactory-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artifactory/conventions/artifactory-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artifactory-conventions.yml
- group: operate
  href: https://artifacts.apis.io/artifactory/changelog/artifactory-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/artifactory-changelog.yml
- group: build
  href: https://artifacts.apis.io/artifactory/cli/artifactory-cli.yml
  title: ''
  type: CLI
  url: cli/artifactory-cli.yml
- group: design
  href: https://artifacts.apis.io/artifactory/data-model/artifactory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artifactory-data-model.yml
- group: other
  href: https://artifacts.apis.io/artifactory/overlays/artifactory-rest-api-overlay.yaml
  title: Artifactory REST API enhancements
  type: Overlay
  url: overlays/artifactory-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/artifactory/overlays/artifactory-aql-api-overlay.yaml
  title: Artifactory AQL API enhancements
  type: Overlay
  url: overlays/artifactory-aql-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/artifactory/overlays/artifactory-docker-registry-api-overlay.yaml
  title: Artifactory Docker Registry API enhancements
  type: Overlay
  url: overlays/artifactory-docker-registry-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/artifactory/overlays/artifactory-build-integration-api-overlay.yaml
  title: Artifactory Build Integration API enhancements
  type: Overlay
  url: overlays/artifactory-build-integration-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/jfrog-artifactory/overview
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-aql-find-and-delete-artifact-workflow.yml
  title: Artifactory AQL Find and Delete Artifact
  type: Arazzo
  url: arazzo/artifactory-aql-find-and-delete-artifact-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-checksum-search-retrieve-workflow.yml
  title: Artifactory Checksum Search and Retrieve
  type: Arazzo
  url: arazzo/artifactory-checksum-search-retrieve-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-compare-build-versions-workflow.yml
  title: Artifactory Compare Build Versions
  type: Arazzo
  url: arazzo/artifactory-compare-build-versions-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-configure-repository-replication-workflow.yml
  title: Artifactory Configure Repository Replication
  type: Arazzo
  url: arazzo/artifactory-configure-repository-replication-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-create-group-scoped-access-token-workflow.yml
  title: Artifactory Create Group-Scoped Access Token
  type: Arazzo
  url: arazzo/artifactory-create-group-scoped-access-token-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-create-user-verify-membership-workflow.yml
  title: Artifactory Create User and Verify Membership
  type: Arazzo
  url: arazzo/artifactory-create-user-verify-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-decommission-repository-workflow.yml
  title: Artifactory Decommission Repository
  type: Arazzo
  url: arazzo/artifactory-decommission-repository-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-deploy-tag-search-artifact-workflow.yml
  title: Artifactory Deploy, Tag, and Search Artifact
  type: Arazzo
  url: arazzo/artifactory-deploy-tag-search-artifact-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-gavc-search-tag-workflow.yml
  title: Artifactory GAVC Search and Tag
  type: Arazzo
  url: arazzo/artifactory-gavc-search-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-inspect-docker-image-manifest-workflow.yml
  title: Artifactory Inspect Docker Image Manifest
  type: Arazzo
  url: arazzo/artifactory-inspect-docker-image-manifest-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-move-artifact-cleanup-workflow.yml
  title: Artifactory Move Artifact and Clean Up
  type: Arazzo
  url: arazzo/artifactory-move-artifact-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-onboard-user-group-permission-workflow.yml
  title: Artifactory Onboard User with Group and Permission
  type: Arazzo
  url: arazzo/artifactory-onboard-user-group-permission-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-promote-artifact-across-repositories-workflow.yml
  title: Artifactory Promote Artifact Across Repositories
  type: Arazzo
  url: arazzo/artifactory-promote-artifact-across-repositories-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-promote-docker-image-workflow.yml
  title: Artifactory Promote Docker Image
  type: Arazzo
  url: arazzo/artifactory-promote-docker-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-provision-repository-deploy-artifact-workflow.yml
  title: Artifactory Provision Repository and Deploy Artifact
  type: Arazzo
  url: arazzo/artifactory-provision-repository-deploy-artifact-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-publish-build-set-retention-workflow.yml
  title: Artifactory Publish Build and Set Retention
  type: Arazzo
  url: arazzo/artifactory-publish-build-set-retention-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-publish-promote-build-workflow.yml
  title: Artifactory Publish and Promote Build
  type: Arazzo
  url: arazzo/artifactory-publish-promote-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/artifactory/arazzo/artifactory-rename-build-verify-workflow.yml
  title: Artifactory Rename Build and Verify
  type: Arazzo
  url: arazzo/artifactory-rename-build-verify-workflow.yml
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://jfrog.com/privacy-policy/
- group: operate
  title: Status Page
  type: StatusPage
  url: https://status.jfrog.com/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://jfrog.com/pricing/
- group: company
  title: Blog
  type: Blog
  url: https://jfrog.com/blog/
- group: build
  title: JFrog GitHub
  type: GitHubOrganization
  url: https://github.com/jfrog
- group: other
  title: JFrog on X
  type: X
  url: https://twitter.com/jfrog
- group: operate
  title: Support
  type: Support
  url: https://jfrog.com/support/
- group: docs
  title: Documentation
  type: Documentation
  url: https://jfrog.com/help/
- group: start
  title: Sign Up Free
  type: Signup
  url: https://jfrog.com/start-free/
- group: start
  title: Login
  type: Login
  url: https://my.jfrog.com/login/
- group: other
  title: JFrog Community
  type: Resources
  url: https://community.jfrog.com/
- group: build
  title: JFrog CLI
  type: CLI
  url: https://jfrog.com/help/r/jfrog-cli/jfrog-cli
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://jfrog.com/help/r/jfrog-release-information/jfrog-release-notes
- group: build
  title: ''
  type: Integrations
  url: https://jfrog.com/integrations/
- group: other
  href: https://artifacts.apis.io/artifactory/privacy/artifactory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artifactory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artifactory/compliance/artifactory-compliance.yml
  title: ''
  type: Attestations
  url: compliance/artifactory-compliance.yml
created: '2024-01-15'
description: JFrog Artifactory is a universal artifact repository manager supporting all major package formats and build tools including Maven, Gradle, npm, NuGet, PyPI, Docker, Helm, RubyGems, CocoaPods, and more. As the central hub of the JFrog Platform, Artifactory stores, manages, and distributes binary artifacts across the entire software development lifecycle. It integrates with CI/CD pipelines through native plugins for Jenkins, GitHub Actions, CircleCI, and other tools. Artifactory provides comprehensive REST APIs for managing repositories, artifacts, builds, security, and system configuration programmatically.
features:
- description: Single repository manager supporting 30+ package formats including Maven, npm, NuGet, PyPI, Docker, Helm, Conda, Conan, and more.
  name: Universal Package Management
- description: Rich metadata tagging and AQL query language for finding artifacts based on properties, statistics, dates, and custom attributes.
  name: Artifact Metadata and Search
- description: Native CI/CD integration publishing build information to track which artifacts were produced by which build, enabling full artifact traceability.
  name: Build Integration
- description: Fine-grained permission targets, LDAP/SAML/SSO integration, API key management, and access tokens for secure artifact access control.
  name: Security and Permissions
- description: Push and pull replication across multiple Artifactory instances for geo-distributed teams and disaster recovery.
  name: Replication
- description: Full Docker Registry v2 API compliance for pushing, pulling, and managing Docker images with automated vulnerability scanning.
  name: Docker Registry
finops:
- has_sources: true
  method: derived
  name: JFrog Artifactory Finops
  primary_unit: subscription
  service_category: ''
  slug: artifactory-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/artifactory.png
integrations:
- description: Official Jenkins Artifactory Plugin for publishing artifacts and build information from Jenkins pipelines.
  name: Jenkins
- description: JFrog GitHub Actions for integrating Artifactory into GitHub CI/CD workflows.
  name: GitHub Actions
- description: Deep integration with JFrog Xray for continuous security and compliance scanning of artifacts and dependencies.
  name: JFrog Xray
- description: Native integration with JFrog Pipelines for end-to-end CI/CD orchestration using Artifactory as the artifact store.
  name: JFrog Pipelines
json_schemas:
- name: Artifactory Build Info
  property_count: 18
  slug: artifactory-build-info
- name: Artifactory File Info
  property_count: 14
  slug: artifactory-file-info
- name: Artifactory Permission Target
  property_count: 3
  slug: artifactory-permission-target
- name: Artifactory Repository Configuration
  property_count: 31
  slug: artifactory-repository-configuration
jsonld:
- class_count: 38
  name: Artifactory Context
  property_count: 135
  slug: artifactory-context
layout: provider
mcp_servers:
- description: JFrog operates an official, remotely-hosted MCP server for the JFrog Platform (which Artifactory anchors). It is reached at https://<JFROG_PLATFORM_URL>/mcp and authenticated with OAuth, so no API-key
  name: JFrog Artifactory MCP Server
  slug: jfrog
modified: '2026-09-16'
name: JFrog Artifactory
nav: Providers
network: true
overview: 'JFrog Artifactory publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including AQL Search API, Extensions API, Artifacts & Storage API, and 14 more. Tagged areas include Artifacts, DevOps, CI/CD, Docker Registry, and Maven.


  The JFrog Artifactory catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  JFrog Artifactory''s developer surface includes getting-started guide, authentication, changelog, CLI, pricing, engineering blog, support, and 71 more developer resources.'
plans:
- name: JFrog Artifactory Plans Pricing
  plan_count: 3
  slug: artifactory-plans-pricing
- name: JFrog Artifactory Price Estimates
  plan_count: 0
  slug: artifactory-price-estimates
random_paper: 32
rate_limits:
- limit_count: 4
  name: JFrog Artifactory Rate Limits
  slug: artifactory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: JFrog Artifactory — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: artifactory-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: JFrog Artifactory API Rules
  rule_count: 72
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 12
  slug: artifactory-rules
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.74
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.3
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 47.1
    discoverability: 83.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/artifactory/artifactory-2026-06-20T172451.png
security:
- kind: authentication
  name: JFrog Artifactory Authentication
  slug: artifactory-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: JFrog Artifactory Domain Security
  slug: artifactory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JFrog Artifactory Vulnerability Disclosure
  slug: artifactory-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: JFrog Artifactory Trust Center
  slug: artifactory-trust-center
  summary_line: HIPAA, FedRAMP
skill_count: 5
skills:
- name: artifactory-build-retention-management
  slug: artifactory-build-retention-management
  url: https://artifacts.apis.io/artifactory/skills/artifactory-build-retention-management.md
- name: artifactory-create-user
  slug: artifactory-create-user
  url: https://artifacts.apis.io/artifactory/skills/artifactory-create-user.md
- name: artifactory-deploy-and-retrieve-artifact
  slug: artifactory-deploy-and-retrieve-artifact
  url: https://artifacts.apis.io/artifactory/skills/artifactory-deploy-and-retrieve-artifact.md
- name: artifactory-repo-management
  slug: artifactory-repo-management
  url: https://artifacts.apis.io/artifactory/skills/artifactory-repo-management.md
- name: artifactory-upload-blob
  slug: artifactory-upload-blob
  url: https://artifacts.apis.io/artifactory/skills/artifactory-upload-blob.md
slug: artifactory
tags:
- Artifacts
- DevOps
- CI/CD
- Docker Registry
- Maven
- Package Management
- Repository
use_cases:
- description: Development teams integrate Artifactory with Jenkins, GitHub Actions, and other CI/CD tools to store, version, and distribute build artifacts.
  name: CI/CD Pipeline Integration
- description: Platform engineering teams use Artifactory as an enterprise Docker registry with security scanning, access controls, and promotion workflows.
  name: Container Registry
- description: Organizations proxy public package registries (npm, PyPI, Maven Central) through Artifactory to cache dependencies, apply security policies, and ensure build reproducibility.
  name: Dependency Proxy
- description: Release engineers promote artifacts through staging environments using build promotion, managing the lifecycle from snapshot to release.
  name: Release Management
website: https://www.jfrog.com/
---
