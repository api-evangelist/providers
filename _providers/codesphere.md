---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: Codesphere Agentic Access
  operation_count: 80
  slug: codesphere-agentic-access
  summary_line: 80 operations · 50 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The clusters API from Codesphere — 2 operation(s) for clusters.
  name: Codesphere Clusters API
  phrasing_intents:
  - id: clusters-listAllOrganizations
    intent: List organizations with clusters
    question: Which organizations have clusters set up?
  - id: clusters-createOrganization
    intent: Create a cluster organization
    question: How do I create a new organization for clusters?
  - id: clusters-addClusterAdmin
    intent: Add an admin to the cluster
    question: How do I add a cluster admin?
  phrasing_ops: 3
  slug: codesphere-clusters-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The domains API from Codesphere — 4 operation(s) for domains.
  name: Codesphere Domains API
  phrasing_intents:
  - id: domains-getDomain
    intent: Get a team's custom domain
    question: What are the settings of a custom domain on my team?
  - id: domains-createDomain
    intent: Add a custom domain to a team
    question: How do I add a custom domain to my team?
  - id: domains-updateDomain
    intent: Update a custom domain's settings
    question: How do I change the timeout or size limits on a custom domain?
  - id: domains-deleteDomain
    intent: Remove a custom domain from a team
    question: How do I remove a custom domain from my team?
  - id: domains-listDomains
    intent: List a team's custom domains
    question: Which custom domains does my team have?
  - id: domains-verifyDomain
    intent: Verify a custom domain
    question: How do I verify a custom domain so it can be used?
  - id: domains-updateWorkspaceConnections
    intent: Update which workspaces a domain connects to
    question: How do I change which workspaces a custom domain points at?
  phrasing_ops: 7
  slug: codesphere-domains-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The managed-services API from Codesphere — 5 operation(s) for managed-services.
  name: Codesphere Managed Services API
  phrasing_intents:
  - id: managed-services-listProviders
    intent: List managed service providers
    question: Which managed service providers are available to my team?
  - id: managed-services-createProvider
    intent: Create a managed service provider
    question: How do I register a new managed service provider?
  - id: managed-services-upsertProvider
    intent: Upsert a managed service provider
    question: Can I overwrite or create a managed service provider record in one call?
  - id: managed-services-deleteProvider
    intent: Delete a managed service provider
    question: How do I remove a managed service provider from the catalog?
  - id: managed-services-updateProvider
    intent: Update a managed service provider
    question: How do I change the details of an existing managed service provider?
  - id: managed-services-create
    intent: Create a managed service instance
    question: How do I spin up a new managed service instance?
  - id: managed-services-list
    intent: List managed services for a team
    question: Which managed services are running for my team?
  - id: managed-services-delete
    intent: Delete a managed service instance
    question: How do I tear down a managed service instance?
  phrasing_ops: 11
  slug: codesphere-managed-services-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The metadata API from Codesphere — 3 operation(s) for metadata.
  name: Codesphere Metadata API
  phrasing_intents:
  - id: metadata-getDatacenters
    intent: List available data centers
    question: Which data centers can I deploy to?
  - id: metadata-getWorkspacePlans
    intent: List workspace plans
    question: What workspace plans are available?
  - id: metadata-getWorkspaceBaseImages
    intent: List base images for workspaces
    question: Which base images can I use for workspaces?
  phrasing_ops: 3
  slug: codesphere-metadata-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The organizations API from Codesphere — 5 operation(s) for organizations.
  name: Codesphere Organizations API
  phrasing_intents:
  - id: organizations-addOrgMember
    intent: Add a member to an organization
    question: How do I invite someone to my organization by email?
  - id: organizations-listOrgMembers
    intent: List members of an organization
    question: Who are the members of my Codesphere organization?
  - id: organizations-changeOrgRole
    intent: Change a member's role in an organization
    question: Can I promote or demote an existing organization member?
  - id: organizations-listOrganizations
    intent: List my organizations
    question: Which organizations do I belong to?
  - id: organizations-listOrgTeams
    intent: List teams in an organization
    question: What teams exist inside an organization?
  - id: organizations-removeOrgMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 6
  slug: codesphere-organizations-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The ssh API from Codesphere — 1 operation(s) for ssh.
  name: Codesphere Ssh API
  phrasing_intents:
  - id: ssh-uploadPublicKey
    intent: Add an SSH public key
    question: How do I add a new public SSH key so I can clone repos over SSH?
  - id: ssh-listPublicKeys
    intent: List my SSH public keys
    question: Which SSH public keys are registered on my Codesphere account?
  - id: ssh-deletePublicKey
    intent: Remove an SSH public key
    question: How do I remove an old SSH public key from my account?
  phrasing_ops: 3
  slug: codesphere-ssh-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The teams API from Codesphere — 6 operation(s) for teams.
  name: Codesphere Teams API
  phrasing_intents:
  - id: teams-getTeam
    intent: Get a team
    question: What are the details of a team?
  - id: teams-deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: teams-listTeams
    intent: List teams
    question: Which teams exist in my organization?
  - id: teams-createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: teams-migrateTeamToOrg
    intent: Move a team to an organization
    question: How do I move a team into an organization?
  - id: teams-inviteMember
    intent: Invite a user to a team
    question: How do I invite someone to a team by email?
  - id: teams-listMembers
    intent: List a team's members
    question: Who are the members of a team?
  - id: teams-changeRole
    intent: Change a team member's role
    question: How do I promote a team member to admin?
  phrasing_ops: 9
  slug: codesphere-teams-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The usage API from Codesphere — 2 operation(s) for usage.
  name: Codesphere Usage API
  phrasing_intents:
  - id: usage-getUsageSummaryLandscape
    intent: Summarize Landscape Service usage for a team
    question: How much have all Landscape Services used by my team cost this month?
  - id: usage-getLandscapeServiceEvents
    intent: List audit events for a Landscape Service
    question: What audit events have been recorded for one Landscape Service?
  phrasing_ops: 2
  slug: codesphere-usage-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The vault API from Codesphere — 8 operation(s) for vault.
  name: Codesphere Vault API
  phrasing_intents:
  - id: vault-listSharedVaults
    intent: List shared vaults on a team
    question: Which shared vaults exist for my team?
  - id: vault-createSharedVault
    intent: Create a shared vault on a team
    question: How do I create an empty shared vault for my team?
  - id: vault-deleteSharedVault
    intent: Delete a shared vault and its secrets
    question: How do I delete a shared vault and everything in it?
  - id: vault-storeSharedSecrets
    intent: Store secrets in a team-shared vault
    question: How do I put secrets into a shared vault?
  - id: vault-deleteSharedSecrets
    intent: Delete secrets from a team-shared vault
    question: How do I remove specific secrets from a shared vault?
  - id: vault-generateSharedSecrets
    intent: Generate secrets in a team-shared vault
    question: Can OpenBao policies generate secrets into a shared vault?
  - id: vault-listSharedSecretKeys
    intent: List keys in a team-shared vault
    question: Which secret key names are stored in a shared vault?
  - id: vault-storeWorkspaceSecrets
    intent: Store secrets in a workspace vault
    question: How do I store secrets in the vault for one workspace?
  phrasing_ops: 11
  slug: codesphere-vault-api
