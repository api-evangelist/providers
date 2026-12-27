---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: half
    consent_identity: false
    delegated_identity: false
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Amazon CodeArtifact Agentic Access
  operation_count: 82
  slug: amazon-codeartifact-agentic-access
  summary_line: 82 operations · 44 acting
api_count: 12
apis:
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Domain API from Amazon CodeArtifact — 3 operation(s) for domain.
  name: Amazon CodeArtifact Domain API
  phrasing_intents:
  - id: CreateDomain
    intent: Create a CodeArtifact domain
    question: How do I create a domain to organize my repositories?
  - id: DeleteDomain
    intent: Delete a CodeArtifact domain
    question: Can I delete a domain that still has repositories?
  - id: DescribeDomain
    intent: Get a CodeArtifact domain
    question: What are the details of a CodeArtifact domain?
  - id: DeleteDomainPermissionsPolicy
    intent: Remove a domain's resource policy
    question: Can I delete the resource policy on a domain?
  - id: GetDomainPermissionsPolicy
    intent: Get a domain's resource policy
    question: What resource policy is attached to my domain?
  - id: PutDomainPermissionsPolicy
    intent: Set a domain's resource policy
    question: How do I grant access to a domain with a resource policy?
  - id: ListRepositoriesInDomain
    intent: List repositories in a domain
    question: Which repositories are in a domain?
  phrasing_ops: 7
  slug: amazon-codeartifact-domain-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Domains API from Amazon CodeArtifact — 1 operation(s) for domains.
  name: Amazon CodeArtifact Domains API
  phrasing_intents:
  - id: CreateDomain
    intent: Create a CodeArtifact domain
    question: How do I create a domain to group my repositories?
  - id: DeleteDomain
    intent: Delete a CodeArtifact domain
    question: How do I delete a domain that still has repositories?
  - id: DescribeDomain
    intent: Get a CodeArtifact domain
    question: What are the details of a CodeArtifact domain?
  - id: DeleteDomainPermissionsPolicy
    intent: Remove a domain's resource policy
    question: How do I remove the resource policy from a domain?
  - id: GetDomainPermissionsPolicy
    intent: Get a domain's resource policy
    question: What resource-based policy is attached to my domain?
  - id: PutDomainPermissionsPolicy
    intent: Set a domain's resource policy
    question: How do I attach a resource policy to a domain?
  - id: ListDomains
    intent: List my CodeArtifact domains
    question: Which CodeArtifact domains do I own?
  - id: ListRepositoriesInDomain
    intent: List repositories in a domain
    question: Which repositories are in a particular domain?
  phrasing_ops: 8
  slug: amazon-codeartifact-domains-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Package API from Amazon CodeArtifact — 11 operation(s) for package.
  name: Amazon CodeArtifact Package API
  phrasing_intents:
  - id: CopyPackageVersions
    intent: Copy package versions between repositories
    question: How do I copy a package version from one repository to another in the same domain?
  - id: DeletePackage
    intent: Delete a package and all its versions
    question: How do I permanently delete a package and every version of it?
  - id: DescribePackage
    intent: Describe a package in a repository
    question: What is the description of a package in a CodeArtifact repository?
  - id: PutPackageOriginConfiguration
    intent: Set package origin restrictions
    question: How do I stop direct publishing of new versions of a package?
  - id: DeletePackageVersions
    intent: Delete package versions
    question: How do I delete specific versions of a package?
  - id: DescribePackageVersion
    intent: Describe a package version
    question: What information is stored about a single package version?
  - id: DisposePackageVersions
    intent: Dispose package versions by deleting their assets
    question: How do I dispose of package versions so their assets are deleted?
  - id: GetPackageVersionAsset
    intent: Download an asset from a package version
    question: How do I download a JAR or POM file from a Maven package version?
  phrasing_ops: 14
  slug: amazon-codeartifact-package-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Repositories API from Amazon CodeArtifact — 1 operation(s) for repositories.
  name: Amazon CodeArtifact Repositories API
  phrasing_intents:
  - id: AssociateExternalConnection
    intent: Add an external connection to a repository
    question: How do I connect a public npm or NuGet feed to a CodeArtifact repository?
  - id: DisassociateExternalConnection
    intent: Remove an external connection from a repository
    question: How do I disconnect a public feed from a repository?
  - id: CreateRepository
    intent: Create a repository
    question: How do I create a new repository in a domain?
  - id: DeleteRepository
    intent: Delete a repository
    question: How do I delete a repository I no longer use?
  - id: DescribeRepository
    intent: Get a repository's details
    question: What upstream repositories and external connections does a repository have?
  - id: UpdateRepository
    intent: Update a repository's upstreams or description
    question: How do I change the upstream repositories a repository pulls from?
  - id: DeleteRepositoryPermissionsPolicy
    intent: Delete a repository's resource policy
    question: How do I remove the resource policy from a repository?
  - id: GetRepositoryEndpoint
    intent: Get a repository's package endpoint
    question: What URL does my npm or Maven package client use to pull from a repository?
  phrasing_ops: 11
  slug: amazon-codeartifact-repositories-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Repository API from Amazon CodeArtifact — 4 operation(s) for repository.
  name: Amazon CodeArtifact Repository API
  phrasing_intents:
  - id: AssociateExternalConnection
    intent: Add an external connection to a repository
    question: How do I connect a public npm repository to my CodeArtifact repository?
  - id: DisassociateExternalConnection
    intent: Remove an external connection from a repository
    question: How do I disconnect a public npm connection from my repository?
  - id: CreateRepository
    intent: Create a repository
    question: How do I create a new repository in a domain?
  - id: DeleteRepository
    intent: Delete a repository
    question: How do I delete a repository I no longer use?
  - id: DescribeRepository
    intent: Get a repository's details
    question: What upstream repositories and external connection does a repository have?
  - id: UpdateRepository
    intent: Update a repository's upstreams or description
    question: How do I change the upstream repositories a repository pulls from?
  - id: DeleteRepositoryPermissionsPolicy
    intent: Delete a repository's resource policy
    question: How do I remove the resource policy from a repository?
  - id: GetRepositoryEndpoint
    intent: Get a repository's package endpoint
    question: What URL should my package manager use to pull from a repository?
  phrasing_ops: 10
  slug: amazon-codeartifact-repository-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Authorization Token API from Amazon CodeArtifact — 1 operation(s) for authorization token.
  name: Amazon CodeArtifact Authorization Token API
  phrasing_intents:
  - id: GetAuthorizationToken
    intent: Get a temporary token for a domain
    question: How do I get a temporary authorization token for a CodeArtifact domain?
  phrasing_ops: 1
  slug: amazon-codeartifact-authorization-token-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Packages API from Amazon CodeArtifact — 1 operation(s) for packages.
  name: Amazon CodeArtifact Packages API
  phrasing_intents:
  - id: CopyPackageVersions
    intent: Copy package versions between repositories
    question: How do I copy a package version from one CodeArtifact repository to another?
  - id: DeletePackage
    intent: Delete a package and all its versions
    question: How do I permanently delete a package and every version of it?
  - id: DescribePackage
    intent: Describe a package in a repository
    question: What is the description of a package in my CodeArtifact repository?
  - id: PutPackageOriginConfiguration
    intent: Set a package's origin restrictions
    question: How do I stop external connections from publishing new versions of a package?
  - id: DeletePackageVersions
    intent: Delete package versions
    question: How do I delete specific versions of a package?
  - id: DescribePackageVersion
    intent: Describe a package version
    question: What is the description of one specific version of a package?
  - id: DisposePackageVersions
    intent: Dispose package versions by deleting their assets
    question: How do I dispose of package versions so their assets are deleted?
  - id: GetPackageVersionAsset
    intent: Download an asset from a package version
    question: How do I download a JAR or POM file from a Maven package version?
  phrasing_ops: 15
  slug: amazon-codeartifact-packages-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tag API from Amazon CodeArtifact — 1 operation(s) for tag.
  name: Amazon CodeArtifact Tag API
  phrasing_intents:
  - id: TagResource
    intent: Add or update tags on a CodeArtifact resource
    question: How do I tag a CodeArtifact repository or package with custom metadata?
  phrasing_ops: 1
  slug: amazon-codeartifact-tag-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon CodeArtifact — 1 operation(s) for tags.
  name: Amazon CodeArtifact Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a CodeArtifact resource
    question: What tags are attached to a CodeArtifact domain or package?
  - id: TagResource
    intent: Add or update tags on a CodeArtifact resource
    question: How do I tag a CodeArtifact domain or package?
  phrasing_ops: 2
  slug: amazon-codeartifact-tags-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Untag API from Amazon CodeArtifact — 1 operation(s) for untag.
  name: Amazon CodeArtifact Untag API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a CodeArtifact resource
    question: How do I remove tags from a CodeArtifact package or domain?
  phrasing_ops: 1
  slug: amazon-codeartifact-untag-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Codeartifact Operations API from Amazon CodeArtifact — 6 operation(s) for codeartifact operations.
  name: Amazon CodeArtifact Codeartifact Operations API
  phrasing_intents:
  - id: ListPackageGroups
    intent: List package groups in a domain
    question: Which package groups exist in my CodeArtifact domain?
  - id: ListSubPackageGroups
    intent: List sub-package groups of a package group
    question: What sub-package groups sit under a given package group?
  - id: GetAssociatedPackageGroup
    intent: Find which package group a package belongs to
    question: Which package group does a given package belong to?
  - id: ListAllowedRepositoriesForGroup
    intent: List repositories allowed to publish to a package group
    question: Which repositories are allowed to publish to a package group?
  - id: ListAssociatedPackages
    intent: List packages associated with a package group
    question: Which packages are associated with a package group?
  - id: UpdatePackageGroupOriginConfiguration
    intent: Update a package group's origin restrictions
    question: How do I stop a package group from accepting packages from certain repositories?
  phrasing_ops: 6
  slug: amazon-codeartifact-operations-api
