---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Amazon EKS Agentic Access
  operation_count: 71
  slug: amazon-eks-agentic-access
  summary_line: 71 operations · 41 acting
api_count: 14
apis:
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing EKS clusters
  name: Amazon EKS Clusters API
  phrasing_intents:
  - id: CreateCluster
    intent: Create an EKS cluster
    question: How do I create a new Amazon EKS cluster?
  - id: ListClusters
    intent: List EKS clusters
    question: Which Amazon EKS clusters exist in my account?
  - id: DeleteCluster
    intent: Delete an EKS cluster
    question: How do I delete an EKS cluster?
  - id: DescribeCluster
    intent: Describe an EKS cluster
    question: What is the API server endpoint and certificate authority for my EKS cluster?
  phrasing_ops: 4
  slug: amazon-eks-clusters-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing EKS Fargate profiles
  name: Amazon EKS Fargate Profiles API
  phrasing_intents:
  - id: CreateFargateProfile
    intent: Create a Fargate profile
    question: How do I let Fargate run my EKS pods?
  - id: ListFargateProfiles
    intent: List Fargate profiles in a cluster
    question: Which Fargate profiles are set up on my EKS cluster?
  - id: DeleteFargateProfile
    intent: Delete a Fargate profile
    question: What happens to Fargate pods when I delete their profile?
  - id: DescribeFargateProfile
    intent: Describe a Fargate profile
    question: What selectors and subnets does a Fargate profile use?
  phrasing_ops: 4
  slug: amazon-eks-fargate-profiles-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing EKS managed node groups
  name: Amazon EKS Node Groups API
  phrasing_intents:
  - id: CreateNodegroup
    intent: Create a managed node group
    question: How do I add managed nodes to an EKS cluster?
  - id: ListNodegroups
    intent: List managed node groups in a cluster
    question: Which managed node groups are attached to my EKS cluster?
  - id: DeleteNodegroup
    intent: Delete a managed node group
    question: How do I remove a managed node group from a cluster?
  - id: DescribeNodegroup
    intent: Describe a managed node group
    question: What instance type and scaling settings does a node group use?
  phrasing_ops: 4
  slug: amazon-eks-node-groups-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing EKS add-ons
  name: Amazon EKS Add Ons API
  phrasing_intents:
  - id: CreateAddon
    intent: Install an add-on on a cluster
    question: How do I install an add-on like CoreDNS on my EKS cluster?
  - id: ListAddons
    intent: List add-ons installed on a cluster
    question: Which add-ons are installed on my EKS cluster?
  - id: DeleteAddon
    intent: Remove an add-on from a cluster
    question: How do I uninstall an add-on from my EKS cluster?
  - id: DescribeAddon
    intent: Get details of an add-on on a cluster
    question: What version and status is a particular add-on on my cluster?
  - id: DescribeAddonConfiguration
    intent: Get an add-on's configuration schema
    question: What configuration values does an add-on accept?
  - id: DescribeAddonVersions
    intent: List supported add-on versions
    question: Which versions of an add-on are supported for my Kubernetes version?
  phrasing_ops: 6
  slug: amazon-eks-add-ons-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Access Entries API from Amazon EKS — 2 operation(s) for eks access entries.
  name: Amazon EKS Eks Access Entries API
  phrasing_intents:
  - id: CreateAccessEntry
    intent: Add an IAM principal to a cluster
    question: How do I let an IAM user or role access my EKS cluster?
  - id: ListAccessEntries
    intent: List access entries for a cluster
    question: Which IAM principals have access to my EKS cluster?
  - id: DeleteAccessEntry
    intent: Remove an access entry
    question: What happens if I delete an access entry for a Fargate or hybrid cluster?
  - id: DescribeAccessEntry
    intent: Describe an access entry
    question: What groups and username does a specific access entry use?
  - id: UpdateAccessEntry
    intent: Update an access entry
    question: Can I change the Kubernetes groups on an existing access entry?
  phrasing_ops: 5
  slug: amazon-eks-access-entries-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Access Policies API from Amazon EKS — 3 operation(s) for eks access policies.
  name: Amazon EKS Eks Access Policies API
  phrasing_intents:
  - id: AssociateAccessPolicy
    intent: Attach an access policy to a principal
    question: How do I give a principal access to my EKS cluster through an access policy?
  - id: ListAssociatedAccessPolicies
    intent: List access policies on an access entry
    question: Which access policies are attached to a given principal on my cluster?
  - id: DisassociateAccessPolicy
    intent: Remove an access policy from a principal
    question: How do I revoke a principal's access to my cluster by removing an access policy?
  - id: ListAccessPolicies
    intent: List available access policies
    question: What access policies are available to attach to principals?
  phrasing_ops: 4
  slug: amazon-eks-access-policies-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Capabilities API from Amazon EKS — 2 operation(s) for eks capabilities.
  name: Amazon EKS Eks Capabilities API
  phrasing_intents:
  - id: CreateCapability
    intent: Create a managed capability in an EKS cluster
    question: How do I add Argo CD or ACK to my EKS cluster?
  - id: ListCapabilities
    intent: List managed capabilities in an EKS cluster
    question: Which managed capabilities are running on my EKS cluster?
  - id: DeleteCapability
    intent: Delete a managed capability from an EKS cluster
    question: How do I remove a capability from my cluster?
  - id: DescribeCapability
    intent: Get details of a managed capability
    question: Is my capability healthy, and what configuration does it have?
  - id: UpdateCapability
    intent: Update a managed capability's configuration
    question: Can I change the IAM role a capability uses?
  phrasing_ops: 5
  slug: amazon-eks-capabilities-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Certificate Authorities API from Amazon EKS — 2 operation(s) for eks certificate authorities.
  name: Amazon EKS Eks Certificate Authorities API
  phrasing_intents:
  - id: CreateCertificateAuthority
    intent: Start a certificate authority rotation
    question: How do I rotate the certificate authority on my EKS cluster?
  - id: ListCertificateAuthorities
    intent: List a cluster's certificate authorities
    question: Which certificate authorities does my EKS cluster currently use?
  - id: DeleteCertificateAuthority
    intent: Delete a certificate authority from a cluster
    question: How do I remove a certificate authority from my cluster?
  - id: DescribeCertificateAuthority
    intent: Get a certificate authority's details
    question: What is the validity period and signing status of a cluster CA?
  phrasing_ops: 4
  slug: amazon-eks-certificate-authorities-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Eks Anywhere Subscriptions API from Amazon EKS — 2 operation(s) for eks eks anywhere subscriptions.
  name: Amazon EKS Eks Eks Anywhere Subscriptions API
  phrasing_intents:
  - id: CreateEksAnywhereSubscription
    intent: Subscribe to EKS Anywhere
    question: How do I buy a subscription for EKS Anywhere?
  - id: ListEksAnywhereSubscriptions
    intent: List EKS Anywhere subscriptions
    question: Which EKS Anywhere subscriptions exist in my account?
  - id: DeleteEksAnywhereSubscription
    intent: Delete an EKS Anywhere subscription
    question: Can I delete an expired EKS Anywhere subscription?
  - id: DescribeEksAnywhereSubscription
    intent: Describe an EKS Anywhere subscription
    question: What does a particular EKS Anywhere subscription cover?
  - id: UpdateEksAnywhereSubscription
    intent: Renew or retag an EKS Anywhere subscription
    question: Can I turn auto-renewal on for an EKS Anywhere subscription?
  phrasing_ops: 5
  slug: amazon-eks-eks-anywhere-subscriptions-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Identity Provider Configs API from Amazon EKS — 4 operation(s) for eks identity provider configs.
  name: Amazon EKS Eks Identity Provider Configs API
  phrasing_intents:
  - id: AssociateIdentityProviderConfig
    intent: Associate an OIDC identity provider config
    question: How do I let OIDC users authenticate against my EKS cluster?
  - id: DescribeIdentityProviderConfig
    intent: Describe an identity provider config
    question: What OIDC issuer and client ID does a cluster's identity provider config use?
  - id: DisassociateIdentityProviderConfig
    intent: Disassociate an identity provider config
    question: How do I stop OIDC users from accessing my cluster?
  - id: ListIdentityProviderConfigs
    intent: List identity provider configs on a cluster
    question: Which identity provider configs are attached to my EKS cluster?
  phrasing_ops: 4
  slug: amazon-eks-identity-provider-configs-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Operations API from Amazon EKS — 13 operation(s) for eks operations.
  name: Amazon EKS Eks Operations API
  phrasing_intents:
  - id: ActivateCertificateAuthority
    intent: Activate a successor CA for a cluster
    question: How do I promote a successor certificate authority to signing status?
  - id: AssociateEncryptionConfig
    intent: Enable encryption on an existing cluster
    question: Can I turn on encryption for a cluster that already exists?
  - id: CancelUpdate
    intent: Cancel an in-progress cluster update
    question: Can I stop a cluster version rollback that's already in progress?
  - id: DeregisterCluster
    intent: Deregister a connected cluster
    question: How do I remove a connected cluster from the EKS control plane?
  - id: RegisterCluster
    intent: Connect a Kubernetes cluster to EKS
    question: How do I connect my own Kubernetes cluster to the EKS control plane?
  - id: DescribeClusterVersions
    intent: List available EKS Kubernetes versions
    question: Which Kubernetes versions can I install on EKS?
  - id: DescribeInsight
    intent: Get details of one cluster insight
    question: What does a specific cluster insight report say?
  - id: ListInsights
    intent: List cluster insights
    question: Which upgrade and misconfiguration insights does EKS find for my cluster?
  phrasing_ops: 15
  slug: amazon-eks-operations-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Pod Identity Associations API from Amazon EKS — 2 operation(s) for eks pod identity associations.
  name: Amazon EKS Eks Pod Identity Associations API
  phrasing_intents:
  - id: CreatePodIdentityAssociation
    intent: Associate a service account with an IAM role
    question: How do I give a Kubernetes pod temporary IAM credentials through pod identity?
  - id: ListPodIdentityAssociations
    intent: List EKS Pod Identity associations
    question: Which IAM roles are associated with service accounts in my EKS cluster?
  - id: DeletePodIdentityAssociation
    intent: Delete a pod identity association
    question: How do I remove a pod identity association?
  - id: DescribePodIdentityAssociation
    intent: Describe a pod identity association
    question: What IAM role does a given pod identity association use?
  - id: UpdatePodIdentityAssociation
    intent: Update a pod identity association
    question: Can I change the IAM role a pod identity association points to?
  phrasing_ops: 5
  slug: amazon-eks-pod-identity-associations-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Tags API from Amazon EKS — 1 operation(s) for eks tags.
  name: Amazon EKS Eks Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an EKS resource
    question: What tags are attached to my EKS cluster?
  - id: TagResource
    intent: Tag an EKS resource
    question: How do I tag an EKS cluster for cost allocation?
  - id: UntagResource
    intent: Remove tags from an EKS resource
    question: How do I remove a tag from an EKS cluster?
  phrasing_ops: 3
  slug: amazon-eks-tags-api