- baseURL: https://cloud.codesphere.com/api
  baseurl_source: declared
  description: The workspaces API from Codesphere — 21 operation(s) for workspaces.
  name: Codesphere Workspaces API
  phrasing_intents:
  - id: workspaces-getWorkspace
    intent: Get a workspace
    question: What is the name and plan of a Codesphere workspace?
  - id: workspaces-updateWorkspace
    intent: Update a workspace's settings
    question: Can I change the base image or number of replicas on a workspace?
  - id: workspaces-deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: workspaces-getWorkspaceStatus
    intent: Check a workspace's status
    question: Is my workspace running, paused or stopped?
  - id: workspaces-createWorkspace
    intent: Create a workspace
    question: How do I spin up a new workspace for my team?
  - id: workspaces-listWorkspaces
    intent: List a team's workspaces
    question: Which workspaces does my team have?
  - id: workspaces-deployLandscape-1
    intent: Deploy a landscape profile
    question: How do I deploy a named landscape profile to a workspace?
  - id: workspaces-deployLandscape
    intent: Deploy a landscape with a profile
    question: Can I deploy a landscape profile to a workspace without naming it?
  phrasing_ops: 25
  slug: codesphere-workspaces-api
arazzos:
- description: Create a workspace, run the prepare and run pipeline stages, and confirm it is live.
  name: Deploy an application to a Codesphere workspace
  slug: codesphere-deploy-workspace