- baseURL: https://codeartifact.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Codeartifact Package Group API from Amazon CodeArtifact — 1 operation(s) for codeartifact package group.
  name: Amazon CodeArtifact Codeartifact Package Group API
  phrasing_intents:
  - id: CreatePackageGroup
    intent: Create a package group
    question: How do I create a package group to organize my packages?
  - id: DeletePackageGroup
    intent: Delete a package group
    question: What happens to child package groups when I delete a package group?
  - id: DescribePackageGroup
    intent: Get a package group's details
    question: What contact info and description does a package group have?
  - id: UpdatePackageGroup
    intent: Update a package group's description or contact info
    question: Can I change the description of an existing package group?
  - id: ListPackageGroups
    intent: List package groups in a domain
    question: Which package groups exist in my CodeArtifact domain?
  - id: ListSubPackageGroups
    intent: List a package group's child package groups
    question: What child package groups sit under a given package group?
  phrasing_ops: 6
  slug: amazon-codeartifact-package-group-api
artifact_total: 521
collections:
- collection_type: postman
  name: CodeArtifact Authorization Token#domain API
  slug: postman-amazon-codeartifact-authorization-token-domain-api
- collection_type: postman
  name: CodeArtifact Authorization Token# Domain API
  slug: postman-amazon-codeartifact-domain-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Domain#domain API
  slug: postman-amazon-codeartifact-domain-domain-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Domains API
  slug: postman-amazon-codeartifact-domains-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Package API
  slug: postman-amazon-codeartifact-package-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Package#domain&repository&format&package API
  slug: postman-amazon-codeartifact-package-domain-repository-format-package-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Packages#domain&repository API
  slug: postman-amazon-codeartifact-packages-domain-repository-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Repositories API
  slug: postman-amazon-codeartifact-repositories-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Repository API
  slug: postman-amazon-codeartifact-repository-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Repository#domain&repository API
  slug: postman-amazon-codeartifact-repository-domain-repository-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Tag#resourceArn API
  slug: postman-amazon-codeartifact-tag-resourcearn-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Tags#resourceArn API
  slug: postman-amazon-codeartifact-tags-resourcearn-api
- collection_type: postman
  name: CodeArtifact Authorization Token#domain Untag#resourceArn API
  slug: postman-amazon-codeartifact-untag-resourcearn-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain API
  slug: open-amazon-codeartifact-authorization-token-domain-api
- collection_type: open
  name: CodeArtifact Authorization Token# Domain API
  slug: open-amazon-codeartifact-domain-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Domain#domain API
  slug: open-amazon-codeartifact-domain-domain-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Domains API
  slug: open-amazon-codeartifact-domains-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Package API
  slug: open-amazon-codeartifact-package-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Package#domain&repository&format&package API
  slug: open-amazon-codeartifact-package-domain-repository-format-package-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Packages#domain&repository API
  slug: open-amazon-codeartifact-packages-domain-repository-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Repositories API
  slug: open-amazon-codeartifact-repositories-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Repository API
  slug: open-amazon-codeartifact-repository-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Repository#domain&repository API
  slug: open-amazon-codeartifact-repository-domain-repository-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Tag#resourceArn API
  slug: open-amazon-codeartifact-tag-resourcearn-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Tags#resourceArn API
  slug: open-amazon-codeartifact-tags-resourcearn-api
- collection_type: open
  name: CodeArtifact Authorization Token#domain Untag#resourceArn API
  slug: open-amazon-codeartifact-untag-resourcearn-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-codeartifact/finops/amazon-codeartifact-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-codeartifact-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codeartifact/rate-limits/amazon-codeartifact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-codeartifact-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/rules/amazon-codeartifact-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeartifact-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/rules/amazon-codeartifact-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeartifact-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/rules/amazon-codeartifact-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeartifact-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/vocabulary/amazon-codeartifact-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codeartifact-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeartifact/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/data-model/amazon-codeartifact-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-codeartifact-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-codeartifact/cli/amazon-codeartifact-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-codeartifact-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/conventions/amazon-codeartifact-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-codeartifact-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/codeartifact/latest/ug/history.html
- group: other
  href: https://artifacts.apis.io/amazon-codeartifact/hosts/amazon-codeartifact-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-codeartifact-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeartifact/vendors/amazon-codeartifact-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-codeartifact-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-codeartifact/packages/amazon-codeartifact-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-codeartifact-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-codeartifact/capabilities/amazon-codeartifact-capability-edges.yml
  title: Amazon CodeArtifact Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-codeartifact-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codeartifact/plans/amazon-codeartifact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-codeartifact-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codeartifact/
- group: agent
  href: https://artifacts.apis.io/amazon-codeartifact/mcp/amazon-codeartifact-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-codeartifact-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeartifact/overlays/amazon-codeartifact-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codeartifact-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-codeartifact/overview
- group: agent
  href: https://artifacts.apis.io/amazon-codeartifact/agentic-access/amazon-codeartifact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-codeartifact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeartifact/security/amazon-codeartifact-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-codeartifact-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeartifact/security/amazon-codeartifact-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-codeartifact-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeartifact/security/amazon-codeartifact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-codeartifact-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeartifact/authentication/amazon-codeartifact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-codeartifact-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/codeartifact/latest/ug/getting-started.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aws.amazon.com/codeartifact/latest/ug/tokens-authentication.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/codeartifact/pricing/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/codesuite/codeartifact/start
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/codeartifact/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codeartifact/latest/ug/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/gp/aws/developer/registration/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/rules/amazon-codeartifact-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-codeartifact-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/vocabulary/amazon-codeartifact-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codeartifact-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-codeartifact/json-ld/amazon-codeartifact-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-codeartifact-context.jsonld
- group: build
  href: https://artifacts.apis.io/amazon-codeartifact/packages/amazon-codeartifact-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-codeartifact-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeartifact/well-known/amazon-codeartifact-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-codeartifact-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeartifact/well-known/amazon-codeartifact-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-codeartifact-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-codeartifact/llms/amazon-codeartifact-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codeartifact-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-codeartifact/llms/amazon-codeartifact-llms-full.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codeartifact-llms-full.txt
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/tag/codeartifact/feed/
- group: commercial
  href: https://artifacts.apis.io/amazon-codeartifact/terms/amazon-codeartifact-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-codeartifact-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeartifact/compliance/amazon-codeartifact-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-codeartifact-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeartifact/eligibility/amazon-codeartifact-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-codeartifact-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-codeartifact/ai-preferences/amazon-codeartifact-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-codeartifact-ai-preferences.yml
created: '2026-03-16'
description: Amazon CodeArtifact is a fully managed, secure artifact repository service that helps organizations store, publish, and share software packages used in their software development process. CodeArtifact works with popular build tools and package managers including npm, yarn, pip, twine, Maven, Gradle, NuGet, and more. It supports Cargo, generic, Maven, npm, NuGet, PyPI, Ruby, and Swift package formats and integrates natively with AWS IAM, AWS KMS, AWS CloudTrail, and Amazon EventBridge.
examples:
- key_count: 0
  name: Codeartifact Asset Hashes Example
  slug: codeartifact-asset-hashes-example
- key_count: 3
  name: Codeartifact Asset Summary Example
  slug: codeartifact-asset-summary-example
- key_count: 0
  name: Codeartifact Associate External Connection Request Example
  slug: codeartifact-associate-external-connection-request-example
- key_count: 1
  name: Codeartifact Associate External Connection Result Example
  slug: codeartifact-associate-external-connection-result-example
- key_count: 4
  name: Codeartifact Copy Package Versions Request Example
  slug: codeartifact-copy-package-versions-request-example
- key_count: 2
  name: Codeartifact Copy Package Versions Result Example
  slug: codeartifact-copy-package-versions-result-example
- key_count: 2
  name: Codeartifact Create Domain Request Example
  slug: codeartifact-create-domain-request-example
- key_count: 1
  name: Codeartifact Create Domain Result Example
  slug: codeartifact-create-domain-result-example
- key_count: 3
  name: Codeartifact Create Repository Request Example
  slug: codeartifact-create-repository-request-example
- key_count: 1
  name: Codeartifact Create Repository Result Example
  slug: codeartifact-create-repository-result-example
- key_count: 0
  name: Codeartifact Delete Domain Permissions Policy Request Example
  slug: codeartifact-delete-domain-permissions-policy-request-example
- key_count: 1
  name: Codeartifact Delete Domain Permissions Policy Result Example
  slug: codeartifact-delete-domain-permissions-policy-result-example
- key_count: 0
  name: Codeartifact Delete Domain Request Example
  slug: codeartifact-delete-domain-request-example