- baseURL: https://eks.{region}.amazonaws.com
  baseurl_source: declared
  description: The Eks Updates API from Amazon EKS — 2 operation(s) for eks updates.
  name: Amazon EKS Eks Updates API
  phrasing_intents:
  - id: DescribeUpdate
    intent: Describe an EKS cluster or add-on update
    question: Has my EKS cluster update succeeded or failed?
  - id: ListUpdates
    intent: List updates on an EKS cluster
    question: What updates are waiting on my EKS cluster?
  - id: UpdateClusterVersion
    intent: Update an EKS cluster to a Kubernetes version
    question: How do I upgrade my EKS cluster to a newer Kubernetes version?
  - id: UpdateAddon
    intent: Update an EKS add-on
    question: How do I upgrade an add-on to a specific version?
  phrasing_ops: 4
  slug: amazon-eks-updates-api
artifact_total: 224
collections:
- collection_type: open
  name: Amazon EKS Addons API
  slug: open-amazon-eks-addons-api
- collection_type: open
  name: Amazon EKS Addons Clusters API
  slug: open-amazon-eks-clusters-api
- collection_type: open
  name: Amazon EKS Addons Fargate Profiles API
  slug: open-amazon-eks-fargate-profiles-api
- collection_type: open
  name: Amazon EKS Addons Node Groups API
  slug: open-amazon-eks-node-groups-api
