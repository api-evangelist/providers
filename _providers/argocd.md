---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Argo CD Agentic Access
  operation_count: 106
  slug: argocd-agentic-access
  summary_line: 106 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Argo CD ApplicationSets API (/api/v1/applicationsets) manages ApplicationSet resources — templated app generators (List, Cluster, Git, Matrix, Merge, Pull Request, SCM Provider) used to programmat
  name: Argo CD ApplicationSets API
  slug: argocd-applicationsets-api
- description: The Argo CD Projects API (/api/v1/projects) manages AppProject resources — multi-tenant boundaries that restrict the source repos, destination clusters/namespaces, and resource kinds available to a gr
  name: Argo CD Projects API
  slug: argocd-projects-api
- description: The Argo CD Clusters API (/api/v1/clusters) registers, updates, lists, and removes target Kubernetes clusters that Argo CD deploys into, including cluster credentials, sharding hints, and namespace sc
  name: Argo CD Clusters API
  slug: argocd-clusters-api
- description: The Argo CD Repositories API (/api/v1/repositories and /api/v1/repocreds) manages Git, Helm chart, and OCI-registry source repositories with credentials, certificates, and per-repo settings used by th
  name: Argo CD Repositories API
  slug: argocd-repositories-api
- description: The Argo CD Accounts API (/api/v1/account) manages local accounts and their API tokens (capability for service accounts), including password rotation and token issuance/revocation.
  name: Argo CD Accounts API
  slug: argocd-accounts-api
- description: The Argo CD Sessions API (/api/v1/session) issues bearer tokens for username/password and OIDC-authenticated sessions used by all other API endpoints.
  name: Argo CD Sessions API
  slug: argocd-sessions-api
- description: The Argo CD Settings API (/api/v1/settings) returns the active server configuration — UI banner, OIDC config, Helm/Kustomize plugin defaults, resource exclusions, application instance label key, and s
  name: Argo CD Settings API
  slug: argocd-settings-api
- description: The Argo CD Certificates API (/api/v1/certificates) manages TLS certificates and SSH known_hosts entries used to securely connect to private Git, Helm, and OCI repositories.
  name: Argo CD Certificates API
  slug: argocd-certificates-api
- description: The Argo CD GPG Keys API (/api/v1/gpgkeys) registers and removes GPG public keys used to verify signed commits before they are deployed.
  name: Argo CD GPG Keys API
  slug: argocd-gpgkeys-api
- description: The Argo CD Notifications subsystem delivers app lifecycle events (sync, health, deploy) to webhooks, Slack, MS Teams, email, GitHub commit status, and other channels via templated triggers.
  name: Argo CD Notifications API
  slug: argocd-notifications-api
- description: The Argo CD Version API (/api/version) returns the running argocd-server build version, Kustomize/Helm/Jsonnet versions, and Kubernetes server version.
  name: Argo CD Version API
  slug: argocd-version-api
- description: 'Argo CD defines an Application Custom Resource Definition (argoproj.io/v1alpha1, kind=Application) describing a desired sync of a single source (Git/Helm/OCI) to a destination cluster/namespace, with '
  name: Argo CD Application CRD
  slug: argocd-application-crd
- description: Argo CD defines an ApplicationSet Custom Resource Definition (argoproj.io/v1alpha1, kind=ApplicationSet) which templatizes Application creation across many targets via pluggable generators.
  name: Argo CD ApplicationSet CRD
  slug: argocd-applicationset-crd
- description: Argo CD defines an AppProject Custom Resource Definition (argoproj.io/v1alpha1, kind=AppProject) which scopes which sources, destinations, and resource kinds Applications inside the project may use, p
  name: Argo CD AppProject CRD
  slug: argocd-appproject-crd
- description: The AccountService API from Argo CD — 6 operation(s) for accountservice.
  name: Argo CD AccountService API
  phrasing_intents:
  - id: AccountService_ListAccounts
    intent: List accounts
    question: Which accounts exist in Argo CD?
  - id: AccountService_CanI
    intent: Check if I can perform an action
    question: Can my current account create a cluster?
  - id: AccountService_UpdatePassword
    intent: Change an account's password
    question: How do I change my own password?
  - id: AccountService_GetAccount
    intent: Get an account
    question: What are the details of a specific account?
  - id: AccountService_CreateToken
    intent: Create a token for an account
    question: How do I generate a new token for an account?
  - id: AccountService_DeleteToken
    intent: Delete a token from an account
    question: How do I revoke a token from an account?
  phrasing_ops: 6
  slug: argocd-accountservice-api