- key_count: 1
  name: Codeartifact Delete Domain Result Example
  slug: codeartifact-delete-domain-result-example
- key_count: 0
  name: Codeartifact Delete Package Request Example
  slug: codeartifact-delete-package-request-example
- key_count: 1
  name: Codeartifact Delete Package Result Example
  slug: codeartifact-delete-package-result-example
- key_count: 2
  name: Codeartifact Delete Package Versions Request Example
  slug: codeartifact-delete-package-versions-request-example
- key_count: 2
  name: Codeartifact Delete Package Versions Result Example
  slug: codeartifact-delete-package-versions-result-example
- key_count: 0
  name: Codeartifact Delete Repository Permissions Policy Request Example
  slug: codeartifact-delete-repository-permissions-policy-request-example
- key_count: 1
  name: Codeartifact Delete Repository Permissions Policy Result Example
  slug: codeartifact-delete-repository-permissions-policy-result-example
- key_count: 0
  name: Codeartifact Delete Repository Request Example
  slug: codeartifact-delete-repository-request-example
- key_count: 1
  name: Codeartifact Delete Repository Result Example
  slug: codeartifact-delete-repository-result-example
- key_count: 0
  name: Codeartifact Describe Domain Request Example
  slug: codeartifact-describe-domain-request-example
- key_count: 1
  name: Codeartifact Describe Domain Result Example
  slug: codeartifact-describe-domain-result-example
- key_count: 0
  name: Codeartifact Describe Package Request Example
  slug: codeartifact-describe-package-request-example
- key_count: 1
  name: Codeartifact Describe Package Result Example
  slug: codeartifact-describe-package-result-example
- key_count: 0
  name: Codeartifact Describe Package Version Request Example
  slug: codeartifact-describe-package-version-request-example
- key_count: 1
  name: Codeartifact Describe Package Version Result Example
  slug: codeartifact-describe-package-version-result-example
- key_count: 0
  name: Codeartifact Describe Repository Request Example
  slug: codeartifact-describe-repository-request-example
- key_count: 1
  name: Codeartifact Describe Repository Result Example
  slug: codeartifact-describe-repository-result-example
- key_count: 0
  name: Codeartifact Disassociate External Connection Request Example
  slug: codeartifact-disassociate-external-connection-request-example
- key_count: 1
  name: Codeartifact Disassociate External Connection Result Example
  slug: codeartifact-disassociate-external-connection-result-example
- key_count: 3
  name: Codeartifact Dispose Package Versions Request Example
  slug: codeartifact-dispose-package-versions-request-example
- key_count: 2
  name: Codeartifact Dispose Package Versions Result Example
  slug: codeartifact-dispose-package-versions-result-example
- key_count: 8
  name: Codeartifact Domain Description Example
  slug: codeartifact-domain-description-example
- key_count: 2
  name: Codeartifact Domain Entry Point Example
  slug: codeartifact-domain-entry-point-example
- key_count: 6
  name: Codeartifact Domain Summary Example
  slug: codeartifact-domain-summary-example
- key_count: 0
  name: Codeartifact Get Authorization Token Request Example
  slug: codeartifact-get-authorization-token-request-example
- key_count: 2
  name: Codeartifact Get Authorization Token Result Example
  slug: codeartifact-get-authorization-token-result-example
- key_count: 0
  name: Codeartifact Get Domain Permissions Policy Request Example
  slug: codeartifact-get-domain-permissions-policy-request-example
- key_count: 1
  name: Codeartifact Get Domain Permissions Policy Result Example
  slug: codeartifact-get-domain-permissions-policy-result-example
- key_count: 0
  name: Codeartifact Get Package Version Asset Request Example
  slug: codeartifact-get-package-version-asset-request-example
- key_count: 1
  name: Codeartifact Get Package Version Asset Result Example
  slug: codeartifact-get-package-version-asset-result-example
- key_count: 0
  name: Codeartifact Get Package Version Readme Request Example
  slug: codeartifact-get-package-version-readme-request-example
- key_count: 6
  name: Codeartifact Get Package Version Readme Result Example
  slug: codeartifact-get-package-version-readme-result-example
- key_count: 0
  name: Codeartifact Get Repository Endpoint Request Example
  slug: codeartifact-get-repository-endpoint-request-example
- key_count: 1
  name: Codeartifact Get Repository Endpoint Result Example
  slug: codeartifact-get-repository-endpoint-result-example
- key_count: 0
  name: Codeartifact Get Repository Permissions Policy Request Example
  slug: codeartifact-get-repository-permissions-policy-request-example
- key_count: 1
  name: Codeartifact Get Repository Permissions Policy Result Example
  slug: codeartifact-get-repository-permissions-policy-result-example
- key_count: 2
  name: Codeartifact License Info Example
  slug: codeartifact-license-info-example
- key_count: 2
  name: Codeartifact List Domains Request Example
  slug: codeartifact-list-domains-request-example
- key_count: 2
  name: Codeartifact List Domains Result Example
  slug: codeartifact-list-domains-result-example
- key_count: 0
  name: Codeartifact List Package Version Assets Request Example
  slug: codeartifact-list-package-version-assets-request-example
- key_count: 7
  name: Codeartifact List Package Version Assets Result Example
  slug: codeartifact-list-package-version-assets-result-example
- key_count: 0
  name: Codeartifact List Package Version Dependencies Request Example
  slug: codeartifact-list-package-version-dependencies-request-example
- key_count: 7
  name: Codeartifact List Package Version Dependencies Result Example
  slug: codeartifact-list-package-version-dependencies-result-example
- key_count: 0
  name: Codeartifact List Package Versions Request Example
  slug: codeartifact-list-package-versions-request-example
- key_count: 6
  name: Codeartifact List Package Versions Result Example
  slug: codeartifact-list-package-versions-result-example
- key_count: 0
  name: Codeartifact List Packages Request Example
  slug: codeartifact-list-packages-request-example
- key_count: 2
  name: Codeartifact List Packages Result Example
  slug: codeartifact-list-packages-result-example
- key_count: 0
  name: Codeartifact List Repositories In Domain Request Example
  slug: codeartifact-list-repositories-in-domain-request-example
- key_count: 2
  name: Codeartifact List Repositories In Domain Result Example
  slug: codeartifact-list-repositories-in-domain-result-example
- key_count: 0
  name: Codeartifact List Repositories Request Example
  slug: codeartifact-list-repositories-request-example
- key_count: 2
  name: Codeartifact List Repositories Result Example
  slug: codeartifact-list-repositories-result-example
- key_count: 0
  name: Codeartifact List Tags For Resource Request Example
  slug: codeartifact-list-tags-for-resource-request-example
- key_count: 1
  name: Codeartifact List Tags For Resource Result Example
  slug: codeartifact-list-tags-for-resource-result-example
- key_count: 4
  name: Codeartifact Package Dependency Example
  slug: codeartifact-package-dependency-example
- key_count: 4
  name: Codeartifact Package Description Example
  slug: codeartifact-package-description-example
- key_count: 1
  name: Codeartifact Package Origin Configuration Example
  slug: codeartifact-package-origin-configuration-example
- key_count: 2
  name: Codeartifact Package Origin Restrictions Example
  slug: codeartifact-package-origin-restrictions-example
- key_count: 4
  name: Codeartifact Package Summary Example
  slug: codeartifact-package-summary-example
- key_count: 8
  name: Codeartifact Package Version Description Example
  slug: codeartifact-package-version-description-example
- key_count: 2
  name: Codeartifact Package Version Error Example
  slug: codeartifact-package-version-error-example
- key_count: 0
  name: Codeartifact Package Version Error Map Example
  slug: codeartifact-package-version-error-map-example
- key_count: 2
  name: Codeartifact Package Version Origin Example
  slug: codeartifact-package-version-origin-example
- key_count: 0
  name: Codeartifact Package Version Revision Map Example
  slug: codeartifact-package-version-revision-map-example
- key_count: 4
  name: Codeartifact Package Version Summary Example
  slug: codeartifact-package-version-summary-example
- key_count: 1
  name: Codeartifact Publish Package Version Request Example
  slug: codeartifact-publish-package-version-request-example
- key_count: 7
  name: Codeartifact Publish Package Version Result Example
  slug: codeartifact-publish-package-version-result-example
- key_count: 4
  name: Codeartifact Put Domain Permissions Policy Request Example
  slug: codeartifact-put-domain-permissions-policy-request-example
- key_count: 1
  name: Codeartifact Put Domain Permissions Policy Result Example
  slug: codeartifact-put-domain-permissions-policy-result-example
- key_count: 1
  name: Codeartifact Put Package Origin Configuration Request Example
  slug: codeartifact-put-package-origin-configuration-request-example
- key_count: 1
  name: Codeartifact Put Package Origin Configuration Result Example
  slug: codeartifact-put-package-origin-configuration-result-example
- key_count: 2
  name: Codeartifact Put Repository Permissions Policy Request Example
  slug: codeartifact-put-repository-permissions-policy-request-example
- key_count: 1
  name: Codeartifact Put Repository Permissions Policy Result Example
  slug: codeartifact-put-repository-permissions-policy-result-example
- key_count: 8
  name: Codeartifact Repository Description Example
  slug: codeartifact-repository-description-example