- collection_type: open
  name: Amazon EKS API
  slug: open-amazon-eks
common:
- group: agent
  href: https://artifacts.apis.io/amazon-eks/llms/amazon-eks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-eks-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-eks/well-known/amazon-eks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eks-security.txt
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/eks/
- group: design
  href: https://artifacts.apis.io/amazon-eks/rules/amazon-eks-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eks-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/rules/amazon-eks-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eks-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/rules/amazon-eks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/vocabulary/amazon-eks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-eks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/data-model/amazon-eks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-eks-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-eks/cli/amazon-eks-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-eks-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-eks/changelog/amazon-eks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-eks-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/conventions/amazon-eks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-eks-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/conventions/amazon-eks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-eks-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html
- group: design
  href: https://artifacts.apis.io/amazon-eks/lifecycle/amazon-eks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-eks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/errors/amazon-eks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-eks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/conformance/amazon-eks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-eks-conformance.yml
- group: build
  href: https://artifacts.apis.io/amazon-eks/mcp/amazon-eks-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-eks-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eks/mcp/amazon-eks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-eks-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eks/well-known/amazon-eks-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eks-repost-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-eks/well-known/amazon-eks-aws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eks-aws-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-eks/well-known/amazon-eks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-eks-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-eks/hosts/amazon-eks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-eks-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-eks/integrations/amazon-eks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-eks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-eks/vendors/amazon-eks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-eks-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-eks/packages/amazon-eks-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-eks-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-eks/packages/amazon-eks-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-eks-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: auth
  href: https://artifacts.apis.io/amazon-eks/authentication/amazon-eks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-eks-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-eks/plans/amazon-eks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-eks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-eks/rate-limits/amazon-eks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-eks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-eks/finops/amazon-eks-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-eks-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-eks/capabilities/amazon-eks-capability-edges.yml
  title: Amazon EKS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-eks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eks/agentic-access/amazon-eks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-eks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eks/security/amazon-eks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-eks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eks/security/amazon-eks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-eks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eks/security/amazon-eks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-eks-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/eks/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/