- description: The ApplicationService API from Argo CD — 26 operation(s) for applicationservice.
  name: Argo CD ApplicationService API
  phrasing_intents:
  - id: ApplicationService_List
    intent: List applications
    question: Which Argo CD applications exist across my projects?
  - id: ApplicationService_Create
    intent: Create an application
    question: How do I create a new application from a Git repository definition?
  - id: ApplicationService_GetManifestsWithFiles
    intent: Get manifests using file content
    question: Can I get the rendered manifests for an application using the files I supply?
  - id: ApplicationService_ServerSideDiff
    intent: Diff an application's live state
    question: How do I see what an application would change if I applied it without touching the cluster?
  - id: ApplicationService_Update
    intent: Update an application's spec
    question: How do I change the spec of an Argo CD application?
  - id: ApplicationService_ManagedResources
    intent: List resources managed by an application
    question: Which Kubernetes resources does an application manage?
  - id: ApplicationService_ResourceTree
    intent: Get the resource tree of an application
    question: What is the hierarchical tree of resources an application manages?
  - id: ApplicationService_Get
    intent: Get an application
    question: What are the spec and status of a particular application?
  phrasing_ops: 32
  slug: argocd-applicationservice-api
- description: The ApplicationSetService API from Argo CD — 6 operation(s) for applicationsetservice.
  name: Argo CD ApplicationSetService API
  phrasing_intents:
  - id: ApplicationSetService_List
    intent: List application sets
    question: Which application sets exist in my Argo CD project?
  - id: ApplicationSetService_Create
    intent: Create an application set
    question: How do I define a template for Argo Rollouts across my clusters?
  - id: ApplicationSetService_Generate
    intent: Preview the applications an application set would generate
    question: What applications would an application set create before I save it?
  - id: ApplicationSetService_Get
    intent: Get an application set
    question: What spec does a particular application set have?
  - id: ApplicationSetService_Delete
    intent: Delete an application set
    question: How do I remove an application set I no longer use?
  - id: ApplicationSetService_ListResourceEvents
    intent: List events for an application set
    question: What events have been recorded for an application set?
  - id: ApplicationSetService_ResourceTree
    intent: Get the resource tree of an application set
    question: What resources would an application set generate?
  - id: ApplicationSetService_Watch
    intent: Watch application sets
    question: Can I watch application sets for changes?
  phrasing_ops: 8
  slug: argocd-applicationsetservice-api
- description: The CertificateService API from Argo CD — 1 operation(s) for certificateservice.
  name: Argo CD CertificateService API
  phrasing_intents:
  - id: CertificateService_ListCertificates
    intent: List repository certificates
    question: Which SSH and HTTPS certificates are stored for my repositories?
  - id: CertificateService_CreateCertificate
    intent: Create repository certificates
    question: How do I add a new SSH or HTTPS certificate for a repository host?
  - id: CertificateService_DeleteCertificate
    intent: Delete repository certificates
    question: How do I remove certificates for a host pattern?
  phrasing_ops: 3
  slug: argocd-certificateservice-api
- description: The ClusterService API from Argo CD — 4 operation(s) for clusterservice.
  name: Argo CD ClusterService API
  phrasing_intents:
  - id: ClusterService_List
    intent: List clusters
    question: Which clusters are registered in Argo CD?
  - id: ClusterService_Create
    intent: Register a cluster
    question: How do I add a new Kubernetes cluster to Argo CD?
  - id: ClusterService_Get
    intent: Get a cluster
    question: What are the details of one registered cluster?
  - id: ClusterService_Update
    intent: Update a cluster
    question: How do I change the labels on an existing cluster?
  - id: ClusterService_Delete
    intent: Delete a cluster
    question: How do I remove a cluster from Argo CD?
  - id: ClusterService_InvalidateCache
    intent: Invalidate a cluster's cache
    question: How do I force Argo CD to refresh its cached view of a cluster?
  - id: ClusterService_RotateAuth
    intent: Rotate a cluster's bearer token
    question: How do I rotate the bearer token a cluster uses to connect?
  phrasing_ops: 7
  slug: argocd-clusterservice-api