- key_count: 3
  name: Codeartifact Repository External Connection Info Example
  slug: codeartifact-repository-external-connection-info-example
- key_count: 7
  name: Codeartifact Repository Summary Example
  slug: codeartifact-repository-summary-example
- key_count: 3
  name: Codeartifact Resource Policy Example
  slug: codeartifact-resource-policy-example
- key_count: 2
  name: Codeartifact Successful Package Version Info Example
  slug: codeartifact-successful-package-version-info-example
- key_count: 0
  name: Codeartifact Successful Package Version Info Map Example
  slug: codeartifact-successful-package-version-info-map-example
- key_count: 2
  name: Codeartifact Tag Example
  slug: codeartifact-tag-example
- key_count: 1
  name: Codeartifact Tag Resource Request Example
  slug: codeartifact-tag-resource-request-example
- key_count: 0
  name: Codeartifact Tag Resource Result Example
  slug: codeartifact-tag-resource-result-example
- key_count: 1
  name: Codeartifact Untag Resource Request Example
  slug: codeartifact-untag-resource-request-example
- key_count: 0
  name: Codeartifact Untag Resource Result Example
  slug: codeartifact-untag-resource-result-example
- key_count: 4
  name: Codeartifact Update Package Versions Status Request Example
  slug: codeartifact-update-package-versions-status-request-example
- key_count: 2
  name: Codeartifact Update Package Versions Status Result Example
  slug: codeartifact-update-package-versions-status-result-example
- key_count: 2
  name: Codeartifact Update Repository Request Example
  slug: codeartifact-update-repository-request-example
- key_count: 1
  name: Codeartifact Update Repository Result Example
  slug: codeartifact-update-repository-result-example
- key_count: 1
  name: Codeartifact Upstream Repository Example
  slug: codeartifact-upstream-repository-example
- key_count: 1
  name: Codeartifact Upstream Repository Info Example
  slug: codeartifact-upstream-repository-info-example
features:
- description: Supports Cargo, generic, Maven, npm, NuGet, PyPI, Ruby, and Swift package formats in polyglot repositories that can hold any supported package type in a single repository.
  name: Multi-Format Package Support
- description: Connect repositories to public sources including npmjs, PyPI, Maven Central, NuGet Gallery, and RubyGems.org to proxy and cache open-source dependencies on demand.
  name: Public Repository Integration
- description: Aggregate multiple repositories into a domain to apply organizational policies, manage encryption, and share packages across development teams.
  name: Domain-Based Organization
- description: Create upstream relationships between repositories so downstream repositories can transparently access packages from upstream sources, effectively merging their contents.
  name: Upstream Repositories
- description: Apply configuration to multiple packages using package groups with pattern matching. Use origin controls to block or allow ingestion or publishing of new package versions against dependency substitution attacks.
  name: Package Groups and Origin Controls
- description: Generate temporary authorization tokens (up to 12 hours) for secure authentication with package managers without long-lived credentials.
  name: Authorization Token Generation
- description: Control access to domains and repositories using AWS Identity and Access Management for fine-grained permissions policies.
  name: AWS IAM Integration
- description: All assets and metadata in a domain are encrypted with the same AWS KMS key, supporting both AWS managed and customer managed keys.
  name: AWS KMS Encryption
- description: Track package usage and access across your organization with full audit logging via AWS CloudTrail.
  name: AWS CloudTrail Integration
- description: Automate package governance workflows and trigger actions on package events using Amazon EventBridge.
  name: Amazon EventBridge Integration
- description: Access CodeArtifact repositories from within a VPC without exposing traffic to the public internet using AWS PrivateLink endpoints.
  name: AWS PrivateLink Support
- description: Multi-Availability Zone operation with redundant package asset storage across Amazon S3 and DynamoDB, fully managed with automatic scaling.
  name: High Availability Storage
finops:
- has_sources: true
  method: derived
  name: Amazon CodeArtifact Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-codeartifact-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-codeartifact.png
integrations:
- description: Fine-grained access control for domains, repositories, and package operations.
  name: AWS IAM
- description: Encryption key management for all package assets and metadata stored in a domain.
  name: AWS KMS
- description: Audit logging for all CodeArtifact API calls and package access events.
  name: AWS CloudTrail
- description: Event-driven automation for package governance workflows and notifications.
  name: Amazon EventBridge
- description: Private network connectivity to CodeArtifact from within a VPC.
  name: AWS PrivateLink
- description: Public upstream connection for npm package proxying and caching.
  name: npm Registry (npmjs.com)
- description: Public upstream connection for Python package proxying and caching.
  name: PyPI (pypi.org)
- description: Public upstream connection for Java/Maven package proxying and caching.
  name: Maven Central
- description: Public upstream connection for .NET package proxying and caching.
  name: NuGet Gallery (nuget.org)
- description: Public upstream connection for Ruby gem proxying and caching.
  name: RubyGems.org
- description: Public upstream connection for Rust/Cargo package proxying and caching.
  name: crates.io
- description: Integrate CodeArtifact with GitHub Actions CI/CD workflows for package management.
  name: GitHub Actions
- description: Use CodeArtifact as the package source in AWS CodeBuild build projects.
  name: AWS CodeBuild
- description: Incorporate package publishing and consumption into AWS CodePipeline deployment pipelines.
  name: AWS CodePipeline
json_schemas:
- name: CreatePackageGroupRequest
  property_count: 6
  slug: amazon-codeartifact-create-package-group-request
- name: DeletePackageGroupRequest
  property_count: 3
  slug: amazon-codeartifact-delete-package-group-request
- name: DescribePackageGroupRequest
  property_count: 3
  slug: amazon-codeartifact-describe-package-group-request
- name: GetAssociatedPackageGroupRequest
  property_count: 5
  slug: amazon-codeartifact-get-associated-package-group-request
- name: GetAuthorizationTokenRequest
  property_count: 3
  slug: amazon-codeartifact-get-authorization-token-request
- name: GetAuthorizationTokenResult
  property_count: 2
  slug: amazon-codeartifact-get-authorization-token-result
- name: ListAllowedRepositoriesForGroupRequest
  property_count: 6
  slug: amazon-codeartifact-list-allowed-repositories-for-group-request
- name: ListAssociatedPackagesRequest
  property_count: 6
  slug: amazon-codeartifact-list-associated-packages-request
- name: ListPackageGroupsRequest
  property_count: 5
  slug: amazon-codeartifact-list-package-groups-request
- name: ListSubPackageGroupsRequest
  property_count: 5
  slug: amazon-codeartifact-list-sub-package-groups-request
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-codeartifact-list-tags-for-resource-request
- name: ListTagsForResourceResult
  property_count: 1
  slug: amazon-codeartifact-list-tags-for-resource-result
- name: TagResourceRequest
  property_count: 2
  slug: amazon-codeartifact-tag-resource-request
- name: TagResourceResult
  property_count: 0
  slug: amazon-codeartifact-tag-resource-result
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-codeartifact-untag-resource-request
- name: UntagResourceResult
  property_count: 0
  slug: amazon-codeartifact-untag-resource-result
- name: UpdatePackageGroupOriginConfigurationRequest
  property_count: 6
  slug: amazon-codeartifact-update-package-group-origin-configuration-request
- name: UpdatePackageGroupRequest
  property_count: 5
  slug: amazon-codeartifact-update-package-group-request
- name: AccountId
  property_count: 0
  slug: codeartifact-account-id
- name: AllowPublish
  property_count: 0
  slug: codeartifact-allow-publish
- name: AllowUpstream
  property_count: 0
  slug: codeartifact-allow-upstream
- name: Arn
  property_count: 0
  slug: codeartifact-arn
- name: AssetHashes
  property_count: 0
  slug: codeartifact-asset-hashes
- name: AssetName
  property_count: 0
  slug: codeartifact-asset-name
- name: Asset
  property_count: 0
  slug: codeartifact-asset
- name: AssetSummaryList
  property_count: 0
  slug: codeartifact-asset-summary-list
- name: AssetSummary
  property_count: 3
  slug: codeartifact-asset-summary
- name: AssociateExternalConnectionRequest
  property_count: 0
  slug: codeartifact-associate-external-connection-request
- name: AssociateExternalConnectionResult
  property_count: 1
  slug: codeartifact-associate-external-connection-result
- name: AuthorizationTokenDurationSeconds
  property_count: 0
  slug: codeartifact-authorization-token-duration-seconds
- name: BooleanOptional
  property_count: 0
  slug: codeartifact-boolean-optional
- name: CopyPackageVersionsRequest
  property_count: 4
  slug: codeartifact-copy-package-versions-request
- name: CopyPackageVersionsResult
  property_count: 2
  slug: codeartifact-copy-package-versions-result
- name: CreateDomainRequest
  property_count: 2
  slug: codeartifact-create-domain-request
- name: CreateDomainResult
  property_count: 1
  slug: codeartifact-create-domain-result
- name: CreateRepositoryRequest
  property_count: 3
  slug: codeartifact-create-repository-request
- name: CreateRepositoryResult
  property_count: 1
  slug: codeartifact-create-repository-result
- name: DeleteDomainPermissionsPolicyRequest
  property_count: 0
  slug: codeartifact-delete-domain-permissions-policy-request