- group: commercial
  title: ''
  type: Terms
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: Privacy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/containers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/eks/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-eks
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-eks/rules/amazon-eks-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-eks-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eks/vocabulary/amazon-eks-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-eks-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-eks/terms/amazon-eks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-eks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-eks/privacy/amazon-eks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-eks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-eks/compliance/amazon-eks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-eks-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-eks/eligibility/amazon-eks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-eks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-eks/ai-preferences/amazon-eks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-eks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-eks/data-license/amazon-eks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-eks-data-license.yml
description: Amazon Elastic Kubernetes Service (Amazon EKS) is a managed Kubernetes service that makes it easy to run Kubernetes on AWS without needing to install, operate, and maintain your own Kubernetes control plane or nodes. Amazon EKS runs upstream Kubernetes and is certified Kubernetes conformant, so you can use existing tools and plugins from partners and the Kubernetes community.
examples:
- key_count: 3
  name: Amazon EKS Cluster Example
  slug: amazon-eks-cluster-example
- key_count: 3
  name: Eks Openapi Addon Example
  slug: eks-openapi-addon-example
- key_count: 3
  name: Eks Openapi Cluster Example
  slug: eks-openapi-cluster-example
- key_count: 3
  name: Eks Openapi Create Addon Request Example
  slug: eks-openapi-create-addon-request-example
- key_count: 1
  name: Eks Openapi Create Addon Response Example
  slug: eks-openapi-create-addon-response-example
- key_count: 3
  name: Eks Openapi Create Cluster Request Example
  slug: eks-openapi-create-cluster-request-example
- key_count: 1
  name: Eks Openapi Create Cluster Response Example
  slug: eks-openapi-create-cluster-response-example
- key_count: 3
  name: Eks Openapi Create Fargate Profile Request Example
  slug: eks-openapi-create-fargate-profile-request-example
- key_count: 1
  name: Eks Openapi Create Fargate Profile Response Example
  slug: eks-openapi-create-fargate-profile-response-example
- key_count: 3
  name: Eks Openapi Create Nodegroup Request Example
  slug: eks-openapi-create-nodegroup-request-example
- key_count: 1
  name: Eks Openapi Create Nodegroup Response Example
  slug: eks-openapi-create-nodegroup-response-example
- key_count: 1
  name: Eks Openapi Delete Addon Response Example
  slug: eks-openapi-delete-addon-response-example
- key_count: 1
  name: Eks Openapi Delete Cluster Response Example
  slug: eks-openapi-delete-cluster-response-example
- key_count: 1
  name: Eks Openapi Delete Fargate Profile Response Example
  slug: eks-openapi-delete-fargate-profile-response-example
- key_count: 1
  name: Eks Openapi Delete Nodegroup Response Example
  slug: eks-openapi-delete-nodegroup-response-example
- key_count: 1
  name: Eks Openapi Describe Addon Response Example
  slug: eks-openapi-describe-addon-response-example
- key_count: 1
  name: Eks Openapi Describe Cluster Response Example
  slug: eks-openapi-describe-cluster-response-example
- key_count: 1
  name: Eks Openapi Describe Fargate Profile Response Example
  slug: eks-openapi-describe-fargate-profile-response-example
- key_count: 1
  name: Eks Openapi Describe Nodegroup Response Example
  slug: eks-openapi-describe-nodegroup-response-example
- key_count: 3
  name: Eks Openapi Fargate Profile Example
  slug: eks-openapi-fargate-profile-example
- key_count: 2
  name: Eks Openapi Fargate Profile Selector Example
  slug: eks-openapi-fargate-profile-selector-example
- key_count: 3
  name: Eks Openapi Kubernetes Network Config Response Example
  slug: eks-openapi-kubernetes-network-config-response-example
- key_count: 2
  name: Eks Openapi List Addons Response Example
  slug: eks-openapi-list-addons-response-example
- key_count: 2
  name: Eks Openapi List Clusters Response Example
  slug: eks-openapi-list-clusters-response-example
- key_count: 2
  name: Eks Openapi List Fargate Profiles Response Example
  slug: eks-openapi-list-fargate-profiles-response-example
- key_count: 2
  name: Eks Openapi List Nodegroups Response Example
  slug: eks-openapi-list-nodegroups-response-example
- key_count: 1
  name: Eks Openapi Logging Example
  slug: eks-openapi-logging-example
- key_count: 3
  name: Eks Openapi Nodegroup Example
  slug: eks-openapi-nodegroup-example
- key_count: 3
  name: Eks Openapi Nodegroup Scaling Config Example
  slug: eks-openapi-nodegroup-scaling-config-example
- key_count: 3
  name: Eks Openapi Vpc Config Response Example
  slug: eks-openapi-vpc-config-response-example
features:
- description: AWS manages the Kubernetes control plane across multiple Availability Zones with automatic upgrades.
  name: Managed Control Plane
- description: Automates cluster infrastructure management for compute, storage, and networking with machine learning optimization.
  name: EKS Auto Mode
- description: Connect on-premises and edge infrastructure to EKS clusters for unified management.
  name: EKS Hybrid Nodes
- description: Run Kubernetes pods on serverless compute without managing EC2 node groups.
  name: Fargate Integration
- description: Automate provisioning and lifecycle management of EC2 nodes for Kubernetes clusters.
  name: Managed Node Groups
- description: Deploy and manage Kubernetes clusters on customer-managed infrastructure including on-premises.
  name: EKS Anywhere