- description: The GPGKeyService API from Argo CD — 2 operation(s) for gpgkeyservice.
  name: Argo CD GPGKeyService API
  phrasing_intents:
  - id: GPGKeyService_List
    intent: List GPG public keys
    question: Which GPG public keys are configured on the server?
  - id: GPGKeyService_Create
    intent: Add GPG public keys to the server
    question: How do I add a new GPG public key to the server?
  - id: GPGKeyService_Delete
    intent: Remove a GPG public key
    question: How do I remove a GPG public key from the server?
  - id: GPGKeyService_Get
    intent: Get a GPG public key
    question: What trust level and owner does a GPG key have?
  phrasing_ops: 4
  slug: argocd-gpgkeyservice-api
- description: The ProjectService API from Argo CD — 10 operation(s) for projectservice.
  name: Argo CD ProjectService API
  phrasing_intents:
  - id: ProjectService_List
    intent: List Argo CD projects
    question: Which Argo CD projects exist?
  - id: ProjectService_Create
    intent: Create an Argo CD project
    question: How do I create a new project in Argo CD?
  - id: ProjectService_Get
    intent: Get an Argo CD project
    question: What are the settings of a specific Argo CD project?
  - id: ProjectService_Delete
    intent: Delete an Argo CD project
    question: How do I delete a project from Argo CD?
  - id: ProjectService_GetDetailedProject
    intent: Get a detailed view of a project
    question: How do I see a project's global projects and other details?
  - id: ProjectService_ListEvents
    intent: List events for a project
    question: What events have happened on a project?
  - id: ProjectService_GetGlobalProjects
    intent: Get a virtual global project
    question: How do I fetch a virtual global project by name?
  - id: ProjectService_ListLinks
    intent: List deep links for a project
    question: What deep links are available for a project?
  phrasing_ops: 12
  slug: argocd-projectservice-api
- description: The RepoCredsService API from Argo CD — 6 operation(s) for repocredsservice.
  name: Argo CD RepoCredsService API
  phrasing_intents:
  - id: RepoCredsService_ListRepositoryCredentials
    intent: List repository credentials
    question: Which repositories have credentials configured for them?
  - id: RepoCredsService_CreateRepositoryCredentials
    intent: Create a repository credential set
    question: How do I add credentials for a Git repository?
  - id: RepoCredsService_UpdateRepositoryCredentials
    intent: Update a repository credential set
    question: How do I rotate the password on an existing repository credential?
  - id: RepoCredsService_DeleteRepositoryCredentials
    intent: Delete a repository credential set
    question: How do I remove credentials for a repository?
  - id: RepoCredsService_ListWriteRepositoryCredentials
    intent: List write repository credentials
    question: Which repositories have write credentials configured?
  - id: RepoCredsService_CreateWriteRepositoryCredentials
    intent: Create a write repository credential set
    question: How do I create a credential set for pushing to a repository?
  - id: RepoCredsService_UpdateWriteRepositoryCredentials
    intent: Update a write repository credential set
    question: How do I change the write credentials for a repository?
  - id: RepoCredsService_DeleteWriteRepositoryCredentials
    intent: Delete a write credential set
    question: How do I remove a credential set used for writing to a Git repository?
  phrasing_ops: 8
  slug: argocd-repocredsservice-api
- description: The RepositoryService API from Argo CD — 13 operation(s) for repositoryservice.
  name: Argo CD RepositoryService API
  phrasing_intents:
  - id: RepositoryService_ListRepositories
    intent: List configured repositories
    question: Which repositories are configured in Argo CD?
  - id: RepositoryService_CreateRepository
    intent: Add a repository configuration
    question: How do I add a Git repository so Argo CD can sync from it?
  - id: RepositoryService_UpdateRepository
    intent: Update a repository configuration
    question: How do I change the credentials on a repository I already configured?
  - id: RepositoryService_Get
    intent: Get a repository configuration
    question: What credentials are stored for a particular repository?
  - id: RepositoryService_DeleteRepository
    intent: Delete a write repository
    question: How do I remove a write repository config from Argo CD?
  - id: RepositoryService_ListApps
    intent: List applications in a repository
    question: Which applications are in a given repository?
  - id: RepositoryService_GetHelmCharts
    intent: List Helm charts in a repository
    question: What Helm charts are available in a Helm repository?
  - id: RepositoryService_ListOCITags
    intent: List OCI image tags in a repository
    question: Which OCI image tags are available in an OCI repository?
  phrasing_ops: 17
  slug: argocd-repositoryservice-api