- description: Discover providers, create a managed service, and confirm it is running.
  name: Provision a Codesphere managed service
  slug: codesphere-provision-managed-service
artifact_total: 31
collections:
- collection_type: open
  name: Codesphere Public clusters API
  slug: open-codesphere-clusters-api
- collection_type: open
  name: Codesphere Public clusters domains API
  slug: open-codesphere-domains-api
- collection_type: open
  name: Codesphere Public clusters managed-services API
  slug: open-codesphere-managed-services-api
- collection_type: open
  name: Codesphere Public clusters metadata API
  slug: open-codesphere-metadata-api
- collection_type: open
  name: Codesphere Public clusters organizations API
  slug: open-codesphere-organizations-api
- collection_type: open
  name: Codesphere Public clusters ssh API
  slug: open-codesphere-ssh-api
- collection_type: open
  name: Codesphere Public clusters teams API
  slug: open-codesphere-teams-api
- collection_type: open
  name: Codesphere Public clusters usage API
  slug: open-codesphere-usage-api
- collection_type: open
  name: Codesphere Public clusters vault API
  slug: open-codesphere-vault-api
- collection_type: open
  name: Codesphere Public clusters workspaces API
  slug: open-codesphere-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/codesphere/capabilities/codesphere-capability-edges.yml
  title: Codesphere Business Capability Map
  type: CapabilityMap
  url: capabilities/codesphere-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/codesphere/overlays/codesphere-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codesphere-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://codesphere.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.codesphere.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codesphere.com
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.codesphere.com/api/swagger-ui
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codesphere.com/getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@codesphere.com
- group: company
  title: ''
  type: Blog
  url: https://codesphere.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codesphere-cloud
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codesphere.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codesphere.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codesphere.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://cloud.codesphere.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.codesphere.com/security
- group: auth
  href: https://artifacts.apis.io/codesphere/security/codesphere-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/codesphere-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/codesphere/security/codesphere-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/codesphere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codesphere/security/codesphere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codesphere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codesphere/security/codesphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codesphere-domain-security.yml
- group: build
  href: https://artifacts.apis.io/codesphere/cli/codesphere-cli.yml
  title: ''
  type: CLI
  url: cli/codesphere-cli.yml
- group: build
  href: https://artifacts.apis.io/codesphere/packages/codesphere-packages.yml
  title: ''
  type: SDKs
  url: packages/codesphere-packages.yml
- group: build
  href: https://artifacts.apis.io/codesphere/packages/codesphere-packages.yml
  title: ''
  type: Packages
  url: packages/codesphere-packages.yml
- group: agent
  href: https://artifacts.apis.io/codesphere/mcp/codesphere-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/codesphere-mcp.yml
- group: agent
  href: https://artifacts.apis.io/codesphere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/codesphere/authentication/codesphere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codesphere-authentication.yml
- group: agent
  href: https://artifacts.apis.io/codesphere/agentic-access/codesphere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codesphere-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/codesphere/conventions/codesphere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codesphere-conventions.yml
- group: operate
  href: https://artifacts.apis.io/codesphere/changelog/codesphere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codesphere-changelog.yml