- description: Manage operational software add-ons like VPC CNI, CoreDNS, and kube-proxy through EKS.
  name: Add-Ons Management
finops:
- has_sources: true
  method: derived
  name: Amazon EKS Finops
  primary_unit: cluster per hour
  service_category: ''
  slug: amazon-eks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-eks.png
integrations:
- description: Pull container images from ECR for Kubernetes workloads with native IAM authentication.
  name: Amazon ECR
- description: Manage Application and Network Load Balancers for Kubernetes Ingress resources.
  name: AWS Load Balancer Controller
- description: Mount EFS file systems as Kubernetes persistent volumes for stateful applications.
  name: Amazon EFS CSI Driver
- description: Grant Kubernetes pods fine-grained IAM permissions using OIDC-based service account annotations.
  name: AWS IAM Roles for Service Accounts
- description: Collect and analyze metrics, logs, and traces from EKS clusters and workloads.
  name: Amazon CloudWatch Container Insights
json_schemas:
- name: AssociateAccessPolicyRequest
  property_count: 4
  slug: amazon-eks-associate-access-policy-request
- name: AssociateIdentityProviderConfigRequest
  property_count: 4
  slug: amazon-eks-associate-identity-provider-config-request
- name: AssociateIdentityProviderConfigResponse
  property_count: 2
  slug: amazon-eks-associate-identity-provider-config-response
- name: Amazon EKS Cluster
  property_count: 13
  slug: amazon-eks-cluster
- name: CreateAccessEntryRequest
  property_count: 7
  slug: amazon-eks-create-access-entry-request
- name: CreateAddonRequest
  property_count: 10
  slug: amazon-eks-create-addon-request
- name: CreateCapabilityRequest
  property_count: 8
  slug: amazon-eks-create-capability-request
- name: CreateCertificateAuthorityRequest
  property_count: 2
  slug: amazon-eks-create-certificate-authority-request
- name: CreateCertificateAuthorityResponse
  property_count: 2
  slug: amazon-eks-create-certificate-authority-response
- name: CreateClusterRequest
  property_count: 22
  slug: amazon-eks-create-cluster-request
- name: CreateClusterResponse
  property_count: 1
  slug: amazon-eks-create-cluster-response
- name: CreateEksAnywhereSubscriptionRequest
  property_count: 7
  slug: amazon-eks-create-eks-anywhere-subscription-request
- name: CreateFargateProfileRequest
  property_count: 7
  slug: amazon-eks-create-fargate-profile-request
- name: CreateFargateProfileResponse
  property_count: 1
  slug: amazon-eks-create-fargate-profile-response
- name: CreateNodegroupRequest
  property_count: 20
  slug: amazon-eks-create-nodegroup-request
- name: CreateNodegroupResponse
  property_count: 1
  slug: amazon-eks-create-nodegroup-response
- name: CreatePodIdentityAssociationRequest
  property_count: 9
  slug: amazon-eks-create-pod-identity-association-request
- name: DeleteAccessEntryRequest
  property_count: 2
  slug: amazon-eks-delete-access-entry-request
- name: DeleteCapabilityRequest
  property_count: 2
  slug: amazon-eks-delete-capability-request
- name: DeleteCertificateAuthorityRequest
  property_count: 3
  slug: amazon-eks-delete-certificate-authority-request
- name: DeleteClusterRequest
  property_count: 1
  slug: amazon-eks-delete-cluster-request
- name: DeleteEksAnywhereSubscriptionRequest
  property_count: 1
  slug: amazon-eks-delete-eks-anywhere-subscription-request
- name: DeleteFargateProfileRequest
  property_count: 2
  slug: amazon-eks-delete-fargate-profile-request
- name: DeleteNodegroupRequest
  property_count: 2
  slug: amazon-eks-delete-nodegroup-request
- name: DeletePodIdentityAssociationRequest
  property_count: 2
  slug: amazon-eks-delete-pod-identity-association-request
- name: DescribeAccessEntryRequest
  property_count: 2
  slug: amazon-eks-describe-access-entry-request
- name: DescribeAddonConfigurationResponse
  property_count: 4
  slug: amazon-eks-describe-addon-configuration-response
- name: DescribeAddonVersionsRequest
  property_count: 7
  slug: amazon-eks-describe-addon-versions-request
- name: DescribeAddonVersionsResponse
  property_count: 2
  slug: amazon-eks-describe-addon-versions-response
- name: DescribeCapabilityRequest
  property_count: 2
  slug: amazon-eks-describe-capability-request
- name: DescribeCertificateAuthorityRequest
  property_count: 2
  slug: amazon-eks-describe-certificate-authority-request
- name: DescribeClusterRequest
  property_count: 1
  slug: amazon-eks-describe-cluster-request
- name: DescribeClusterVersionsRequest
  property_count: 8
  slug: amazon-eks-describe-cluster-versions-request
- name: DescribeEksAnywhereSubscriptionRequest
  property_count: 1
  slug: amazon-eks-describe-eks-anywhere-subscription-request