- description: The SessionService API from Argo CD — 2 operation(s) for sessionservice.
  name: Argo CD SessionService API
  phrasing_intents:
  - id: SessionService_Create
    intent: Log in and get a session cookie
    question: How do I log in to Argo CD and get a session cookie?
  - id: SessionService_Delete
    intent: Log out and clear the session cookie
    question: How do I log out and clear my session cookie?
  - id: SessionService_GetUserInfo
    intent: Get the current user's info
    question: Who am I logged in as?
  phrasing_ops: 3
  slug: argocd-sessionservice-api
- description: The SettingsService API from Argo CD — 2 operation(s) for settingsservice.
  name: Argo CD SettingsService API
  phrasing_intents:
  - id: SettingsService_Get
    intent: Get Argo CD settings
    question: What Argo CD settings are configured?
  - id: SettingsService_GetPlugins
    intent: List Argo CD plugins
    question: Which plugins are installed in Argo CD?
  phrasing_ops: 2
  slug: argocd-settingsservice-api
- description: The VersionService API from Argo CD — 1 operation(s) for versionservice.
  name: Argo CD VersionService API
  phrasing_intents:
  - id: VersionService_Version
    intent: Get the API server version
    question: Which version of the API server am I connected to?
  phrasing_ops: 1
  slug: argocd-versionservice-api
- description: The Notification Service API from Argo CD — 3 operation(s) for notification service.
  name: Argo CD Notification Service API
  phrasing_intents:
  - id: NotificationService_ListServices
    intent: List notification services
    question: Which notification services are configured for Argo CD notifications?
  - id: NotificationService_ListTemplates
    intent: List notification templates
    question: What notification templates are available?
  - id: NotificationService_ListTriggers
    intent: List notification triggers
    question: Which notification triggers are set up?
  phrasing_ops: 3
  slug: argocd-notification-service-api
artifact_total: 48
collections:
- collection_type: open
  name: Consolidate Services AccountService API
  slug: open-argocd-accountservice-api
- collection_type: open
  name: Consolidate Services AccountService ApplicationService API
  slug: open-argocd-applicationservice-api
- collection_type: open
  name: Consolidate Services AccountService ApplicationSetService API
  slug: open-argocd-applicationsetservice-api
- collection_type: open
  name: Consolidate Services AccountService CertificateService API
  slug: open-argocd-certificateservice-api
- collection_type: open
  name: Consolidate Services AccountService ClusterService API
  slug: open-argocd-clusterservice-api
- collection_type: open
  name: Consolidate Services AccountService GPGKeyService API
  slug: open-argocd-gpgkeyservice-api
- collection_type: open
  name: Consolidate Services AccountService NotificationService API
  slug: open-argocd-notificationservice-api
- collection_type: open
  name: Consolidate Services AccountService ProjectService API
  slug: open-argocd-projectservice-api
- collection_type: open
  name: Consolidate Services AccountService RepoCredsService API
  slug: open-argocd-repocredsservice-api
- collection_type: open
  name: Consolidate Services AccountService RepositoryService API
  slug: open-argocd-repositoryservice-api
- collection_type: open
  name: Consolidate Services
  slug: open-argocd-server
- collection_type: open
  name: Consolidate Services AccountService SessionService API
  slug: open-argocd-sessionservice-api
- collection_type: open
  name: Consolidate Services AccountService SettingsService API
  slug: open-argocd-settingsservice-api
- collection_type: open
  name: Consolidate Services AccountService VersionService API
  slug: open-argocd-versionservice-api
common:
- group: other
  href: https://artifacts.apis.io/argocd/capabilities/argocd-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/argocd-capability-edges.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/argoproj/argo-cd/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/argoproj/argo-cd/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/argocd/authentication/argocd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argocd-authentication.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/argoproj/argo-cd
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/argoproj/argo-cd/blob/master/CHANGELOG.md
- group: build
  title: ''
  type: CLI
  url: https://argo-cd.readthedocs.io/en/stable/user-guide/commands/argocd/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/argoproj/argo-cd/tree/master/pkg/apiclient