- group: design
  href: https://artifacts.apis.io/codesphere/lifecycle/codesphere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codesphere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codesphere/errors/codesphere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codesphere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codesphere/conformance/codesphere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codesphere-conformance.yml
- group: design
  href: https://artifacts.apis.io/codesphere/data-model/codesphere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codesphere-data-model.yml
- group: agent
  href: https://artifacts.apis.io/codesphere/well-known/codesphere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codesphere-well-known.yml
- group: auth
  href: https://artifacts.apis.io/codesphere/well-known/codesphere-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codesphere-security.txt
- group: agent
  href: https://artifacts.apis.io/codesphere/llms/codesphere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codesphere-llms.txt
- group: design
  href: https://artifacts.apis.io/codesphere/arazzo/codesphere-deploy-workspace.yml
  title: Deploy an application to a Codesphere workspace
  type: Arazzo
  url: arazzo/codesphere-deploy-workspace.yml
- group: design
  href: https://artifacts.apis.io/codesphere/arazzo/codesphere-provision-managed-service.yml
  title: Provision a Codesphere managed service
  type: Arazzo
  url: arazzo/codesphere-provision-managed-service.yml
- group: commercial
  href: https://artifacts.apis.io/codesphere/terms/codesphere-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codesphere-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codesphere/privacy/codesphere-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codesphere-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codesphere/compliance/codesphere-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codesphere-compliance.yml
- group: other
  href: https://artifacts.apis.io/codesphere/eligibility/codesphere-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codesphere-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/codesphere/data-license/codesphere-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codesphere-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codesphere-cloud/cs-go
created: '2026-07-17'
description: Codesphere is a European-built sovereign cloud platform that lets organizations deploy and operate applications across on-premises, hybrid, and public-cloud infrastructure from a single control layer, without Kubernetes expertise or vendor lock-in. Its Public API manages workspaces, CI/deploy pipelines, landscapes, managed services (PostgreSQL, Valkey, OpenSearch, RabbitMQ, DocumentDB, object storage, virtual Kubernetes clusters), custom domains, teams, organizations, secret vaults, SSH keys, and usage. A first-party `cs` CLI, a Go managed-services SDK, a GitHub deploy Action, and a VS Code extension wrap the same REST contract. Codesphere is ISO 27001 certified and SOC 1 & 2 attested. Surfaced as a portfolio company of Creandum and enriched from its own public developer surface.
image: https://avatars.githubusercontent.com/u/66959440?v=4
layout: provider
modified: '2026-07-18'
name: Codesphere
nav: Providers
network: true
overview: 'Codesphere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Clusters API, Domains API, Managed Services API, and 7 more. Tagged areas include Company, Software-as-a-Service, Cloud, Deployment, and Developer Tools.


  The Codesphere catalog on APIs.io includes 1 Spectral governance ruleset.


  Codesphere''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 36 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Codesphere API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: codesphere-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 54.6
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codesphere/codesphere-2026-07-25T205930.png
security:
- kind: authentication
  name: Codesphere Authentication
  slug: codesphere-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Codesphere Domain Security
  slug: codesphere-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Codesphere Vulnerability Disclosure
  slug: codesphere-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Codesphere Trust Center
  slug: codesphere-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Connect and verify a custom domain
  slug: codesphere-connect-domain
  url: https://artifacts.apis.io/codesphere/skills/codesphere-connect-domain.md
- name: Deploy an application to a Codesphere workspace
  slug: codesphere-deploy-workspace
  url: https://artifacts.apis.io/codesphere/skills/codesphere-deploy-workspace.md
- name: Provision a Codesphere managed service
  slug: codesphere-provision-managed-service
  url: https://artifacts.apis.io/codesphere/skills/codesphere-provision-managed-service.md
slug: codesphere
tags:
- Company
- Software-as-a-Service
- Cloud
- Deployment
- Developer Tools
- Platform-as-a-Service
- Infrastructure
- Sovereign Cloud
- CI/CD
- Managed Service
website: https://codesphere.com/
---