- name: DeleteDomainPermissionsPolicyResult
  property_count: 1
  slug: codeartifact-delete-domain-permissions-policy-result
- name: DeleteDomainRequest
  property_count: 0
  slug: codeartifact-delete-domain-request
- name: DeleteDomainResult
  property_count: 1
  slug: codeartifact-delete-domain-result
- name: DeletePackageRequest
  property_count: 0
  slug: codeartifact-delete-package-request
- name: DeletePackageResult
  property_count: 1
  slug: codeartifact-delete-package-result
- name: DeletePackageVersionsRequest
  property_count: 2
  slug: codeartifact-delete-package-versions-request
- name: DeletePackageVersionsResult
  property_count: 2
  slug: codeartifact-delete-package-versions-result
- name: DeleteRepositoryPermissionsPolicyRequest
  property_count: 0
  slug: codeartifact-delete-repository-permissions-policy-request
- name: DeleteRepositoryPermissionsPolicyResult
  property_count: 1
  slug: codeartifact-delete-repository-permissions-policy-result
- name: DeleteRepositoryRequest
  property_count: 0
  slug: codeartifact-delete-repository-request
- name: DeleteRepositoryResult
  property_count: 1
  slug: codeartifact-delete-repository-result
- name: DescribeDomainRequest
  property_count: 0
  slug: codeartifact-describe-domain-request
- name: DescribeDomainResult
  property_count: 1
  slug: codeartifact-describe-domain-result
- name: DescribePackageRequest
  property_count: 0
  slug: codeartifact-describe-package-request
- name: DescribePackageResult
  property_count: 1
  slug: codeartifact-describe-package-result
- name: DescribePackageVersionRequest
  property_count: 0
  slug: codeartifact-describe-package-version-request
- name: DescribePackageVersionResult
  property_count: 1
  slug: codeartifact-describe-package-version-result
- name: DescribeRepositoryRequest
  property_count: 0
  slug: codeartifact-describe-repository-request
- name: DescribeRepositoryResult
  property_count: 1
  slug: codeartifact-describe-repository-result
- name: Description
  property_count: 0
  slug: codeartifact-description
- name: DisassociateExternalConnectionRequest
  property_count: 0
  slug: codeartifact-disassociate-external-connection-request
- name: DisassociateExternalConnectionResult
  property_count: 1
  slug: codeartifact-disassociate-external-connection-result
- name: DisposePackageVersionsRequest
  property_count: 3
  slug: codeartifact-dispose-package-versions-request
- name: DisposePackageVersionsResult
  property_count: 2
  slug: codeartifact-dispose-package-versions-result
- name: DomainDescription
  property_count: 9
  slug: codeartifact-domain-description
- name: DomainEntryPoint
  property_count: 2
  slug: codeartifact-domain-entry-point
- name: DomainName
  property_count: 0
  slug: codeartifact-domain-name
- name: DomainStatus
  property_count: 0
  slug: codeartifact-domain-status
- name: DomainSummaryList
  property_count: 0
  slug: codeartifact-domain-summary-list
- name: DomainSummary
  property_count: 6
  slug: codeartifact-domain-summary
- name: ErrorMessage
  property_count: 0
  slug: codeartifact-error-message
- name: ExternalConnectionName
  property_count: 0
  slug: codeartifact-external-connection-name
- name: ExternalConnectionStatus
  property_count: 0
  slug: codeartifact-external-connection-status
- name: GetAuthorizationTokenRequest
  property_count: 0
  slug: codeartifact-get-authorization-token-request
- name: GetAuthorizationTokenResult
  property_count: 2
  slug: codeartifact-get-authorization-token-result
- name: GetDomainPermissionsPolicyRequest
  property_count: 0
  slug: codeartifact-get-domain-permissions-policy-request
- name: GetDomainPermissionsPolicyResult
  property_count: 1
  slug: codeartifact-get-domain-permissions-policy-result
- name: GetPackageVersionAssetRequest
  property_count: 0
  slug: codeartifact-get-package-version-asset-request
- name: GetPackageVersionAssetResult
  property_count: 1
  slug: codeartifact-get-package-version-asset-result
- name: GetPackageVersionReadmeRequest
  property_count: 0
  slug: codeartifact-get-package-version-readme-request
- name: GetPackageVersionReadmeResult
  property_count: 6
  slug: codeartifact-get-package-version-readme-result
- name: GetRepositoryEndpointRequest
  property_count: 0
  slug: codeartifact-get-repository-endpoint-request
- name: GetRepositoryEndpointResult
  property_count: 1
  slug: codeartifact-get-repository-endpoint-result
- name: GetRepositoryPermissionsPolicyRequest
  property_count: 0
  slug: codeartifact-get-repository-permissions-policy-request
- name: GetRepositoryPermissionsPolicyResult
  property_count: 1
  slug: codeartifact-get-repository-permissions-policy-result
- name: HashAlgorithm
  property_count: 0
  slug: codeartifact-hash-algorithm
- name: HashValue
  property_count: 0
  slug: codeartifact-hash-value
- name: Integer
  property_count: 0
  slug: codeartifact-integer
- name: LicenseInfoList
  property_count: 0
  slug: codeartifact-license-info-list
- name: LicenseInfo
  property_count: 2
  slug: codeartifact-license-info
- name: ListDomainsMaxResults
  property_count: 0
  slug: codeartifact-list-domains-max-results
- name: ListDomainsRequest
  property_count: 2
  slug: codeartifact-list-domains-request
- name: ListDomainsResult
  property_count: 2
  slug: codeartifact-list-domains-result
- name: ListPackageVersionAssetsMaxResults
  property_count: 0
  slug: codeartifact-list-package-version-assets-max-results
- name: ListPackageVersionAssetsRequest
  property_count: 0
  slug: codeartifact-list-package-version-assets-request
- name: ListPackageVersionAssetsResult
  property_count: 7
  slug: codeartifact-list-package-version-assets-result
- name: ListPackageVersionDependenciesRequest
  property_count: 0
  slug: codeartifact-list-package-version-dependencies-request
- name: ListPackageVersionDependenciesResult
  property_count: 7
  slug: codeartifact-list-package-version-dependencies-result
- name: ListPackageVersionsMaxResults
  property_count: 0
  slug: codeartifact-list-package-versions-max-results
- name: ListPackageVersionsRequest
  property_count: 0
  slug: codeartifact-list-package-versions-request
- name: ListPackageVersionsResult
  property_count: 6
  slug: codeartifact-list-package-versions-result
- name: ListPackagesMaxResults
  property_count: 0
  slug: codeartifact-list-packages-max-results
- name: ListPackagesRequest
  property_count: 0
  slug: codeartifact-list-packages-request
- name: ListPackagesResult
  property_count: 2
  slug: codeartifact-list-packages-result
- name: ListRepositoriesInDomainMaxResults
  property_count: 0
  slug: codeartifact-list-repositories-in-domain-max-results
- name: ListRepositoriesInDomainRequest
  property_count: 0
  slug: codeartifact-list-repositories-in-domain-request
- name: ListRepositoriesInDomainResult
  property_count: 2
  slug: codeartifact-list-repositories-in-domain-result
- name: ListRepositoriesMaxResults
  property_count: 0
  slug: codeartifact-list-repositories-max-results
- name: ListRepositoriesRequest
  property_count: 0
  slug: codeartifact-list-repositories-request
- name: ListRepositoriesResult
  property_count: 2
  slug: codeartifact-list-repositories-result
- name: ListTagsForResourceRequest
  property_count: 0
  slug: codeartifact-list-tags-for-resource-request
- name: ListTagsForResourceResult
  property_count: 1
  slug: codeartifact-list-tags-for-resource-result
- name: LongOptional
  property_count: 0
  slug: codeartifact-long-optional
- name: Long
  property_count: 0
  slug: codeartifact-long
- name: PackageDependencyList
  property_count: 0
  slug: codeartifact-package-dependency-list
- name: PackageDependency
  property_count: 4
  slug: codeartifact-package-dependency
- name: PackageDescription
  property_count: 4
  slug: codeartifact-package-description
- name: PackageFormat
  property_count: 0
  slug: codeartifact-package-format
- name: PackageName
  property_count: 0
  slug: codeartifact-package-name
- name: PackageNamespace
  property_count: 0
  slug: codeartifact-package-namespace
- name: PackageOriginConfiguration
  property_count: 1
  slug: codeartifact-package-origin-configuration
- name: PackageOriginRestrictions
  property_count: 2
  slug: codeartifact-package-origin-restrictions
- name: PackageSummaryList
  property_count: 0
  slug: codeartifact-package-summary-list
- name: PackageSummary
  property_count: 4
  slug: codeartifact-package-summary
- name: PackageVersionDescription
  property_count: 13
  slug: codeartifact-package-version-description
- name: PackageVersionErrorCode
  property_count: 0
  slug: codeartifact-package-version-error-code
- name: PackageVersionErrorMap
  property_count: 0
  slug: codeartifact-package-version-error-map
- name: PackageVersionError
  property_count: 2
  slug: codeartifact-package-version-error
- name: PackageVersionList
  property_count: 0
  slug: codeartifact-package-version-list
- name: PackageVersionOrigin
  property_count: 2
  slug: codeartifact-package-version-origin
- name: PackageVersionOriginType
  property_count: 0
  slug: codeartifact-package-version-origin-type