- name: DescribeFargateProfileRequest
  property_count: 2
  slug: amazon-eks-describe-fargate-profile-request
- name: DescribeIdentityProviderConfigRequest
  property_count: 2
  slug: amazon-eks-describe-identity-provider-config-request
- name: DescribeNodegroupRequest
  property_count: 2
  slug: amazon-eks-describe-nodegroup-request
- name: DescribePodIdentityAssociationRequest
  property_count: 2
  slug: amazon-eks-describe-pod-identity-association-request
- name: DescribeUpdateRequest
  property_count: 5
  slug: amazon-eks-describe-update-request
- name: DescribeUpdateResponse
  property_count: 1
  slug: amazon-eks-describe-update-response
- name: DisassociateAccessPolicyRequest
  property_count: 3
  slug: amazon-eks-disassociate-access-policy-request
- name: DisassociateIdentityProviderConfigRequest
  property_count: 3
  slug: amazon-eks-disassociate-identity-provider-config-request
- name: ListAccessEntriesRequest
  property_count: 4
  slug: amazon-eks-list-access-entries-request
- name: ListAccessEntriesResponse
  property_count: 2
  slug: amazon-eks-list-access-entries-response
- name: ListAccessPoliciesRequest
  property_count: 2
  slug: amazon-eks-list-access-policies-request
- name: ListAccessPoliciesResponse
  property_count: 2
  slug: amazon-eks-list-access-policies-response
- name: ListAddonsRequest
  property_count: 3
  slug: amazon-eks-list-addons-request
- name: ListAddonsResponse
  property_count: 2
  slug: amazon-eks-list-addons-response
- name: ListAssociatedAccessPoliciesRequest
  property_count: 4
  slug: amazon-eks-list-associated-access-policies-request
- name: ListAssociatedAccessPoliciesResponse
  property_count: 4
  slug: amazon-eks-list-associated-access-policies-response
- name: ListCapabilitiesRequest
  property_count: 3
  slug: amazon-eks-list-capabilities-request
- name: ListCapabilitiesResponse
  property_count: 2
  slug: amazon-eks-list-capabilities-response
- name: ListCertificateAuthoritiesRequest
  property_count: 3
  slug: amazon-eks-list-certificate-authorities-request
- name: ListCertificateAuthoritiesResponse
  property_count: 2
  slug: amazon-eks-list-certificate-authorities-response
- name: ListClustersRequest
  property_count: 3
  slug: amazon-eks-list-clusters-request
- name: ListClustersResponse
  property_count: 2
  slug: amazon-eks-list-clusters-response
- name: ListEksAnywhereSubscriptionsRequest
  property_count: 3
  slug: amazon-eks-list-eks-anywhere-subscriptions-request
- name: ListEksAnywhereSubscriptionsResponse
  property_count: 2
  slug: amazon-eks-list-eks-anywhere-subscriptions-response
- name: ListFargateProfilesRequest
  property_count: 3
  slug: amazon-eks-list-fargate-profiles-request
- name: ListFargateProfilesResponse
  property_count: 2
  slug: amazon-eks-list-fargate-profiles-response
- name: ListIdentityProviderConfigsRequest
  property_count: 3
  slug: amazon-eks-list-identity-provider-configs-request
- name: ListIdentityProviderConfigsResponse
  property_count: 2
  slug: amazon-eks-list-identity-provider-configs-response
- name: ListInsightsRequest
  property_count: 4
  slug: amazon-eks-list-insights-request
- name: ListNodegroupsRequest
  property_count: 3
  slug: amazon-eks-list-nodegroups-request
- name: ListNodegroupsResponse
  property_count: 2
  slug: amazon-eks-list-nodegroups-response
- name: ListPodIdentityAssociationsRequest
  property_count: 5
  slug: amazon-eks-list-pod-identity-associations-request
- name: ListPodIdentityAssociationsResponse
  property_count: 2
  slug: amazon-eks-list-pod-identity-associations-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-eks-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-eks-list-tags-for-resource-response
- name: ListUpdatesRequest
  property_count: 6
  slug: amazon-eks-list-updates-request
- name: ListUpdatesResponse
  property_count: 2
  slug: amazon-eks-list-updates-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-eks-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-eks-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-eks-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-eks-untag-resource-response
- name: UpdateAccessEntryRequest
  property_count: 5
  slug: amazon-eks-update-access-entry-request
- name: UpdateAddonRequest
  property_count: 8
  slug: amazon-eks-update-addon-request
- name: UpdateCapabilityRequest
  property_count: 6
  slug: amazon-eks-update-capability-request
- name: UpdateClusterConfigRequest
  property_count: 16
  slug: amazon-eks-update-cluster-config-request
- name: UpdateClusterVersionRequest
  property_count: 5
  slug: amazon-eks-update-cluster-version-request
- name: UpdateEksAnywhereSubscriptionRequest
  property_count: 3
  slug: amazon-eks-update-eks-anywhere-subscription-request