- group: operate
  title: ''
  type: Support
  url: https://github.com/argoproj/argo-cd/issues
- group: design
  href: https://artifacts.apis.io/argocd/rules/argocd-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/argocd-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/argocd/vocabulary/argocd-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/argocd-vocabulary.yaml
- group: agent
  href: https://artifacts.apis.io/argocd/agentic-access/argocd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argocd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/argocd/security/argocd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argocd-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/argoproj
- group: company
  title: ''
  type: Website
  url: https://argo-cd.readthedocs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://argo-cd.readthedocs.io/en/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://argo-cd.readthedocs.io/en/stable/developer-guide/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://argo-cd.readthedocs.io/en/stable/getting_started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argoproj
- group: other
  title: ''
  type: Source
  url: https://github.com/argoproj/argo-cd
- group: commercial
  title: ''
  type: License
  url: https://github.com/argoproj/argo-cd/blob/master/LICENSE
- group: other
  title: ''
  type: CNCF Project
  url: https://www.cncf.io/projects/argo/
- group: other
  title: ''
  type: Helm Chart
  url: https://github.com/argoproj/argo-helm/tree/main/charts/argo-cd
- group: operate
  title: ''
  type: Slack Community
  url: https://argoproj.github.io/community/join-slack/
- group: company
  title: ''
  type: Blog
  url: https://blog.argoproj.io/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/argoproj
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ArgoProj
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/argoproj/argo-cd/releases
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/argoproj/argo-cd/blob/master/docs/roadmap.md
- group: docs
  title: ''
  type: Contribution Guide
  url: https://argo-cd.readthedocs.io/en/stable/developer-guide/contributors-quickstart-guide/
- group: docs
  title: ''
  type: Operator Manual
  url: https://argo-cd.readthedocs.io/en/stable/operator-manual/
- group: docs
  title: ''
  type: User Guide
  url: https://argo-cd.readthedocs.io/en/stable/user-guide/
- group: commercial
  href: https://artifacts.apis.io/argocd/plans/argocd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argocd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/argocd/rate-limits/argocd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/argocd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/argocd/finops/argocd-finops.yml
  title: ''
  type: FinOps
  url: finops/argocd-finops.yml
created: '2026-05-08'
description: Argo CD is a declarative GitOps continuous-delivery tool for Kubernetes, part of the CNCF Graduated Argo project. The argocd-server component exposes a gRPC and REST API used by the Web UI, the argocd CLI, and CI/CD systems. APIs cover applications, projects, clusters, repositories, accounts, certificates, GPG keys, sessions, settings, and notifications. Argo CD is also a Kubernetes operator that defines first-class CRDs (Application, ApplicationSet, AppProject) — those CRDs are themselves a Kubernetes-native API. Argo CD is open-source under the Apache 2.0 license; commercial offerings are provided by third parties (notably Akuity, founded by the Argo project's creators) rather than the Argo CD project itself.
finops:
- has_sources: true
  method: generated
  name: Argo CD Finops
  primary_unit: ''
  service_category: DevOps / GitOps
  slug: argocd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/argocd.png
layout: provider
modified: '2026-05-19'
name: Argo CD
nav: Providers
network: true
overview: 'Argo CD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including AccountService API, ApplicationService API, ApplicationSetService API, and 24 more. Tagged areas include ArgoCD, DevOps, GitOps, Kubernetes, and Continuous Delivery.


  The Argo CD catalog on APIs.io includes 1 Spectral governance ruleset.


  Argo CD''s developer surface includes authentication, changelog, CLI, support, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: Argo CD Plans Pricing
  plan_count: 2
  slug: argocd-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Argo CD Rate Limits
  slug: argocd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Argo CD API Rules
  rule_count: 21
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 11
  slug: argocd-spectral-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 8.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 38.9
    developer_ergonomics: 61.9
    discoverability: 48.2
    operational_transparency: 40.5
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/argocd/argocd-2026-06-20T172419.png
security:
- kind: authentication
  name: Argo CD Authentication
  slug: argocd-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Argo CD Domain Security
  slug: argocd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: argocd
tags:
- ArgoCD
- DevOps
- GitOps
- Kubernetes
- Continuous Delivery
- CNCF
- Open Source
- Operator
- Cloud-Native
- CI/CD
website: https://argo-cd.readthedocs.io/
---