- name: PackageVersionRevisionMap
  property_count: 0
  slug: codeartifact-package-version-revision-map
- name: PackageVersionRevision
  property_count: 0
  slug: codeartifact-package-version-revision
- name: PackageVersion
  property_count: 0
  slug: codeartifact-package-version
- name: PackageVersionSortType
  property_count: 0
  slug: codeartifact-package-version-sort-type
- name: PackageVersionStatus
  property_count: 0
  slug: codeartifact-package-version-status
- name: PackageVersionSummaryList
  property_count: 0
  slug: codeartifact-package-version-summary-list
- name: PackageVersionSummary
  property_count: 4
  slug: codeartifact-package-version-summary
- name: PaginationToken
  property_count: 0
  slug: codeartifact-pagination-token
- name: PolicyDocument
  property_count: 0
  slug: codeartifact-policy-document
- name: PolicyRevision
  property_count: 0
  slug: codeartifact-policy-revision
- name: PublishPackageVersionRequest
  property_count: 1
  slug: codeartifact-publish-package-version-request
- name: PublishPackageVersionResult
  property_count: 7
  slug: codeartifact-publish-package-version-result
- name: PutDomainPermissionsPolicyRequest
  property_count: 4
  slug: codeartifact-put-domain-permissions-policy-request
- name: PutDomainPermissionsPolicyResult
  property_count: 1
  slug: codeartifact-put-domain-permissions-policy-result
- name: PutPackageOriginConfigurationRequest
  property_count: 1
  slug: codeartifact-put-package-origin-configuration-request
- name: PutPackageOriginConfigurationResult
  property_count: 1
  slug: codeartifact-put-package-origin-configuration-result
- name: PutRepositoryPermissionsPolicyRequest
  property_count: 2
  slug: codeartifact-put-repository-permissions-policy-request
- name: PutRepositoryPermissionsPolicyResult
  property_count: 1
  slug: codeartifact-put-repository-permissions-policy-result
- name: RepositoryDescription
  property_count: 9
  slug: codeartifact-repository-description
- name: RepositoryExternalConnectionInfoList
  property_count: 0
  slug: codeartifact-repository-external-connection-info-list
- name: RepositoryExternalConnectionInfo
  property_count: 3
  slug: codeartifact-repository-external-connection-info
- name: RepositoryName
  property_count: 0
  slug: codeartifact-repository-name
- name: RepositorySummaryList
  property_count: 0
  slug: codeartifact-repository-summary-list
- name: RepositorySummary
  property_count: 7
  slug: codeartifact-repository-summary
- name: ResourcePolicy
  property_count: 3
  slug: codeartifact-resource-policy
- name: SHA256
  property_count: 0
  slug: codeartifact-sha256
- name: String
  property_count: 0
  slug: codeartifact-string
- name: String255
  property_count: 0
  slug: codeartifact-string255
- name: SuccessfulPackageVersionInfoMap
  property_count: 0
  slug: codeartifact-successful-package-version-info-map
- name: SuccessfulPackageVersionInfo
  property_count: 2
  slug: codeartifact-successful-package-version-info
- name: TagKeyList
  property_count: 0
  slug: codeartifact-tag-key-list
- name: TagKey
  property_count: 0
  slug: codeartifact-tag-key
- name: TagList
  property_count: 0
  slug: codeartifact-tag-list
- name: TagResourceRequest
  property_count: 1
  slug: codeartifact-tag-resource-request
- name: TagResourceResult
  property_count: 0
  slug: codeartifact-tag-resource-result
- name: Tag
  property_count: 2
  slug: codeartifact-tag
- name: TagValue
  property_count: 0
  slug: codeartifact-tag-value
- name: Timestamp
  property_count: 0
  slug: codeartifact-timestamp
- name: UntagResourceRequest
  property_count: 1
  slug: codeartifact-untag-resource-request
- name: UntagResourceResult
  property_count: 0
  slug: codeartifact-untag-resource-result
- name: UpdatePackageVersionsStatusRequest
  property_count: 4
  slug: codeartifact-update-package-versions-status-request
- name: UpdatePackageVersionsStatusResult
  property_count: 2
  slug: codeartifact-update-package-versions-status-result
- name: UpdateRepositoryRequest
  property_count: 2
  slug: codeartifact-update-repository-request
- name: UpdateRepositoryResult
  property_count: 1
  slug: codeartifact-update-repository-result
- name: UpstreamRepositoryInfoList
  property_count: 0
  slug: codeartifact-upstream-repository-info-list
- name: UpstreamRepositoryInfo
  property_count: 1
  slug: codeartifact-upstream-repository-info
- name: UpstreamRepositoryList
  property_count: 0
  slug: codeartifact-upstream-repository-list
- name: UpstreamRepository
  property_count: 1
  slug: codeartifact-upstream-repository
json_structures:
- name: Codeartifact Account Id Structure
  property_count: 0
  slug: codeartifact-account-id-structure
- name: Codeartifact Allow Publish Structure
  property_count: 0
  slug: codeartifact-allow-publish-structure
- name: Codeartifact Allow Upstream Structure
  property_count: 0
  slug: codeartifact-allow-upstream-structure
- name: Codeartifact Arn Structure
  property_count: 0
  slug: codeartifact-arn-structure
- name: Codeartifact Asset Hashes Structure
  property_count: 0
  slug: codeartifact-asset-hashes-structure
- name: Codeartifact Asset Name Structure
  property_count: 0
  slug: codeartifact-asset-name-structure
- name: Codeartifact Asset Structure
  property_count: 0
  slug: codeartifact-asset-structure
- name: Codeartifact Asset Summary List Structure
  property_count: 0
  slug: codeartifact-asset-summary-list-structure
- name: Codeartifact Asset Summary Structure
  property_count: 3
  slug: codeartifact-asset-summary-structure
- name: Codeartifact Associate External Connection Request Structure
  property_count: 0
  slug: codeartifact-associate-external-connection-request-structure
- name: Codeartifact Associate External Connection Result Structure
  property_count: 1
  slug: codeartifact-associate-external-connection-result-structure
- name: Codeartifact Authorization Token Duration Seconds Structure
  property_count: 0
  slug: codeartifact-authorization-token-duration-seconds-structure
- name: Codeartifact Boolean Optional Structure
  property_count: 0
  slug: codeartifact-boolean-optional-structure
- name: Codeartifact Copy Package Versions Request Structure
  property_count: 4
  slug: codeartifact-copy-package-versions-request-structure
- name: Codeartifact Copy Package Versions Result Structure
  property_count: 2
  slug: codeartifact-copy-package-versions-result-structure
- name: Codeartifact Create Domain Request Structure
  property_count: 2
  slug: codeartifact-create-domain-request-structure
- name: Codeartifact Create Domain Result Structure
  property_count: 1
  slug: codeartifact-create-domain-result-structure
- name: Codeartifact Create Repository Request Structure
  property_count: 3
  slug: codeartifact-create-repository-request-structure
- name: Codeartifact Create Repository Result Structure
  property_count: 1
  slug: codeartifact-create-repository-result-structure
- name: Codeartifact Delete Domain Permissions Policy Request Structure
  property_count: 0
  slug: codeartifact-delete-domain-permissions-policy-request-structure
- name: Codeartifact Delete Domain Permissions Policy Result Structure
  property_count: 1
  slug: codeartifact-delete-domain-permissions-policy-result-structure
- name: Codeartifact Delete Domain Request Structure
  property_count: 0
  slug: codeartifact-delete-domain-request-structure
- name: Codeartifact Delete Domain Result Structure
  property_count: 1
  slug: codeartifact-delete-domain-result-structure
- name: Codeartifact Delete Package Request Structure
  property_count: 0
  slug: codeartifact-delete-package-request-structure
- name: Codeartifact Delete Package Result Structure
  property_count: 1
  slug: codeartifact-delete-package-result-structure
- name: Codeartifact Delete Package Versions Request Structure
  property_count: 2
  slug: codeartifact-delete-package-versions-request-structure
- name: Codeartifact Delete Package Versions Result Structure
  property_count: 2
  slug: codeartifact-delete-package-versions-result-structure
- name: Codeartifact Delete Repository Permissions Policy Request Structure
  property_count: 0
  slug: codeartifact-delete-repository-permissions-policy-request-structure
- name: Codeartifact Delete Repository Permissions Policy Result Structure
  property_count: 1
  slug: codeartifact-delete-repository-permissions-policy-result-structure
- name: Codeartifact Delete Repository Request Structure
  property_count: 0
  slug: codeartifact-delete-repository-request-structure
- name: Codeartifact Delete Repository Result Structure
  property_count: 1
  slug: codeartifact-delete-repository-result-structure
- name: Codeartifact Describe Domain Request Structure
  property_count: 0
  slug: codeartifact-describe-domain-request-structure
- name: Codeartifact Describe Domain Result Structure
  property_count: 1
  slug: codeartifact-describe-domain-result-structure
- name: Codeartifact Describe Package Request Structure
  property_count: 0
  slug: codeartifact-describe-package-request-structure
- name: Codeartifact Describe Package Result Structure
  property_count: 1
  slug: codeartifact-describe-package-result-structure