- name: UpdateNodegroupConfigRequest
  property_count: 9
  slug: amazon-eks-update-nodegroup-config-request
- name: UpdateNodegroupVersionRequest
  property_count: 7
  slug: amazon-eks-update-nodegroup-version-request
- name: UpdatePodIdentityAssociationRequest
  property_count: 7
  slug: amazon-eks-update-pod-identity-association-request
- name: Addon
  property_count: 9
  slug: eks-openapi-addon
- name: Cluster
  property_count: 13
  slug: eks-openapi-cluster
- name: CreateAddonRequest
  property_count: 5
  slug: eks-openapi-create-addon-request
- name: CreateAddonResponse
  property_count: 1
  slug: eks-openapi-create-addon-response
- name: CreateClusterRequest
  property_count: 7
  slug: eks-openapi-create-cluster-request
- name: CreateClusterResponse
  property_count: 1
  slug: eks-openapi-create-cluster-response
- name: CreateFargateProfileRequest
  property_count: 5
  slug: eks-openapi-create-fargate-profile-request
- name: CreateFargateProfileResponse
  property_count: 1
  slug: eks-openapi-create-fargate-profile-response
- name: CreateNodegroupRequest
  property_count: 9
  slug: eks-openapi-create-nodegroup-request
- name: CreateNodegroupResponse
  property_count: 1
  slug: eks-openapi-create-nodegroup-response
- name: DeleteAddonResponse
  property_count: 1
  slug: eks-openapi-delete-addon-response
- name: DeleteClusterResponse
  property_count: 1
  slug: eks-openapi-delete-cluster-response
- name: DeleteFargateProfileResponse
  property_count: 1
  slug: eks-openapi-delete-fargate-profile-response
- name: DeleteNodegroupResponse
  property_count: 1
  slug: eks-openapi-delete-nodegroup-response
- name: DescribeAddonResponse
  property_count: 1
  slug: eks-openapi-describe-addon-response
- name: DescribeClusterResponse
  property_count: 1
  slug: eks-openapi-describe-cluster-response
- name: DescribeFargateProfileResponse
  property_count: 1
  slug: eks-openapi-describe-fargate-profile-response
- name: DescribeNodegroupResponse
  property_count: 1
  slug: eks-openapi-describe-nodegroup-response
- name: FargateProfile
  property_count: 9
  slug: eks-openapi-fargate-profile
- name: FargateProfileSelector
  property_count: 2
  slug: eks-openapi-fargate-profile-selector
- name: KubernetesNetworkConfigResponse
  property_count: 3
  slug: eks-openapi-kubernetes-network-config-response
- name: ListAddonsResponse
  property_count: 2
  slug: eks-openapi-list-addons-response
- name: ListClustersResponse
  property_count: 2
  slug: eks-openapi-list-clusters-response
- name: ListFargateProfilesResponse
  property_count: 2
  slug: eks-openapi-list-fargate-profiles-response
- name: ListNodegroupsResponse
  property_count: 2
  slug: eks-openapi-list-nodegroups-response
- name: Logging
  property_count: 1
  slug: eks-openapi-logging
- name: NodegroupScalingConfig
  property_count: 3
  slug: eks-openapi-nodegroup-scaling-config
- name: Nodegroup
  property_count: 16
  slug: eks-openapi-nodegroup
- name: VpcConfigResponse
  property_count: 7
  slug: eks-openapi-vpc-config-response
json_structures:
- name: Amazon EKS Cluster Structure
  property_count: 13
  slug: amazon-eks-cluster-structure
- name: Eks Openapi Addon Structure
  property_count: 9
  slug: eks-openapi-addon-structure
- name: Eks Openapi Cluster Structure
  property_count: 13
  slug: eks-openapi-cluster-structure
- name: Eks Openapi Create Addon Request Structure
  property_count: 5
  slug: eks-openapi-create-addon-request-structure
- name: Eks Openapi Create Addon Response Structure
  property_count: 1
  slug: eks-openapi-create-addon-response-structure
- name: Eks Openapi Create Cluster Request Structure
  property_count: 7
  slug: eks-openapi-create-cluster-request-structure
- name: Eks Openapi Create Cluster Response Structure
  property_count: 1
  slug: eks-openapi-create-cluster-response-structure
- name: Eks Openapi Create Fargate Profile Request Structure
  property_count: 5
  slug: eks-openapi-create-fargate-profile-request-structure
- name: Eks Openapi Create Fargate Profile Response Structure
  property_count: 1
  slug: eks-openapi-create-fargate-profile-response-structure
- name: Eks Openapi Create Nodegroup Request Structure
  property_count: 9
  slug: eks-openapi-create-nodegroup-request-structure
- name: Eks Openapi Create Nodegroup Response Structure
  property_count: 1
  slug: eks-openapi-create-nodegroup-response-structure
- name: Eks Openapi Delete Addon Response Structure
  property_count: 1
  slug: eks-openapi-delete-addon-response-structure
- name: Eks Openapi Delete Cluster Response Structure
  property_count: 1
  slug: eks-openapi-delete-cluster-response-structure