- name: Codeartifact Describe Package Version Request Structure
  property_count: 0
  slug: codeartifact-describe-package-version-request-structure
- name: Codeartifact Describe Package Version Result Structure
  property_count: 1
  slug: codeartifact-describe-package-version-result-structure
- name: Codeartifact Describe Repository Request Structure
  property_count: 0
  slug: codeartifact-describe-repository-request-structure
- name: Codeartifact Describe Repository Result Structure
  property_count: 1
  slug: codeartifact-describe-repository-result-structure
- name: Codeartifact Description Structure
  property_count: 0
  slug: codeartifact-description-structure
- name: Codeartifact Disassociate External Connection Request Structure
  property_count: 0
  slug: codeartifact-disassociate-external-connection-request-structure
- name: Codeartifact Disassociate External Connection Result Structure
  property_count: 1
  slug: codeartifact-disassociate-external-connection-result-structure
- name: Codeartifact Dispose Package Versions Request Structure
  property_count: 3
  slug: codeartifact-dispose-package-versions-request-structure
- name: Codeartifact Dispose Package Versions Result Structure
  property_count: 2
  slug: codeartifact-dispose-package-versions-result-structure
- name: Codeartifact Domain Description Structure
  property_count: 9
  slug: codeartifact-domain-description-structure
- name: Codeartifact Domain Entry Point Structure
  property_count: 2
  slug: codeartifact-domain-entry-point-structure
- name: Codeartifact Domain Name Structure
  property_count: 0
  slug: codeartifact-domain-name-structure
- name: Codeartifact Domain Status Structure
  property_count: 0
  slug: codeartifact-domain-status-structure
- name: Codeartifact Domain Summary List Structure
  property_count: 0
  slug: codeartifact-domain-summary-list-structure
- name: Codeartifact Domain Summary Structure
  property_count: 6
  slug: codeartifact-domain-summary-structure
- name: Codeartifact Error Message Structure
  property_count: 0
  slug: codeartifact-error-message-structure
- name: Codeartifact External Connection Name Structure
  property_count: 0
  slug: codeartifact-external-connection-name-structure
- name: Codeartifact External Connection Status Structure
  property_count: 0
  slug: codeartifact-external-connection-status-structure
- name: Codeartifact Get Authorization Token Request Structure
  property_count: 0
  slug: codeartifact-get-authorization-token-request-structure
- name: Codeartifact Get Authorization Token Result Structure
  property_count: 2
  slug: codeartifact-get-authorization-token-result-structure
- name: Codeartifact Get Domain Permissions Policy Request Structure
  property_count: 0
  slug: codeartifact-get-domain-permissions-policy-request-structure
- name: Codeartifact Get Domain Permissions Policy Result Structure
  property_count: 1
  slug: codeartifact-get-domain-permissions-policy-result-structure
- name: Codeartifact Get Package Version Asset Request Structure
  property_count: 0
  slug: codeartifact-get-package-version-asset-request-structure
- name: Codeartifact Get Package Version Asset Result Structure
  property_count: 1
  slug: codeartifact-get-package-version-asset-result-structure
- name: Codeartifact Get Package Version Readme Request Structure
  property_count: 0
  slug: codeartifact-get-package-version-readme-request-structure
- name: Codeartifact Get Package Version Readme Result Structure
  property_count: 5
  slug: codeartifact-get-package-version-readme-result-structure
- name: Codeartifact Get Repository Endpoint Request Structure
  property_count: 0
  slug: codeartifact-get-repository-endpoint-request-structure
- name: Codeartifact Get Repository Endpoint Result Structure
  property_count: 1
  slug: codeartifact-get-repository-endpoint-result-structure
- name: Codeartifact Get Repository Permissions Policy Request Structure
  property_count: 0
  slug: codeartifact-get-repository-permissions-policy-request-structure
- name: Codeartifact Get Repository Permissions Policy Result Structure
  property_count: 1
  slug: codeartifact-get-repository-permissions-policy-result-structure
- name: Codeartifact Hash Algorithm Structure
  property_count: 0
  slug: codeartifact-hash-algorithm-structure
- name: Codeartifact Hash Value Structure
  property_count: 0
  slug: codeartifact-hash-value-structure
- name: Codeartifact Integer Structure
  property_count: 0
  slug: codeartifact-integer-structure
- name: Codeartifact License Info List Structure
  property_count: 0
  slug: codeartifact-license-info-list-structure
- name: Codeartifact License Info Structure
  property_count: 2
  slug: codeartifact-license-info-structure
- name: Codeartifact List Domains Max Results Structure
  property_count: 0
  slug: codeartifact-list-domains-max-results-structure
- name: Codeartifact List Domains Request Structure
  property_count: 2
  slug: codeartifact-list-domains-request-structure
- name: Codeartifact List Domains Result Structure
  property_count: 2
  slug: codeartifact-list-domains-result-structure
- name: Codeartifact List Package Version Assets Max Results Structure
  property_count: 0
  slug: codeartifact-list-package-version-assets-max-results-structure
- name: Codeartifact List Package Version Assets Request Structure
  property_count: 0
  slug: codeartifact-list-package-version-assets-request-structure
- name: Codeartifact List Package Version Assets Result Structure
  property_count: 6
  slug: codeartifact-list-package-version-assets-result-structure
- name: Codeartifact List Package Version Dependencies Request Structure
  property_count: 0
  slug: codeartifact-list-package-version-dependencies-request-structure
- name: Codeartifact List Package Version Dependencies Result Structure
  property_count: 6
  slug: codeartifact-list-package-version-dependencies-result-structure
- name: Codeartifact List Package Versions Max Results Structure
  property_count: 0
  slug: codeartifact-list-package-versions-max-results-structure
- name: Codeartifact List Package Versions Request Structure
  property_count: 0
  slug: codeartifact-list-package-versions-request-structure
- name: Codeartifact List Package Versions Result Structure
  property_count: 5
  slug: codeartifact-list-package-versions-result-structure
- name: Codeartifact List Packages Max Results Structure
  property_count: 0
  slug: codeartifact-list-packages-max-results-structure
- name: Codeartifact List Packages Request Structure
  property_count: 0
  slug: codeartifact-list-packages-request-structure
- name: Codeartifact List Packages Result Structure
  property_count: 2
  slug: codeartifact-list-packages-result-structure
- name: Codeartifact List Repositories In Domain Max Results Structure
  property_count: 0
  slug: codeartifact-list-repositories-in-domain-max-results-structure
- name: Codeartifact List Repositories In Domain Request Structure
  property_count: 0
  slug: codeartifact-list-repositories-in-domain-request-structure
- name: Codeartifact List Repositories In Domain Result Structure
  property_count: 2
  slug: codeartifact-list-repositories-in-domain-result-structure
- name: Codeartifact List Repositories Max Results Structure
  property_count: 0
  slug: codeartifact-list-repositories-max-results-structure
- name: Codeartifact List Repositories Request Structure
  property_count: 0
  slug: codeartifact-list-repositories-request-structure
- name: Codeartifact List Repositories Result Structure
  property_count: 2
  slug: codeartifact-list-repositories-result-structure
- name: Codeartifact List Tags For Resource Request Structure
  property_count: 0
  slug: codeartifact-list-tags-for-resource-request-structure
- name: Codeartifact List Tags For Resource Result Structure
  property_count: 1
  slug: codeartifact-list-tags-for-resource-result-structure
- name: Codeartifact Long Optional Structure
  property_count: 0
  slug: codeartifact-long-optional-structure
- name: Codeartifact Long Structure
  property_count: 0
  slug: codeartifact-long-structure
- name: Codeartifact Package Dependency List Structure
  property_count: 0
  slug: codeartifact-package-dependency-list-structure
- name: Codeartifact Package Dependency Structure
  property_count: 4
  slug: codeartifact-package-dependency-structure
- name: Codeartifact Package Description Structure
  property_count: 3
  slug: codeartifact-package-description-structure
- name: Codeartifact Package Format Structure
  property_count: 0
  slug: codeartifact-package-format-structure
- name: Codeartifact Package Name Structure
  property_count: 0
  slug: codeartifact-package-name-structure
- name: Codeartifact Package Namespace Structure
  property_count: 0
  slug: codeartifact-package-namespace-structure
- name: Codeartifact Package Origin Configuration Structure
  property_count: 1
  slug: codeartifact-package-origin-configuration-structure
- name: Codeartifact Package Origin Restrictions Structure
  property_count: 2
  slug: codeartifact-package-origin-restrictions-structure
- name: Codeartifact Package Summary List Structure
  property_count: 0
  slug: codeartifact-package-summary-list-structure
- name: Codeartifact Package Summary Structure
  property_count: 3
  slug: codeartifact-package-summary-structure
- name: Codeartifact Package Version Description Structure
  property_count: 12
  slug: codeartifact-package-version-description-structure
- name: Codeartifact Package Version Error Code Structure
  property_count: 0
  slug: codeartifact-package-version-error-code-structure
- name: Codeartifact Package Version Error Map Structure
  property_count: 0
  slug: codeartifact-package-version-error-map-structure
- name: Codeartifact Package Version Error Structure
  property_count: 2
  slug: codeartifact-package-version-error-structure
- name: Codeartifact Package Version List Structure
  property_count: 0
  slug: codeartifact-package-version-list-structure