- name: Eks Openapi Delete Fargate Profile Response Structure
  property_count: 1
  slug: eks-openapi-delete-fargate-profile-response-structure
- name: Eks Openapi Delete Nodegroup Response Structure
  property_count: 1
  slug: eks-openapi-delete-nodegroup-response-structure
- name: Eks Openapi Describe Addon Response Structure
  property_count: 1
  slug: eks-openapi-describe-addon-response-structure
- name: Eks Openapi Describe Cluster Response Structure
  property_count: 1
  slug: eks-openapi-describe-cluster-response-structure
- name: Eks Openapi Describe Fargate Profile Response Structure
  property_count: 1
  slug: eks-openapi-describe-fargate-profile-response-structure
- name: Eks Openapi Describe Nodegroup Response Structure
  property_count: 1
  slug: eks-openapi-describe-nodegroup-response-structure
- name: Eks Openapi Fargate Profile Selector Structure
  property_count: 2
  slug: eks-openapi-fargate-profile-selector-structure
- name: Eks Openapi Fargate Profile Structure
  property_count: 9
  slug: eks-openapi-fargate-profile-structure
- name: Eks Openapi Kubernetes Network Config Response Structure
  property_count: 3
  slug: eks-openapi-kubernetes-network-config-response-structure
- name: Eks Openapi List Addons Response Structure
  property_count: 2
  slug: eks-openapi-list-addons-response-structure
- name: Eks Openapi List Clusters Response Structure
  property_count: 2
  slug: eks-openapi-list-clusters-response-structure
- name: Eks Openapi List Fargate Profiles Response Structure
  property_count: 2
  slug: eks-openapi-list-fargate-profiles-response-structure
- name: Eks Openapi List Nodegroups Response Structure
  property_count: 2
  slug: eks-openapi-list-nodegroups-response-structure
- name: Eks Openapi Logging Structure
  property_count: 1
  slug: eks-openapi-logging-structure
- name: Eks Openapi Nodegroup Scaling Config Structure
  property_count: 3
  slug: eks-openapi-nodegroup-scaling-config-structure
- name: Eks Openapi Nodegroup Structure
  property_count: 16
  slug: eks-openapi-nodegroup-structure
- name: Eks Openapi Vpc Config Response Structure
  property_count: 7
  slug: eks-openapi-vpc-config-response-structure
jsonld:
- class_count: 30
  name: Amazon Eks Context
  property_count: 61
  slug: amazon-eks-context
layout: provider
mcp_servers:
- description: Remote MCP server at eks-mcp.us-east-1.api.aws; 20 tools listed.
  name: Amazon EKS MCP Server
  slug: amazon-eks-mcp-server
modified: '2026-05-19'
name: Amazon EKS
nav: Providers
network: true
overview: 'Amazon EKS is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Clusters API, Fargate Profiles API, Node Groups API, and 11 more. Tagged areas include Amazon Web Services, Container Orchestration, Containers, EKS, and Kubernetes.


  The Amazon EKS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EKS''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, terms of service, and 57 more developer resources.'
plans:
- name: Amazon EKS Plans Pricing
  plan_count: 11
  slug: amazon-eks-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Amazon EKS Rate Limits
  slug: amazon-eks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EKS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-eks-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon EKS API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: amazon-eks-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Amazon EKS API Rules
  rule_count: 39
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 23
  slug: amazon-eks-spectral-rules
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.15
  coverage:
    artifact_dirs: 47
    catalog_earned: 83.0
    catalog_earned_first_party: 12.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 85.5
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 54.8
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-eks/amazon-eks-2026-06-20T171637.png
security:
- kind: authentication
  name: Amazon EKS Authentication
  slug: amazon-eks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EKS Domain Security
  slug: amazon-eks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EKS Vulnerability Disclosure
  slug: amazon-eks-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EKS Trust Center
  slug: amazon-eks-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-eks-create-cluster
  slug: amazon-eks-create-cluster
  url: https://artifacts.apis.io/amazon-eks/skills/amazon-eks-create-cluster.md
- name: amazon-eks-upgrade-cluster
  slug: amazon-eks-upgrade-cluster
  url: https://artifacts.apis.io/amazon-eks/skills/amazon-eks-upgrade-cluster.md
slug: amazon-eks
tags:
- Amazon Web Services
- Container Orchestration
- Containers
- EKS
- Kubernetes
use_cases:
- description: Scale production-grade AI deployments with GPU nodes for distributed training and inference.
  name: Generative AI Applications
- description: Deploy and manage containerized microservices with Kubernetes-native service discovery and scaling.
  name: Microservices Architecture
- description: Standardized Kubernetes environments combining open source with AWS managed services.
  name: Internal Developer Platforms
- description: Unified Kubernetes management across AWS cloud and on-premises infrastructure.
  name: Hybrid Cloud Applications
- description: Scalable batch processing and streaming data workloads using Spark, Flink, or Ray.
  name: Data Processing Platforms
website: https://aws.amazon.com/eks/
---