- name: Codeartifact Package Version Origin Structure
  property_count: 2
  slug: codeartifact-package-version-origin-structure
- name: Codeartifact Package Version Origin Type Structure
  property_count: 0
  slug: codeartifact-package-version-origin-type-structure
- name: Codeartifact Package Version Revision Map Structure
  property_count: 0
  slug: codeartifact-package-version-revision-map-structure
- name: Codeartifact Package Version Revision Structure
  property_count: 0
  slug: codeartifact-package-version-revision-structure
- name: Codeartifact Package Version Sort Type Structure
  property_count: 0
  slug: codeartifact-package-version-sort-type-structure
- name: Codeartifact Package Version Status Structure
  property_count: 0
  slug: codeartifact-package-version-status-structure
- name: Codeartifact Package Version Structure
  property_count: 0
  slug: codeartifact-package-version-structure
- name: Codeartifact Package Version Summary List Structure
  property_count: 0
  slug: codeartifact-package-version-summary-list-structure
- name: Codeartifact Package Version Summary Structure
  property_count: 4
  slug: codeartifact-package-version-summary-structure
- name: Codeartifact Pagination Token Structure
  property_count: 0
  slug: codeartifact-pagination-token-structure
- name: Codeartifact Policy Document Structure
  property_count: 0
  slug: codeartifact-policy-document-structure
- name: Codeartifact Policy Revision Structure
  property_count: 0
  slug: codeartifact-policy-revision-structure
- name: Codeartifact Publish Package Version Request Structure
  property_count: 1
  slug: codeartifact-publish-package-version-request-structure
- name: Codeartifact Publish Package Version Result Structure
  property_count: 6
  slug: codeartifact-publish-package-version-result-structure
- name: Codeartifact Put Domain Permissions Policy Request Structure
  property_count: 4
  slug: codeartifact-put-domain-permissions-policy-request-structure
- name: Codeartifact Put Domain Permissions Policy Result Structure
  property_count: 1
  slug: codeartifact-put-domain-permissions-policy-result-structure
- name: Codeartifact Put Package Origin Configuration Request Structure
  property_count: 1
  slug: codeartifact-put-package-origin-configuration-request-structure
- name: Codeartifact Put Package Origin Configuration Result Structure
  property_count: 1
  slug: codeartifact-put-package-origin-configuration-result-structure
- name: Codeartifact Put Repository Permissions Policy Request Structure
  property_count: 2
  slug: codeartifact-put-repository-permissions-policy-request-structure
- name: Codeartifact Put Repository Permissions Policy Result Structure
  property_count: 1
  slug: codeartifact-put-repository-permissions-policy-result-structure
- name: Codeartifact Repository Description Structure
  property_count: 9
  slug: codeartifact-repository-description-structure
- name: Codeartifact Repository External Connection Info List Structure
  property_count: 0
  slug: codeartifact-repository-external-connection-info-list-structure
- name: Codeartifact Repository External Connection Info Structure
  property_count: 3
  slug: codeartifact-repository-external-connection-info-structure
- name: Codeartifact Repository Name Structure
  property_count: 0
  slug: codeartifact-repository-name-structure
- name: Codeartifact Repository Summary List Structure
  property_count: 0
  slug: codeartifact-repository-summary-list-structure
- name: Codeartifact Repository Summary Structure
  property_count: 7
  slug: codeartifact-repository-summary-structure
- name: Codeartifact Resource Policy Structure
  property_count: 3
  slug: codeartifact-resource-policy-structure
- name: Codeartifact Sha256 Structure
  property_count: 0
  slug: codeartifact-sha256-structure
- name: Codeartifact String Structure
  property_count: 0
  slug: codeartifact-string-structure
- name: Codeartifact String255 Structure
  property_count: 0
  slug: codeartifact-string255-structure
- name: Codeartifact Successful Package Version Info Map Structure
  property_count: 0
  slug: codeartifact-successful-package-version-info-map-structure
- name: Codeartifact Successful Package Version Info Structure
  property_count: 2
  slug: codeartifact-successful-package-version-info-structure
- name: Codeartifact Tag Key List Structure
  property_count: 0
  slug: codeartifact-tag-key-list-structure
- name: Codeartifact Tag Key Structure
  property_count: 0
  slug: codeartifact-tag-key-structure
- name: Codeartifact Tag List Structure
  property_count: 0
  slug: codeartifact-tag-list-structure
- name: Codeartifact Tag Resource Request Structure
  property_count: 1
  slug: codeartifact-tag-resource-request-structure
- name: Codeartifact Tag Resource Result Structure
  property_count: 0
  slug: codeartifact-tag-resource-result-structure
- name: Codeartifact Tag Structure
  property_count: 2
  slug: codeartifact-tag-structure
- name: Codeartifact Tag Value Structure
  property_count: 0
  slug: codeartifact-tag-value-structure
- name: Codeartifact Timestamp Structure
  property_count: 0
  slug: codeartifact-timestamp-structure
- name: Codeartifact Untag Resource Request Structure
  property_count: 1
  slug: codeartifact-untag-resource-request-structure
- name: Codeartifact Untag Resource Result Structure
  property_count: 0
  slug: codeartifact-untag-resource-result-structure
- name: Codeartifact Update Package Versions Status Request Structure
  property_count: 4
  slug: codeartifact-update-package-versions-status-request-structure
- name: Codeartifact Update Package Versions Status Result Structure
  property_count: 2
  slug: codeartifact-update-package-versions-status-result-structure
- name: Codeartifact Update Repository Request Structure
  property_count: 2
  slug: codeartifact-update-repository-request-structure
- name: Codeartifact Update Repository Result Structure
  property_count: 1
  slug: codeartifact-update-repository-result-structure
- name: Codeartifact Upstream Repository Info List Structure
  property_count: 0
  slug: codeartifact-upstream-repository-info-list-structure
- name: Codeartifact Upstream Repository Info Structure
  property_count: 1
  slug: codeartifact-upstream-repository-info-structure
- name: Codeartifact Upstream Repository List Structure
  property_count: 0
  slug: codeartifact-upstream-repository-list-structure
- name: Codeartifact Upstream Repository Structure
  property_count: 1
  slug: codeartifact-upstream-repository-structure
jsonld:
- class_count: 106
  name: Amazon Codeartifact Context
  property_count: 76
  slug: amazon-codeartifact-context
layout: provider
modified: '2026-09-16'
name: Amazon CodeArtifact
nav: Providers
network: true
overview: 'Amazon CodeArtifact is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Domain API, Domains API, Package API, and 9 more. Tagged areas include Amazon, Amazon Web Services, Artifact Repository, Package Management, and DevOps.


  The Amazon CodeArtifact catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CodeArtifact''s developer surface includes CLI, support, authentication, getting-started guide, pricing, developer console, developer portal, and 46 more developer resources.'
plans:
- name: Amazon CodeArtifact Plans Pricing
  plan_count: 0
  slug: amazon-codeartifact-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 10
  name: Amazon CodeArtifact Rate Limits
  slug: amazon-codeartifact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CodeArtifact — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-codeartifact-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon CodeArtifact API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: amazon-codeartifact-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Amazon CodeArtifact API Rules
  rule_count: 27
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 13
  slug: amazon-codeartifact-spectral-rules
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.95
  coverage:
    artifact_dirs: 47
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 82.5
    developer_ergonomics: 82.0
    discoverability: 80.4
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-codeartifact/amazon-codeartifact-2026-07-25T195952.png
security:
- kind: authentication
  name: Amazon CodeArtifact Authentication
  slug: amazon-codeartifact-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CodeArtifact Domain Security
  slug: amazon-codeartifact-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CodeArtifact Vulnerability Disclosure
  slug: amazon-codeartifact-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CodeArtifact Trust Center
  slug: amazon-codeartifact-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: audit-repository-packages
  slug: amazon-codeartifact-audit-repository-packages
  url: https://artifacts.apis.io/amazon-codeartifact/skills/amazon-codeartifact-audit-repository-packages.md
- name: publish-and-promote-package-version
  slug: amazon-codeartifact-publish-and-promote-package-version
  url: https://artifacts.apis.io/amazon-codeartifact/skills/amazon-codeartifact-publish-and-promote-package-version.md
slug: amazon-codeartifact
tags:
- Amazon
- Amazon Web Services
- Artifact Repository
- Package Management
- DevOps
- Software Supply Chain
- npm
- Maven
- PyPI
- NuGet
- Developer Tools
use_cases:
- description: Share proprietary software components and internal libraries between multiple applications and development teams within an organization without managing your own artifact storage infrastructure.
  name: Internal Package Distribution
- description: Proxy and cache open-source packages from public registries to ensure build reproducibility and availability even when upstream registries experience downtime.
  name: Open-Source Dependency Caching
- description: Control which packages developers can use with package origin controls to protect against dependency confusion and substitution attacks.
  name: Software Supply Chain Security
- description: Apply organizational policies across multiple repositories in a domain and audit package consumption across development teams using CloudTrail and EventBridge.
  name: Multi-Team Package Governance
- description: Integrate with CI/CD systems using native package manager support (npm, Maven, pip, NuGet) to fetch and publish packages as part of automated build and release workflows.
  name: CI/CD Pipeline Integration
website: https://aws.amazon.com/codeartifact/
---
