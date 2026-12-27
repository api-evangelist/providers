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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Amazon Managed Blockchain Agentic Access
  operation_count: 27
  slug: amazon-managed-blockchain-agentic-access
  summary_line: 27 operations · 14 acting
api_count: 5
apis:
- baseURL: https://managedblockchain.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Accessors API from Amazon Managed Blockchain — 2 operation(s) for accessors.
  name: Amazon Managed Blockchain Accessors API
  phrasing_intents:
  - id: CreateAccessor
    intent: Create a billing token accessor
    question: How do I create a billing token for an Ethereum node?
  - id: ListAccessors
    intent: List Ethereum node accessors
    question: Which accessors have I created for token-based access to Ethereum nodes?
  - id: DeleteAccessor
    intent: Delete an accessor
    question: How do I delete an accessor so its billing token stops working?
  - id: GetAccessor
    intent: Get an accessor
    question: What information is stored in a specific accessor?
  phrasing_ops: 4
  slug: amazon-managed-blockchain-accessors-api
- baseURL: https://managedblockchain.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Invitations API from Amazon Managed Blockchain — 2 operation(s) for invitations.
  name: Amazon Managed Blockchain Invitations API
  phrasing_intents:
  - id: ListInvitations
    intent: List invitations to join a network
    question: Which invitations to join a Hyperledger Fabric network have I received?
  - id: RejectInvitation
    intent: Reject an invitation to join a network
    question: How do I decline an invitation to join a Hyperledger Fabric network?
  phrasing_ops: 2
  slug: amazon-managed-blockchain-invitations-api
- baseURL: https://managedblockchain.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Networks API from Amazon Managed Blockchain — 9 operation(s) for networks.
  name: Amazon Managed Blockchain Networks API
  phrasing_intents:
  - id: CreateNetwork
    intent: Create a blockchain network
    question: How do I create a new Hyperledger Fabric network?
  - id: ListNetworks
    intent: List blockchain networks
    question: Which blockchain networks does my AWS account participate in?
  - id: GetNetwork
    intent: Get a blockchain network
    question: What are the details of one blockchain network?
  - id: CreateMember
    intent: Invite a member to a network
    question: How do I invite a new member to a Hyperledger Fabric network?
  - id: ListMembers
    intent: List members of a network
    question: Who are the members of a Hyperledger Fabric network?
  - id: DeleteMember
    intent: Remove a member from a network
    question: How do I remove a member from a Hyperledger Fabric network?
  - id: GetMember
    intent: Get a network member
    question: What are the details of one member in a network?
  - id: UpdateMember
    intent: Update a member's configuration
    question: How do I change the log publishing settings of a network member?
  phrasing_ops: 18
  slug: amazon-managed-blockchain-networks-api
- baseURL: https://managedblockchain.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Managed Blockchain — 2 operation(s) for tags.
  name: Amazon Managed Blockchain Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: What tags are applied to a managed blockchain resource?
  - id: TagResource
    intent: Tag a resource with keys and values
    question: How do I tag a managed blockchain resource with a key and value?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from a managed blockchain resource?
  phrasing_ops: 3
  slug: amazon-managed-blockchain-tags-api
- baseURL: https://managedblockchain-query.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Managed Blockchain Operations API from Amazon Managed Blockchain — 9 operation(s) for managed blockchain operations.
  name: Amazon Managed Blockchain Managed Blockchain Operations API
  phrasing_intents:
  - id: BatchGetTokenBalance
    intent: Get balances for several tokens at once
    question: Can I check the balances of many tokens in one call?
  - id: GetAssetContract
    intent: Get details of a deployed contract
    question: What information is stored for a contract deployed on my blockchain network?
  - id: GetTokenBalance
    intent: Get a token balance for an address
    question: How much of a native or ERC token does a wallet or contract hold?
  - id: GetTransaction
    intent: Get details of a confirmed transaction
    question: What happened in a transaction that is confirmed but not yet final?
  - id: ListAssetContracts
    intent: List contracts deployed by an address
    question: Which contracts has a given address deployed?
  - id: ListFilteredTransactionEvents
    intent: List transaction events for an address on Bitcoin
    question: Can I see only the transaction events for an address on Bitcoin?
  - id: ListTokenBalances
    intent: List token balances for an address or contract
    question: What tokens does a wallet or contract own?
  - id: ListTransactionEvents
    intent: List events for a transaction
    question: What events happened on a transaction, even if it's not final?
  phrasing_ops: 9
  slug: amazon-managed-blockchain-operations-api
artifact_total: 504
collections:
- collection_type: postman
  name: Amazon Managed Blockchain Accessors API
  slug: postman-amazon-managed-blockchain-accessors-api
- collection_type: postman
  name: Amazon Managed Blockchain Accessors Invitations API
  slug: postman-amazon-managed-blockchain-invitations-api
- collection_type: postman
  name: Amazon Managed Blockchain Accessors Networks API
  slug: postman-amazon-managed-blockchain-networks-api
- collection_type: postman
  name: Amazon Managed Blockchain Accessors Tags API
  slug: postman-amazon-managed-blockchain-tags-api
- collection_type: open
  name: Amazon Managed Blockchain Accessors API
  slug: open-amazon-managed-blockchain-accessors-api
- collection_type: open
  name: Amazon Managed Blockchain Accessors Invitations API
  slug: open-amazon-managed-blockchain-invitations-api
- collection_type: open
  name: Amazon Managed Blockchain Accessors Networks API
  slug: open-amazon-managed-blockchain-networks-api
- collection_type: open
  name: Amazon Managed Blockchain Accessors Tags API
  slug: open-amazon-managed-blockchain-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/rules/amazon-managed-blockchain-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-blockchain-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/rules/amazon-managed-blockchain-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-blockchain-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/rules/amazon-managed-blockchain-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-blockchain-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/vocabulary/amazon-managed-blockchain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-blockchain-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-blockchain/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/data-model/amazon-managed-blockchain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-managed-blockchain-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-blockchain/cli/amazon-managed-blockchain-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-managed-blockchain-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-blockchain/changelog/amazon-managed-blockchain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-managed-blockchain-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/conventions/amazon-managed-blockchain-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-managed-blockchain-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/conventions/amazon-managed-blockchain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-managed-blockchain-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/managed-blockchain/latest/hyperledger-fabric-dev/managed-blockchain-end-of-support.html
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/lifecycle/amazon-managed-blockchain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-managed-blockchain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/errors/amazon-managed-blockchain-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-managed-blockchain-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/conformance/amazon-managed-blockchain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-managed-blockchain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-blockchain/llms/amazon-managed-blockchain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-managed-blockchain-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-managed-blockchain/well-known/amazon-managed-blockchain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-managed-blockchain-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-managed-blockchain/well-known/amazon-managed-blockchain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-managed-blockchain-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-blockchain/hosts/amazon-managed-blockchain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-managed-blockchain-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-blockchain/integrations/amazon-managed-blockchain-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-managed-blockchain-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-blockchain/vendors/amazon-managed-blockchain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-managed-blockchain-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-blockchain/packages/amazon-managed-blockchain-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-managed-blockchain-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-blockchain/packages/amazon-managed-blockchain-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-managed-blockchain-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: other
  href: https://artifacts.apis.io/amazon-managed-blockchain/capabilities/amazon-managed-blockchain-capability-edges.yml
  title: Amazon Managed Blockchain Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-managed-blockchain-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-blockchain/plans/amazon-managed-blockchain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-managed-blockchain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-blockchain/rate-limits/amazon-managed-blockchain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-managed-blockchain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-blockchain/finops/amazon-managed-blockchain-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-managed-blockchain-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/managed-blockchain/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-managed-blockchain/overview
- group: agent
  href: https://artifacts.apis.io/amazon-managed-blockchain/agentic-access/amazon-managed-blockchain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-managed-blockchain-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-blockchain/security/amazon-managed-blockchain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-managed-blockchain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-blockchain/security/amazon-managed-blockchain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-managed-blockchain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-blockchain/security/amazon-managed-blockchain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-managed-blockchain-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-blockchain/authentication/amazon-managed-blockchain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-managed-blockchain-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/managed-blockchain/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/managed-blockchain/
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
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/managedblockchain/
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
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/rules/amazon-managed-blockchain-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-managed-blockchain-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-blockchain/vocabulary/amazon-managed-blockchain-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-blockchain-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-blockchain/terms/amazon-managed-blockchain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-managed-blockchain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-blockchain/privacy/amazon-managed-blockchain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-managed-blockchain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-blockchain/eligibility/amazon-managed-blockchain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-managed-blockchain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-managed-blockchain/ai-preferences/amazon-managed-blockchain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-managed-blockchain-ai-preferences.yml
created: '2024-01-15'
description: Amazon Managed Blockchain is a fully managed service that allows you to create and manage scalable blockchain networks using popular open-source frameworks such as Hyperledger Fabric and Ethereum. It eliminates the overhead required to create the network or join a public network, and automatically scales to meet the demands of thousands of applications running millions of transactions.
examples:
- key_count: 0
  name: Amazon Managed Blockchain Access Denied Exception Example
  slug: amazon-managed-blockchain-access-denied-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Accessor Billing Token String Example
  slug: amazon-managed-blockchain-accessor-billing-token-string-example
- key_count: 7
  name: Amazon Managed Blockchain Accessor Example
  slug: amazon-managed-blockchain-accessor-example
- key_count: 0
  name: Amazon Managed Blockchain Accessor List Max Results Example
  slug: amazon-managed-blockchain-accessor-list-max-results-example
- key_count: 0
  name: Amazon Managed Blockchain Accessor Status Example
  slug: amazon-managed-blockchain-accessor-status-example
- key_count: 5
  name: Amazon Managed Blockchain Accessor Summary Example
  slug: amazon-managed-blockchain-accessor-summary-example
- key_count: 0
  name: Amazon Managed Blockchain Accessor Summary List Example
  slug: amazon-managed-blockchain-accessor-summary-list-example
- key_count: 0
  name: Amazon Managed Blockchain Accessor Type Example
  slug: amazon-managed-blockchain-accessor-type-example
- key_count: 3
  name: Amazon Managed Blockchain Approval Threshold Policy Example
  slug: amazon-managed-blockchain-approval-threshold-policy-example
- key_count: 0
  name: Amazon Managed Blockchain Arn String Example
  slug: amazon-managed-blockchain-arn-string-example
- key_count: 0
  name: Amazon Managed Blockchain Availability Zone String Example
  slug: amazon-managed-blockchain-availability-zone-string-example
- key_count: 0
  name: Amazon Managed Blockchain Client Request Token String Example
  slug: amazon-managed-blockchain-client-request-token-string-example
- key_count: 3
  name: Amazon Managed Blockchain Create Accessor Input Example
  slug: amazon-managed-blockchain-create-accessor-input-example
- key_count: 2
  name: Amazon Managed Blockchain Create Accessor Output Example
  slug: amazon-managed-blockchain-create-accessor-output-example
- key_count: 3
  name: Amazon Managed Blockchain Create Member Input Example
  slug: amazon-managed-blockchain-create-member-input-example
- key_count: 1
  name: Amazon Managed Blockchain Create Member Output Example
  slug: amazon-managed-blockchain-create-member-output-example
- key_count: 9
  name: Amazon Managed Blockchain Create Network Input Example
  slug: amazon-managed-blockchain-create-network-input-example
- key_count: 2
  name: Amazon Managed Blockchain Create Network Output Example
  slug: amazon-managed-blockchain-create-network-output-example
- key_count: 4
  name: Amazon Managed Blockchain Create Node Input Example
  slug: amazon-managed-blockchain-create-node-input-example
- key_count: 1
  name: Amazon Managed Blockchain Create Node Output Example
  slug: amazon-managed-blockchain-create-node-output-example
- key_count: 5
  name: Amazon Managed Blockchain Create Proposal Input Example
  slug: amazon-managed-blockchain-create-proposal-input-example
- key_count: 1
  name: Amazon Managed Blockchain Create Proposal Output Example
  slug: amazon-managed-blockchain-create-proposal-output-example
- key_count: 0
  name: Amazon Managed Blockchain Delete Accessor Input Example
  slug: amazon-managed-blockchain-delete-accessor-input-example
- key_count: 0
  name: Amazon Managed Blockchain Delete Accessor Output Example
  slug: amazon-managed-blockchain-delete-accessor-output-example
- key_count: 0
  name: Amazon Managed Blockchain Delete Member Input Example
  slug: amazon-managed-blockchain-delete-member-input-example
- key_count: 0
  name: Amazon Managed Blockchain Delete Member Output Example
  slug: amazon-managed-blockchain-delete-member-output-example
- key_count: 0
  name: Amazon Managed Blockchain Delete Node Input Example
  slug: amazon-managed-blockchain-delete-node-input-example
- key_count: 0
  name: Amazon Managed Blockchain Delete Node Output Example
  slug: amazon-managed-blockchain-delete-node-output-example
- key_count: 0
  name: Amazon Managed Blockchain Description String Example
  slug: amazon-managed-blockchain-description-string-example
- key_count: 0
  name: Amazon Managed Blockchain Edition Example
  slug: amazon-managed-blockchain-edition-example
- key_count: 0
  name: Amazon Managed Blockchain Enabled Example
  slug: amazon-managed-blockchain-enabled-example
- key_count: 0
  name: Amazon Managed Blockchain Framework Example
  slug: amazon-managed-blockchain-framework-example
- key_count: 0
  name: Amazon Managed Blockchain Framework Version String Example
  slug: amazon-managed-blockchain-framework-version-string-example
- key_count: 0
  name: Amazon Managed Blockchain Get Accessor Input Example
  slug: amazon-managed-blockchain-get-accessor-input-example
- key_count: 1
  name: Amazon Managed Blockchain Get Accessor Output Example
  slug: amazon-managed-blockchain-get-accessor-output-example
- key_count: 0
  name: Amazon Managed Blockchain Get Member Input Example
  slug: amazon-managed-blockchain-get-member-input-example
- key_count: 1
  name: Amazon Managed Blockchain Get Member Output Example
  slug: amazon-managed-blockchain-get-member-output-example
- key_count: 0
  name: Amazon Managed Blockchain Get Network Input Example
  slug: amazon-managed-blockchain-get-network-input-example
- key_count: 1
  name: Amazon Managed Blockchain Get Network Output Example
  slug: amazon-managed-blockchain-get-network-output-example
- key_count: 0
  name: Amazon Managed Blockchain Get Node Input Example
  slug: amazon-managed-blockchain-get-node-input-example
- key_count: 1
  name: Amazon Managed Blockchain Get Node Output Example
  slug: amazon-managed-blockchain-get-node-output-example
- key_count: 0
  name: Amazon Managed Blockchain Get Proposal Input Example
  slug: amazon-managed-blockchain-get-proposal-input-example
- key_count: 1
  name: Amazon Managed Blockchain Get Proposal Output Example
  slug: amazon-managed-blockchain-get-proposal-output-example
- key_count: 0
  name: Amazon Managed Blockchain Illegal Action Exception Example
  slug: amazon-managed-blockchain-illegal-action-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Input Tag Map Example
  slug: amazon-managed-blockchain-input-tag-map-example
- key_count: 0
  name: Amazon Managed Blockchain Instance Type String Example
  slug: amazon-managed-blockchain-instance-type-string-example
- key_count: 0
  name: Amazon Managed Blockchain Internal Service Error Exception Example
  slug: amazon-managed-blockchain-internal-service-error-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Invalid Request Exception Example
  slug: amazon-managed-blockchain-invalid-request-exception-example
- key_count: 6
  name: Amazon Managed Blockchain Invitation Example
  slug: amazon-managed-blockchain-invitation-example
- key_count: 0
  name: Amazon Managed Blockchain Invitation List Example
  slug: amazon-managed-blockchain-invitation-list-example
- key_count: 0
  name: Amazon Managed Blockchain Invitation Status Example
  slug: amazon-managed-blockchain-invitation-status-example
- key_count: 1
  name: Amazon Managed Blockchain Invite Action Example
  slug: amazon-managed-blockchain-invite-action-example
- key_count: 0
  name: Amazon Managed Blockchain Invite Action List Example
  slug: amazon-managed-blockchain-invite-action-list-example
- key_count: 0
  name: Amazon Managed Blockchain Is Owned Example
  slug: amazon-managed-blockchain-is-owned-example
- key_count: 0
  name: Amazon Managed Blockchain List Accessors Input Example
  slug: amazon-managed-blockchain-list-accessors-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Accessors Output Example
  slug: amazon-managed-blockchain-list-accessors-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Invitations Input Example
  slug: amazon-managed-blockchain-list-invitations-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Invitations Output Example
  slug: amazon-managed-blockchain-list-invitations-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Members Input Example
  slug: amazon-managed-blockchain-list-members-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Members Output Example
  slug: amazon-managed-blockchain-list-members-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Networks Input Example
  slug: amazon-managed-blockchain-list-networks-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Networks Output Example
  slug: amazon-managed-blockchain-list-networks-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Nodes Input Example
  slug: amazon-managed-blockchain-list-nodes-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Nodes Output Example
  slug: amazon-managed-blockchain-list-nodes-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Proposal Votes Input Example
  slug: amazon-managed-blockchain-list-proposal-votes-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Proposal Votes Output Example
  slug: amazon-managed-blockchain-list-proposal-votes-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Proposals Input Example
  slug: amazon-managed-blockchain-list-proposals-input-example
- key_count: 2
  name: Amazon Managed Blockchain List Proposals Output Example
  slug: amazon-managed-blockchain-list-proposals-output-example
- key_count: 0
  name: Amazon Managed Blockchain List Tags For Resource Request Example
  slug: amazon-managed-blockchain-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon Managed Blockchain List Tags For Resource Response Example
  slug: amazon-managed-blockchain-list-tags-for-resource-response-example
- key_count: 1
  name: Amazon Managed Blockchain Log Configuration Example
  slug: amazon-managed-blockchain-log-configuration-example
- key_count: 1
  name: Amazon Managed Blockchain Log Configurations Example
  slug: amazon-managed-blockchain-log-configurations-example
- key_count: 6
  name: Amazon Managed Blockchain Member Configuration Example
  slug: amazon-managed-blockchain-member-configuration-example
- key_count: 11
  name: Amazon Managed Blockchain Member Example
  slug: amazon-managed-blockchain-member-example
- key_count: 2
  name: Amazon Managed Blockchain Member Fabric Attributes Example
  slug: amazon-managed-blockchain-member-fabric-attributes-example
- key_count: 2
  name: Amazon Managed Blockchain Member Fabric Configuration Example
  slug: amazon-managed-blockchain-member-fabric-configuration-example
- key_count: 1
  name: Amazon Managed Blockchain Member Fabric Log Publishing Configuration Example
  slug: amazon-managed-blockchain-member-fabric-log-publishing-configuration-example
- key_count: 1
  name: Amazon Managed Blockchain Member Framework Attributes Example
  slug: amazon-managed-blockchain-member-framework-attributes-example
- key_count: 1
  name: Amazon Managed Blockchain Member Framework Configuration Example
  slug: amazon-managed-blockchain-member-framework-configuration-example
- key_count: 0
  name: Amazon Managed Blockchain Member List Max Results Example
  slug: amazon-managed-blockchain-member-list-max-results-example
- key_count: 1
  name: Amazon Managed Blockchain Member Log Publishing Configuration Example
  slug: amazon-managed-blockchain-member-log-publishing-configuration-example
- key_count: 0
  name: Amazon Managed Blockchain Member Status Example
  slug: amazon-managed-blockchain-member-status-example
- key_count: 7
  name: Amazon Managed Blockchain Member Summary Example
  slug: amazon-managed-blockchain-member-summary-example
- key_count: 0
  name: Amazon Managed Blockchain Member Summary List Example
  slug: amazon-managed-blockchain-member-summary-list-example
- key_count: 0
  name: Amazon Managed Blockchain Name String Example
  slug: amazon-managed-blockchain-name-string-example
- key_count: 1
  name: Amazon Managed Blockchain Network Ethereum Attributes Example
  slug: amazon-managed-blockchain-network-ethereum-attributes-example
- key_count: 12
  name: Amazon Managed Blockchain Network Example
  slug: amazon-managed-blockchain-network-example
- key_count: 2
  name: Amazon Managed Blockchain Network Fabric Attributes Example
  slug: amazon-managed-blockchain-network-fabric-attributes-example
- key_count: 1
  name: Amazon Managed Blockchain Network Fabric Configuration Example
  slug: amazon-managed-blockchain-network-fabric-configuration-example
- key_count: 2
  name: Amazon Managed Blockchain Network Framework Attributes Example
  slug: amazon-managed-blockchain-network-framework-attributes-example
- key_count: 1
  name: Amazon Managed Blockchain Network Framework Configuration Example
  slug: amazon-managed-blockchain-network-framework-configuration-example
- key_count: 0
  name: Amazon Managed Blockchain Network List Max Results Example
  slug: amazon-managed-blockchain-network-list-max-results-example
- key_count: 0
  name: Amazon Managed Blockchain Network Member Name String Example
  slug: amazon-managed-blockchain-network-member-name-string-example
- key_count: 0
  name: Amazon Managed Blockchain Network Status Example
  slug: amazon-managed-blockchain-network-status-example
- key_count: 8
  name: Amazon Managed Blockchain Network Summary Example
  slug: amazon-managed-blockchain-network-summary-example
- key_count: 0
  name: Amazon Managed Blockchain Network Summary List Example
  slug: amazon-managed-blockchain-network-summary-list-example
- key_count: 4
  name: Amazon Managed Blockchain Node Configuration Example
  slug: amazon-managed-blockchain-node-configuration-example
- key_count: 2
  name: Amazon Managed Blockchain Node Ethereum Attributes Example
  slug: amazon-managed-blockchain-node-ethereum-attributes-example
- key_count: 13
  name: Amazon Managed Blockchain Node Example
  slug: amazon-managed-blockchain-node-example
- key_count: 2
  name: Amazon Managed Blockchain Node Fabric Attributes Example
  slug: amazon-managed-blockchain-node-fabric-attributes-example
- key_count: 2
  name: Amazon Managed Blockchain Node Fabric Log Publishing Configuration Example
  slug: amazon-managed-blockchain-node-fabric-log-publishing-configuration-example
- key_count: 2
  name: Amazon Managed Blockchain Node Framework Attributes Example
  slug: amazon-managed-blockchain-node-framework-attributes-example
- key_count: 0
  name: Amazon Managed Blockchain Node List Max Results Example
  slug: amazon-managed-blockchain-node-list-max-results-example
- key_count: 1
  name: Amazon Managed Blockchain Node Log Publishing Configuration Example
  slug: amazon-managed-blockchain-node-log-publishing-configuration-example
- key_count: 0
  name: Amazon Managed Blockchain Node Status Example
  slug: amazon-managed-blockchain-node-status-example
- key_count: 6
  name: Amazon Managed Blockchain Node Summary Example
  slug: amazon-managed-blockchain-node-summary-example
- key_count: 0
  name: Amazon Managed Blockchain Node Summary List Example
  slug: amazon-managed-blockchain-node-summary-list-example
- key_count: 0
  name: Amazon Managed Blockchain Output Tag Map Example
  slug: amazon-managed-blockchain-output-tag-map-example
- key_count: 0
  name: Amazon Managed Blockchain Pagination Token Example
  slug: amazon-managed-blockchain-pagination-token-example
- key_count: 0
  name: Amazon Managed Blockchain Password String Example
  slug: amazon-managed-blockchain-password-string-example
- key_count: 0
  name: Amazon Managed Blockchain Principal String Example
  slug: amazon-managed-blockchain-principal-string-example
- key_count: 2
  name: Amazon Managed Blockchain Proposal Actions Example
  slug: amazon-managed-blockchain-proposal-actions-example
- key_count: 0
  name: Amazon Managed Blockchain Proposal Duration Int Example
  slug: amazon-managed-blockchain-proposal-duration-int-example
- key_count: 14
  name: Amazon Managed Blockchain Proposal Example
  slug: amazon-managed-blockchain-proposal-example
- key_count: 0
  name: Amazon Managed Blockchain Proposal List Max Results Example
  slug: amazon-managed-blockchain-proposal-list-max-results-example
- key_count: 0
  name: Amazon Managed Blockchain Proposal Status Example
  slug: amazon-managed-blockchain-proposal-status-example
- key_count: 8
  name: Amazon Managed Blockchain Proposal Summary Example
  slug: amazon-managed-blockchain-proposal-summary-example
- key_count: 0
  name: Amazon Managed Blockchain Proposal Summary List Example
  slug: amazon-managed-blockchain-proposal-summary-list-example
- key_count: 0
  name: Amazon Managed Blockchain Proposal Vote List Example
  slug: amazon-managed-blockchain-proposal-vote-list-example
- key_count: 0
  name: Amazon Managed Blockchain Reject Invitation Input Example
  slug: amazon-managed-blockchain-reject-invitation-input-example
- key_count: 0
  name: Amazon Managed Blockchain Reject Invitation Output Example
  slug: amazon-managed-blockchain-reject-invitation-output-example
- key_count: 1
  name: Amazon Managed Blockchain Remove Action Example
  slug: amazon-managed-blockchain-remove-action-example
- key_count: 0
  name: Amazon Managed Blockchain Remove Action List Example
  slug: amazon-managed-blockchain-remove-action-list-example
- key_count: 0
  name: Amazon Managed Blockchain Resource Already Exists Exception Example
  slug: amazon-managed-blockchain-resource-already-exists-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Resource Id String Example
  slug: amazon-managed-blockchain-resource-id-string-example
- key_count: 0
  name: Amazon Managed Blockchain Resource Limit Exceeded Exception Example
  slug: amazon-managed-blockchain-resource-limit-exceeded-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Resource Not Found Exception Example
  slug: amazon-managed-blockchain-resource-not-found-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Resource Not Ready Exception Example
  slug: amazon-managed-blockchain-resource-not-ready-exception-example
- key_count: 0
  name: Amazon Managed Blockchain State Db Type Example
  slug: amazon-managed-blockchain-state-db-type-example
- key_count: 0
  name: Amazon Managed Blockchain String Example
  slug: amazon-managed-blockchain-string-example
- key_count: 0
  name: Amazon Managed Blockchain Tag Key Example
  slug: amazon-managed-blockchain-tag-key-example
- key_count: 0
  name: Amazon Managed Blockchain Tag Key List Example
  slug: amazon-managed-blockchain-tag-key-list-example
- key_count: 1
  name: Amazon Managed Blockchain Tag Resource Request Example
  slug: amazon-managed-blockchain-tag-resource-request-example
- key_count: 0
  name: Amazon Managed Blockchain Tag Resource Response Example
  slug: amazon-managed-blockchain-tag-resource-response-example
- key_count: 0
  name: Amazon Managed Blockchain Tag Value Example
  slug: amazon-managed-blockchain-tag-value-example
- key_count: 0
  name: Amazon Managed Blockchain Threshold Comparator Example
  slug: amazon-managed-blockchain-threshold-comparator-example
- key_count: 0
  name: Amazon Managed Blockchain Threshold Percentage Int Example
  slug: amazon-managed-blockchain-threshold-percentage-int-example
- key_count: 0
  name: Amazon Managed Blockchain Throttling Exception Example
  slug: amazon-managed-blockchain-throttling-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Timestamp Example
  slug: amazon-managed-blockchain-timestamp-example
- key_count: 0
  name: Amazon Managed Blockchain Too Many Tags Exception Example
  slug: amazon-managed-blockchain-too-many-tags-exception-example
- key_count: 0
  name: Amazon Managed Blockchain Untag Resource Request Example
  slug: amazon-managed-blockchain-untag-resource-request-example
- key_count: 0
  name: Amazon Managed Blockchain Untag Resource Response Example
  slug: amazon-managed-blockchain-untag-resource-response-example
- key_count: 1
  name: Amazon Managed Blockchain Update Member Input Example
  slug: amazon-managed-blockchain-update-member-input-example
- key_count: 0
  name: Amazon Managed Blockchain Update Member Output Example
  slug: amazon-managed-blockchain-update-member-output-example
- key_count: 2
  name: Amazon Managed Blockchain Update Node Input Example
  slug: amazon-managed-blockchain-update-node-input-example
- key_count: 0
  name: Amazon Managed Blockchain Update Node Output Example
  slug: amazon-managed-blockchain-update-node-output-example
- key_count: 0
  name: Amazon Managed Blockchain Username String Example
  slug: amazon-managed-blockchain-username-string-example
- key_count: 0
  name: Amazon Managed Blockchain Vote Count Example
  slug: amazon-managed-blockchain-vote-count-example
- key_count: 2
  name: Amazon Managed Blockchain Vote On Proposal Input Example
  slug: amazon-managed-blockchain-vote-on-proposal-input-example
- key_count: 0
  name: Amazon Managed Blockchain Vote On Proposal Output Example
  slug: amazon-managed-blockchain-vote-on-proposal-output-example
- key_count: 3
  name: Amazon Managed Blockchain Vote Summary Example
  slug: amazon-managed-blockchain-vote-summary-example
- key_count: 0
  name: Amazon Managed Blockchain Vote Value Example
  slug: amazon-managed-blockchain-vote-value-example
- key_count: 1
  name: Amazon Managed Blockchain Voting Policy Example
  slug: amazon-managed-blockchain-voting-policy-example
features:
- description: Create permissioned blockchain networks using Hyperledger Fabric framework.
  name: Hyperledger Fabric Support
- description: Create and participate in public Ethereum networks.
  name: Ethereum Support
- description: Invite AWS accounts to join your network as members and manage their access.
  name: Network Member Management
- description: Create and manage peer nodes to participate in blockchain network transactions.
  name: Peer Node Management
- description: Create and vote on proposals to manage network configuration changes.
  name: Proposal and Voting
finops:
- has_sources: true
  method: derived
  name: Amazon Managed Blockchain Finops
  primary_unit: million requests
  service_category: ''
  slug: amazon-managed-blockchain-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-managed-blockchain.png
integrations:
- description: Store blockchain application code and configuration in S3 buckets.
  name: Amazon S3
- description: Encrypt blockchain network data using AWS Key Management Service.
  name: AWS KMS
- description: Monitor blockchain node and network metrics in CloudWatch.
  name: Amazon CloudWatch
json_schemas:
- name: AccessDeniedException
  property_count: 0
  slug: amazon-managed-blockchain-access-denied-exception
- name: AccessorBillingTokenString
  property_count: 0
  slug: amazon-managed-blockchain-accessor-billing-token-string
- name: AccessorListMaxResults
  property_count: 0
  slug: amazon-managed-blockchain-accessor-list-max-results
- name: Accessor
  property_count: 7
  slug: amazon-managed-blockchain-accessor
- name: AccessorStatus
  property_count: 0
  slug: amazon-managed-blockchain-accessor-status
- name: AccessorSummaryList
  property_count: 0
  slug: amazon-managed-blockchain-accessor-summary-list
- name: AccessorSummary
  property_count: 5
  slug: amazon-managed-blockchain-accessor-summary
- name: AccessorType
  property_count: 0
  slug: amazon-managed-blockchain-accessor-type
- name: ApprovalThresholdPolicy
  property_count: 3
  slug: amazon-managed-blockchain-approval-threshold-policy
- name: ArnString
  property_count: 0
  slug: amazon-managed-blockchain-arn-string
- name: AvailabilityZoneString
  property_count: 0
  slug: amazon-managed-blockchain-availability-zone-string
- name: ClientRequestTokenString
  property_count: 0
  slug: amazon-managed-blockchain-client-request-token-string
- name: CreateAccessorInput
  property_count: 3
  slug: amazon-managed-blockchain-create-accessor-input
- name: CreateAccessorOutput
  property_count: 2
  slug: amazon-managed-blockchain-create-accessor-output
- name: CreateMemberInput
  property_count: 3
  slug: amazon-managed-blockchain-create-member-input
- name: CreateMemberOutput
  property_count: 1
  slug: amazon-managed-blockchain-create-member-output
- name: CreateNetworkInput
  property_count: 9
  slug: amazon-managed-blockchain-create-network-input
- name: CreateNetworkOutput
  property_count: 2
  slug: amazon-managed-blockchain-create-network-output
- name: CreateNodeInput
  property_count: 4
  slug: amazon-managed-blockchain-create-node-input
- name: CreateNodeOutput
  property_count: 1
  slug: amazon-managed-blockchain-create-node-output
- name: CreateProposalInput
  property_count: 5
  slug: amazon-managed-blockchain-create-proposal-input
- name: CreateProposalOutput
  property_count: 1
  slug: amazon-managed-blockchain-create-proposal-output
- name: DeleteAccessorInput
  property_count: 0
  slug: amazon-managed-blockchain-delete-accessor-input
- name: DeleteAccessorOutput
  property_count: 0
  slug: amazon-managed-blockchain-delete-accessor-output
- name: DeleteMemberInput
  property_count: 0
  slug: amazon-managed-blockchain-delete-member-input
- name: DeleteMemberOutput
  property_count: 0
  slug: amazon-managed-blockchain-delete-member-output
- name: DeleteNodeInput
  property_count: 0
  slug: amazon-managed-blockchain-delete-node-input
- name: DeleteNodeOutput
  property_count: 0
  slug: amazon-managed-blockchain-delete-node-output
- name: DescriptionString
  property_count: 0
  slug: amazon-managed-blockchain-description-string
- name: Edition
  property_count: 0
  slug: amazon-managed-blockchain-edition
- name: Enabled
  property_count: 0
  slug: amazon-managed-blockchain-enabled
- name: Framework
  property_count: 0
  slug: amazon-managed-blockchain-framework
- name: FrameworkVersionString
  property_count: 0
  slug: amazon-managed-blockchain-framework-version-string
- name: GetAccessorInput
  property_count: 0
  slug: amazon-managed-blockchain-get-accessor-input
- name: GetAccessorOutput
  property_count: 1
  slug: amazon-managed-blockchain-get-accessor-output
- name: GetMemberInput
  property_count: 0
  slug: amazon-managed-blockchain-get-member-input
- name: GetMemberOutput
  property_count: 1
  slug: amazon-managed-blockchain-get-member-output
- name: GetNetworkInput
  property_count: 0
  slug: amazon-managed-blockchain-get-network-input
- name: GetNetworkOutput
  property_count: 1
  slug: amazon-managed-blockchain-get-network-output
- name: GetNodeInput
  property_count: 0
  slug: amazon-managed-blockchain-get-node-input
- name: GetNodeOutput
  property_count: 1
  slug: amazon-managed-blockchain-get-node-output
- name: GetProposalInput
  property_count: 0
  slug: amazon-managed-blockchain-get-proposal-input
- name: GetProposalOutput
  property_count: 1
  slug: amazon-managed-blockchain-get-proposal-output
- name: GetTransactionInput
  property_count: 3
  slug: amazon-managed-blockchain-get-transaction-input
- name: IllegalActionException
  property_count: 0
  slug: amazon-managed-blockchain-illegal-action-exception
- name: InputTagMap
  property_count: 0
  slug: amazon-managed-blockchain-input-tag-map
- name: InstanceTypeString
  property_count: 0
  slug: amazon-managed-blockchain-instance-type-string
- name: InternalServiceErrorException
  property_count: 0
  slug: amazon-managed-blockchain-internal-service-error-exception
- name: InvalidRequestException
  property_count: 0
  slug: amazon-managed-blockchain-invalid-request-exception
- name: InvitationList
  property_count: 0
  slug: amazon-managed-blockchain-invitation-list
- name: Invitation
  property_count: 6
  slug: amazon-managed-blockchain-invitation
- name: InvitationStatus
  property_count: 0
  slug: amazon-managed-blockchain-invitation-status
- name: InviteActionList
  property_count: 0
  slug: amazon-managed-blockchain-invite-action-list
- name: InviteAction
  property_count: 1
  slug: amazon-managed-blockchain-invite-action
- name: IsOwned
  property_count: 0
  slug: amazon-managed-blockchain-is-owned
- name: ListAccessorsInput
  property_count: 0
  slug: amazon-managed-blockchain-list-accessors-input
- name: ListAccessorsOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-accessors-output
- name: ListAssetContractsInput
  property_count: 3
  slug: amazon-managed-blockchain-list-asset-contracts-input
- name: ListFilteredTransactionEventsInput
  property_count: 8
  slug: amazon-managed-blockchain-list-filtered-transaction-events-input
- name: ListInvitationsInput
  property_count: 0
  slug: amazon-managed-blockchain-list-invitations-input
- name: ListInvitationsOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-invitations-output
- name: ListMembersInput
  property_count: 0
  slug: amazon-managed-blockchain-list-members-input
- name: ListMembersOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-members-output
- name: ListNetworksInput
  property_count: 0
  slug: amazon-managed-blockchain-list-networks-input
- name: ListNetworksOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-networks-output
- name: ListNodesInput
  property_count: 0
  slug: amazon-managed-blockchain-list-nodes-input
- name: ListNodesOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-nodes-output
- name: ListProposalVotesInput
  property_count: 0
  slug: amazon-managed-blockchain-list-proposal-votes-input
- name: ListProposalVotesOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-proposal-votes-output
- name: ListProposalsInput
  property_count: 0
  slug: amazon-managed-blockchain-list-proposals-input
- name: ListProposalsOutput
  property_count: 2
  slug: amazon-managed-blockchain-list-proposals-output
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-managed-blockchain-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-managed-blockchain-list-tags-for-resource-response
- name: ListTokenBalancesInput
  property_count: 4
  slug: amazon-managed-blockchain-list-token-balances-input
- name: ListTransactionEventsInput
  property_count: 5
  slug: amazon-managed-blockchain-list-transaction-events-input
- name: ListTransactionsInput
  property_count: 8
  slug: amazon-managed-blockchain-list-transactions-input
- name: LogConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-log-configuration
- name: LogConfigurations
  property_count: 1
  slug: amazon-managed-blockchain-log-configurations
- name: MemberConfiguration
  property_count: 6
  slug: amazon-managed-blockchain-member-configuration
- name: MemberFabricAttributes
  property_count: 2
  slug: amazon-managed-blockchain-member-fabric-attributes
- name: MemberFabricConfiguration
  property_count: 2
  slug: amazon-managed-blockchain-member-fabric-configuration
- name: MemberFabricLogPublishingConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-member-fabric-log-publishing-configuration
- name: MemberFrameworkAttributes
  property_count: 1
  slug: amazon-managed-blockchain-member-framework-attributes
- name: MemberFrameworkConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-member-framework-configuration
- name: MemberListMaxResults
  property_count: 0
  slug: amazon-managed-blockchain-member-list-max-results
- name: MemberLogPublishingConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-member-log-publishing-configuration
- name: Member
  property_count: 11
  slug: amazon-managed-blockchain-member
- name: MemberStatus
  property_count: 0
  slug: amazon-managed-blockchain-member-status
- name: MemberSummaryList
  property_count: 0
  slug: amazon-managed-blockchain-member-summary-list
- name: MemberSummary
  property_count: 7
  slug: amazon-managed-blockchain-member-summary
- name: NameString
  property_count: 0
  slug: amazon-managed-blockchain-name-string
- name: NetworkEthereumAttributes
  property_count: 1
  slug: amazon-managed-blockchain-network-ethereum-attributes
- name: NetworkFabricAttributes
  property_count: 2
  slug: amazon-managed-blockchain-network-fabric-attributes
- name: NetworkFabricConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-network-fabric-configuration
- name: NetworkFrameworkAttributes
  property_count: 2
  slug: amazon-managed-blockchain-network-framework-attributes
- name: NetworkFrameworkConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-network-framework-configuration
- name: NetworkListMaxResults
  property_count: 0
  slug: amazon-managed-blockchain-network-list-max-results
- name: NetworkMemberNameString
  property_count: 0
  slug: amazon-managed-blockchain-network-member-name-string
- name: Network
  property_count: 12
  slug: amazon-managed-blockchain-network
- name: NetworkStatus
  property_count: 0
  slug: amazon-managed-blockchain-network-status
- name: NetworkSummaryList
  property_count: 0
  slug: amazon-managed-blockchain-network-summary-list
- name: NetworkSummary
  property_count: 8
  slug: amazon-managed-blockchain-network-summary
- name: NodeConfiguration
  property_count: 4
  slug: amazon-managed-blockchain-node-configuration
- name: NodeEthereumAttributes
  property_count: 2
  slug: amazon-managed-blockchain-node-ethereum-attributes
- name: NodeFabricAttributes
  property_count: 2
  slug: amazon-managed-blockchain-node-fabric-attributes
- name: NodeFabricLogPublishingConfiguration
  property_count: 2
  slug: amazon-managed-blockchain-node-fabric-log-publishing-configuration
- name: NodeFrameworkAttributes
  property_count: 2
  slug: amazon-managed-blockchain-node-framework-attributes
- name: NodeListMaxResults
  property_count: 0
  slug: amazon-managed-blockchain-node-list-max-results
- name: NodeLogPublishingConfiguration
  property_count: 1
  slug: amazon-managed-blockchain-node-log-publishing-configuration
- name: Node
  property_count: 13
  slug: amazon-managed-blockchain-node
- name: NodeStatus
  property_count: 0
  slug: amazon-managed-blockchain-node-status
- name: NodeSummaryList
  property_count: 0
  slug: amazon-managed-blockchain-node-summary-list
- name: NodeSummary
  property_count: 6
  slug: amazon-managed-blockchain-node-summary
- name: OutputTagMap
  property_count: 0
  slug: amazon-managed-blockchain-output-tag-map
- name: PaginationToken
  property_count: 0
  slug: amazon-managed-blockchain-pagination-token
- name: PasswordString
  property_count: 0
  slug: amazon-managed-blockchain-password-string
- name: PrincipalString
  property_count: 0
  slug: amazon-managed-blockchain-principal-string
- name: ProposalActions
  property_count: 2
  slug: amazon-managed-blockchain-proposal-actions
- name: ProposalDurationInt
  property_count: 0
  slug: amazon-managed-blockchain-proposal-duration-int
- name: ProposalListMaxResults
  property_count: 0
  slug: amazon-managed-blockchain-proposal-list-max-results
- name: Proposal
  property_count: 14
  slug: amazon-managed-blockchain-proposal
- name: ProposalStatus
  property_count: 0
  slug: amazon-managed-blockchain-proposal-status
- name: ProposalSummaryList
  property_count: 0
  slug: amazon-managed-blockchain-proposal-summary-list
- name: ProposalSummary
  property_count: 8
  slug: amazon-managed-blockchain-proposal-summary
- name: ProposalVoteList
  property_count: 0
  slug: amazon-managed-blockchain-proposal-vote-list
- name: RejectInvitationInput
  property_count: 0
  slug: amazon-managed-blockchain-reject-invitation-input
- name: RejectInvitationOutput
  property_count: 0
  slug: amazon-managed-blockchain-reject-invitation-output
- name: RemoveActionList
  property_count: 0
  slug: amazon-managed-blockchain-remove-action-list
- name: RemoveAction
  property_count: 1
  slug: amazon-managed-blockchain-remove-action
- name: ResourceAlreadyExistsException
  property_count: 0
  slug: amazon-managed-blockchain-resource-already-exists-exception
- name: ResourceIdString
  property_count: 0
  slug: amazon-managed-blockchain-resource-id-string
- name: ResourceLimitExceededException
  property_count: 0
  slug: amazon-managed-blockchain-resource-limit-exceeded-exception
- name: ResourceNotFoundException
  property_count: 0
  slug: amazon-managed-blockchain-resource-not-found-exception
- name: ResourceNotReadyException
  property_count: 0
  slug: amazon-managed-blockchain-resource-not-ready-exception
- name: StateDBType
  property_count: 0
  slug: amazon-managed-blockchain-state-db-type
- name: String
  property_count: 0
  slug: amazon-managed-blockchain-string
- name: TagKeyList
  property_count: 0
  slug: amazon-managed-blockchain-tag-key-list
- name: TagKey
  property_count: 0
  slug: amazon-managed-blockchain-tag-key
- name: TagResourceRequest
  property_count: 1
  slug: amazon-managed-blockchain-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-managed-blockchain-tag-resource-response
- name: TagValue
  property_count: 0
  slug: amazon-managed-blockchain-tag-value
- name: ThresholdComparator
  property_count: 0
  slug: amazon-managed-blockchain-threshold-comparator
- name: ThresholdPercentageInt
  property_count: 0
  slug: amazon-managed-blockchain-threshold-percentage-int
- name: ThrottlingException
  property_count: 0
  slug: amazon-managed-blockchain-throttling-exception
- name: Timestamp
  property_count: 0
  slug: amazon-managed-blockchain-timestamp
- name: TooManyTagsException
  property_count: 0
  slug: amazon-managed-blockchain-too-many-tags-exception
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-managed-blockchain-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-managed-blockchain-untag-resource-response
- name: UpdateMemberInput
  property_count: 1
  slug: amazon-managed-blockchain-update-member-input
- name: UpdateMemberOutput
  property_count: 0
  slug: amazon-managed-blockchain-update-member-output
- name: UpdateNodeInput
  property_count: 2
  slug: amazon-managed-blockchain-update-node-input
- name: UpdateNodeOutput
  property_count: 0
  slug: amazon-managed-blockchain-update-node-output
- name: UsernameString
  property_count: 0
  slug: amazon-managed-blockchain-username-string
- name: VoteCount
  property_count: 0
  slug: amazon-managed-blockchain-vote-count
- name: VoteOnProposalInput
  property_count: 2
  slug: amazon-managed-blockchain-vote-on-proposal-input
- name: VoteOnProposalOutput
  property_count: 0
  slug: amazon-managed-blockchain-vote-on-proposal-output
- name: VoteSummary
  property_count: 3
  slug: amazon-managed-blockchain-vote-summary
- name: VoteValue
  property_count: 0
  slug: amazon-managed-blockchain-vote-value
- name: VotingPolicy
  property_count: 1
  slug: amazon-managed-blockchain-voting-policy
json_structures:
- name: Amazon Managed Blockchain Access Denied Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-access-denied-exception-structure
- name: Amazon Managed Blockchain Accessor Billing Token String Structure
  property_count: 0
  slug: amazon-managed-blockchain-accessor-billing-token-string-structure
- name: Amazon Managed Blockchain Accessor List Max Results Structure
  property_count: 0
  slug: amazon-managed-blockchain-accessor-list-max-results-structure
- name: Amazon Managed Blockchain Accessor Status Structure
  property_count: 0
  slug: amazon-managed-blockchain-accessor-status-structure
- name: Amazon Managed Blockchain Accessor Structure
  property_count: 7
  slug: amazon-managed-blockchain-accessor-structure
- name: Amazon Managed Blockchain Accessor Summary List Structure
  property_count: 0
  slug: amazon-managed-blockchain-accessor-summary-list-structure
- name: Amazon Managed Blockchain Accessor Summary Structure
  property_count: 5
  slug: amazon-managed-blockchain-accessor-summary-structure
- name: Amazon Managed Blockchain Accessor Type Structure
  property_count: 0
  slug: amazon-managed-blockchain-accessor-type-structure
- name: Amazon Managed Blockchain Approval Threshold Policy Structure
  property_count: 3
  slug: amazon-managed-blockchain-approval-threshold-policy-structure
- name: Amazon Managed Blockchain Arn String Structure
  property_count: 0
  slug: amazon-managed-blockchain-arn-string-structure
- name: Amazon Managed Blockchain Availability Zone String Structure
  property_count: 0
  slug: amazon-managed-blockchain-availability-zone-string-structure
- name: Amazon Managed Blockchain Client Request Token String Structure
  property_count: 0
  slug: amazon-managed-blockchain-client-request-token-string-structure
- name: Amazon Managed Blockchain Create Accessor Input Structure
  property_count: 3
  slug: amazon-managed-blockchain-create-accessor-input-structure
- name: Amazon Managed Blockchain Create Accessor Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-create-accessor-output-structure
- name: Amazon Managed Blockchain Create Member Input Structure
  property_count: 3
  slug: amazon-managed-blockchain-create-member-input-structure
- name: Amazon Managed Blockchain Create Member Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-create-member-output-structure
- name: Amazon Managed Blockchain Create Network Input Structure
  property_count: 9
  slug: amazon-managed-blockchain-create-network-input-structure
- name: Amazon Managed Blockchain Create Network Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-create-network-output-structure
- name: Amazon Managed Blockchain Create Node Input Structure
  property_count: 4
  slug: amazon-managed-blockchain-create-node-input-structure
- name: Amazon Managed Blockchain Create Node Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-create-node-output-structure
- name: Amazon Managed Blockchain Create Proposal Input Structure
  property_count: 5
  slug: amazon-managed-blockchain-create-proposal-input-structure
- name: Amazon Managed Blockchain Create Proposal Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-create-proposal-output-structure
- name: Amazon Managed Blockchain Delete Accessor Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-delete-accessor-input-structure
- name: Amazon Managed Blockchain Delete Accessor Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-delete-accessor-output-structure
- name: Amazon Managed Blockchain Delete Member Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-delete-member-input-structure
- name: Amazon Managed Blockchain Delete Member Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-delete-member-output-structure
- name: Amazon Managed Blockchain Delete Node Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-delete-node-input-structure
- name: Amazon Managed Blockchain Delete Node Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-delete-node-output-structure
- name: Amazon Managed Blockchain Description String Structure
  property_count: 0
  slug: amazon-managed-blockchain-description-string-structure
- name: Amazon Managed Blockchain Edition Structure
  property_count: 0
  slug: amazon-managed-blockchain-edition-structure
- name: Amazon Managed Blockchain Enabled Structure
  property_count: 0
  slug: amazon-managed-blockchain-enabled-structure
- name: Amazon Managed Blockchain Framework Structure
  property_count: 0
  slug: amazon-managed-blockchain-framework-structure
- name: Amazon Managed Blockchain Framework Version String Structure
  property_count: 0
  slug: amazon-managed-blockchain-framework-version-string-structure
- name: Amazon Managed Blockchain Get Accessor Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-get-accessor-input-structure
- name: Amazon Managed Blockchain Get Accessor Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-get-accessor-output-structure
- name: Amazon Managed Blockchain Get Member Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-get-member-input-structure
- name: Amazon Managed Blockchain Get Member Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-get-member-output-structure
- name: Amazon Managed Blockchain Get Network Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-get-network-input-structure
- name: Amazon Managed Blockchain Get Network Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-get-network-output-structure
- name: Amazon Managed Blockchain Get Node Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-get-node-input-structure
- name: Amazon Managed Blockchain Get Node Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-get-node-output-structure
- name: Amazon Managed Blockchain Get Proposal Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-get-proposal-input-structure
- name: Amazon Managed Blockchain Get Proposal Output Structure
  property_count: 1
  slug: amazon-managed-blockchain-get-proposal-output-structure
- name: Amazon Managed Blockchain Illegal Action Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-illegal-action-exception-structure
- name: Amazon Managed Blockchain Input Tag Map Structure
  property_count: 0
  slug: amazon-managed-blockchain-input-tag-map-structure
- name: Amazon Managed Blockchain Instance Type String Structure
  property_count: 0
  slug: amazon-managed-blockchain-instance-type-string-structure
- name: Amazon Managed Blockchain Internal Service Error Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-internal-service-error-exception-structure
- name: Amazon Managed Blockchain Invalid Request Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-invalid-request-exception-structure
- name: Amazon Managed Blockchain Invitation List Structure
  property_count: 0
  slug: amazon-managed-blockchain-invitation-list-structure
- name: Amazon Managed Blockchain Invitation Status Structure
  property_count: 0
  slug: amazon-managed-blockchain-invitation-status-structure
- name: Amazon Managed Blockchain Invitation Structure
  property_count: 6
  slug: amazon-managed-blockchain-invitation-structure
- name: Amazon Managed Blockchain Invite Action List Structure
  property_count: 0
  slug: amazon-managed-blockchain-invite-action-list-structure
- name: Amazon Managed Blockchain Invite Action Structure
  property_count: 1
  slug: amazon-managed-blockchain-invite-action-structure
- name: Amazon Managed Blockchain Is Owned Structure
  property_count: 0
  slug: amazon-managed-blockchain-is-owned-structure
- name: Amazon Managed Blockchain List Accessors Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-accessors-input-structure
- name: Amazon Managed Blockchain List Accessors Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-accessors-output-structure
- name: Amazon Managed Blockchain List Invitations Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-invitations-input-structure
- name: Amazon Managed Blockchain List Invitations Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-invitations-output-structure
- name: Amazon Managed Blockchain List Members Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-members-input-structure
- name: Amazon Managed Blockchain List Members Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-members-output-structure
- name: Amazon Managed Blockchain List Networks Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-networks-input-structure
- name: Amazon Managed Blockchain List Networks Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-networks-output-structure
- name: Amazon Managed Blockchain List Nodes Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-nodes-input-structure
- name: Amazon Managed Blockchain List Nodes Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-nodes-output-structure
- name: Amazon Managed Blockchain List Proposal Votes Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-proposal-votes-input-structure
- name: Amazon Managed Blockchain List Proposal Votes Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-proposal-votes-output-structure
- name: Amazon Managed Blockchain List Proposals Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-proposals-input-structure
- name: Amazon Managed Blockchain List Proposals Output Structure
  property_count: 2
  slug: amazon-managed-blockchain-list-proposals-output-structure
- name: Amazon Managed Blockchain List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-managed-blockchain-list-tags-for-resource-request-structure
- name: Amazon Managed Blockchain List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-managed-blockchain-list-tags-for-resource-response-structure
- name: Amazon Managed Blockchain Log Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-log-configuration-structure
- name: Amazon Managed Blockchain Log Configurations Structure
  property_count: 1
  slug: amazon-managed-blockchain-log-configurations-structure
- name: Amazon Managed Blockchain Member Configuration Structure
  property_count: 6
  slug: amazon-managed-blockchain-member-configuration-structure
- name: Amazon Managed Blockchain Member Fabric Attributes Structure
  property_count: 2
  slug: amazon-managed-blockchain-member-fabric-attributes-structure
- name: Amazon Managed Blockchain Member Fabric Configuration Structure
  property_count: 2
  slug: amazon-managed-blockchain-member-fabric-configuration-structure
- name: Amazon Managed Blockchain Member Fabric Log Publishing Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-member-fabric-log-publishing-configuration-structure
- name: Amazon Managed Blockchain Member Framework Attributes Structure
  property_count: 1
  slug: amazon-managed-blockchain-member-framework-attributes-structure
- name: Amazon Managed Blockchain Member Framework Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-member-framework-configuration-structure
- name: Amazon Managed Blockchain Member List Max Results Structure
  property_count: 0
  slug: amazon-managed-blockchain-member-list-max-results-structure
- name: Amazon Managed Blockchain Member Log Publishing Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-member-log-publishing-configuration-structure
- name: Amazon Managed Blockchain Member Status Structure
  property_count: 0
  slug: amazon-managed-blockchain-member-status-structure
- name: Amazon Managed Blockchain Member Structure
  property_count: 11
  slug: amazon-managed-blockchain-member-structure
- name: Amazon Managed Blockchain Member Summary List Structure
  property_count: 0
  slug: amazon-managed-blockchain-member-summary-list-structure
- name: Amazon Managed Blockchain Member Summary Structure
  property_count: 7
  slug: amazon-managed-blockchain-member-summary-structure
- name: Amazon Managed Blockchain Name String Structure
  property_count: 0
  slug: amazon-managed-blockchain-name-string-structure
- name: Amazon Managed Blockchain Network Ethereum Attributes Structure
  property_count: 1
  slug: amazon-managed-blockchain-network-ethereum-attributes-structure
- name: Amazon Managed Blockchain Network Fabric Attributes Structure
  property_count: 2
  slug: amazon-managed-blockchain-network-fabric-attributes-structure
- name: Amazon Managed Blockchain Network Fabric Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-network-fabric-configuration-structure
- name: Amazon Managed Blockchain Network Framework Attributes Structure
  property_count: 2
  slug: amazon-managed-blockchain-network-framework-attributes-structure
- name: Amazon Managed Blockchain Network Framework Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-network-framework-configuration-structure
- name: Amazon Managed Blockchain Network List Max Results Structure
  property_count: 0
  slug: amazon-managed-blockchain-network-list-max-results-structure
- name: Amazon Managed Blockchain Network Member Name String Structure
  property_count: 0
  slug: amazon-managed-blockchain-network-member-name-string-structure
- name: Amazon Managed Blockchain Network Status Structure
  property_count: 0
  slug: amazon-managed-blockchain-network-status-structure
- name: Amazon Managed Blockchain Network Structure
  property_count: 12
  slug: amazon-managed-blockchain-network-structure
- name: Amazon Managed Blockchain Network Summary List Structure
  property_count: 0
  slug: amazon-managed-blockchain-network-summary-list-structure
- name: Amazon Managed Blockchain Network Summary Structure
  property_count: 8
  slug: amazon-managed-blockchain-network-summary-structure
- name: Amazon Managed Blockchain Node Configuration Structure
  property_count: 4
  slug: amazon-managed-blockchain-node-configuration-structure
- name: Amazon Managed Blockchain Node Ethereum Attributes Structure
  property_count: 2
  slug: amazon-managed-blockchain-node-ethereum-attributes-structure
- name: Amazon Managed Blockchain Node Fabric Attributes Structure
  property_count: 2
  slug: amazon-managed-blockchain-node-fabric-attributes-structure
- name: Amazon Managed Blockchain Node Fabric Log Publishing Configuration Structure
  property_count: 2
  slug: amazon-managed-blockchain-node-fabric-log-publishing-configuration-structure
- name: Amazon Managed Blockchain Node Framework Attributes Structure
  property_count: 2
  slug: amazon-managed-blockchain-node-framework-attributes-structure
- name: Amazon Managed Blockchain Node List Max Results Structure
  property_count: 0
  slug: amazon-managed-blockchain-node-list-max-results-structure
- name: Amazon Managed Blockchain Node Log Publishing Configuration Structure
  property_count: 1
  slug: amazon-managed-blockchain-node-log-publishing-configuration-structure
- name: Amazon Managed Blockchain Node Status Structure
  property_count: 0
  slug: amazon-managed-blockchain-node-status-structure
- name: Amazon Managed Blockchain Node Structure
  property_count: 13
  slug: amazon-managed-blockchain-node-structure
- name: Amazon Managed Blockchain Node Summary List Structure
  property_count: 0
  slug: amazon-managed-blockchain-node-summary-list-structure
- name: Amazon Managed Blockchain Node Summary Structure
  property_count: 6
  slug: amazon-managed-blockchain-node-summary-structure
- name: Amazon Managed Blockchain Output Tag Map Structure
  property_count: 0
  slug: amazon-managed-blockchain-output-tag-map-structure
- name: Amazon Managed Blockchain Pagination Token Structure
  property_count: 0
  slug: amazon-managed-blockchain-pagination-token-structure
- name: Amazon Managed Blockchain Password String Structure
  property_count: 0
  slug: amazon-managed-blockchain-password-string-structure
- name: Amazon Managed Blockchain Principal String Structure
  property_count: 0
  slug: amazon-managed-blockchain-principal-string-structure
- name: Amazon Managed Blockchain Proposal Actions Structure
  property_count: 2
  slug: amazon-managed-blockchain-proposal-actions-structure
- name: Amazon Managed Blockchain Proposal Duration Int Structure
  property_count: 0
  slug: amazon-managed-blockchain-proposal-duration-int-structure
- name: Amazon Managed Blockchain Proposal List Max Results Structure
  property_count: 0
  slug: amazon-managed-blockchain-proposal-list-max-results-structure
- name: Amazon Managed Blockchain Proposal Status Structure
  property_count: 0
  slug: amazon-managed-blockchain-proposal-status-structure
- name: Amazon Managed Blockchain Proposal Structure
  property_count: 14
  slug: amazon-managed-blockchain-proposal-structure
- name: Amazon Managed Blockchain Proposal Summary List Structure
  property_count: 0
  slug: amazon-managed-blockchain-proposal-summary-list-structure
- name: Amazon Managed Blockchain Proposal Summary Structure
  property_count: 8
  slug: amazon-managed-blockchain-proposal-summary-structure
- name: Amazon Managed Blockchain Proposal Vote List Structure
  property_count: 0
  slug: amazon-managed-blockchain-proposal-vote-list-structure
- name: Amazon Managed Blockchain Reject Invitation Input Structure
  property_count: 0
  slug: amazon-managed-blockchain-reject-invitation-input-structure
- name: Amazon Managed Blockchain Reject Invitation Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-reject-invitation-output-structure
- name: Amazon Managed Blockchain Remove Action List Structure
  property_count: 0
  slug: amazon-managed-blockchain-remove-action-list-structure
- name: Amazon Managed Blockchain Remove Action Structure
  property_count: 1
  slug: amazon-managed-blockchain-remove-action-structure
- name: Amazon Managed Blockchain Resource Already Exists Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-resource-already-exists-exception-structure
- name: Amazon Managed Blockchain Resource Id String Structure
  property_count: 0
  slug: amazon-managed-blockchain-resource-id-string-structure
- name: Amazon Managed Blockchain Resource Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-resource-limit-exceeded-exception-structure
- name: Amazon Managed Blockchain Resource Not Found Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-resource-not-found-exception-structure
- name: Amazon Managed Blockchain Resource Not Ready Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-resource-not-ready-exception-structure
- name: Amazon Managed Blockchain State Db Type Structure
  property_count: 0
  slug: amazon-managed-blockchain-state-db-type-structure
- name: Amazon Managed Blockchain String Structure
  property_count: 0
  slug: amazon-managed-blockchain-string-structure
- name: Amazon Managed Blockchain Tag Key List Structure
  property_count: 0
  slug: amazon-managed-blockchain-tag-key-list-structure
- name: Amazon Managed Blockchain Tag Key Structure
  property_count: 0
  slug: amazon-managed-blockchain-tag-key-structure
- name: Amazon Managed Blockchain Tag Resource Request Structure
  property_count: 1
  slug: amazon-managed-blockchain-tag-resource-request-structure
- name: Amazon Managed Blockchain Tag Resource Response Structure
  property_count: 0
  slug: amazon-managed-blockchain-tag-resource-response-structure
- name: Amazon Managed Blockchain Tag Value Structure
  property_count: 0
  slug: amazon-managed-blockchain-tag-value-structure
- name: Amazon Managed Blockchain Threshold Comparator Structure
  property_count: 0
  slug: amazon-managed-blockchain-threshold-comparator-structure
- name: Amazon Managed Blockchain Threshold Percentage Int Structure
  property_count: 0
  slug: amazon-managed-blockchain-threshold-percentage-int-structure
- name: Amazon Managed Blockchain Throttling Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-throttling-exception-structure
- name: Amazon Managed Blockchain Timestamp Structure
  property_count: 0
  slug: amazon-managed-blockchain-timestamp-structure
- name: Amazon Managed Blockchain Too Many Tags Exception Structure
  property_count: 0
  slug: amazon-managed-blockchain-too-many-tags-exception-structure
- name: Amazon Managed Blockchain Untag Resource Request Structure
  property_count: 0
  slug: amazon-managed-blockchain-untag-resource-request-structure
- name: Amazon Managed Blockchain Untag Resource Response Structure
  property_count: 0
  slug: amazon-managed-blockchain-untag-resource-response-structure
- name: Amazon Managed Blockchain Update Member Input Structure
  property_count: 1
  slug: amazon-managed-blockchain-update-member-input-structure
- name: Amazon Managed Blockchain Update Member Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-update-member-output-structure
- name: Amazon Managed Blockchain Update Node Input Structure
  property_count: 2
  slug: amazon-managed-blockchain-update-node-input-structure
- name: Amazon Managed Blockchain Update Node Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-update-node-output-structure
- name: Amazon Managed Blockchain Username String Structure
  property_count: 0
  slug: amazon-managed-blockchain-username-string-structure
- name: Amazon Managed Blockchain Vote Count Structure
  property_count: 0
  slug: amazon-managed-blockchain-vote-count-structure
- name: Amazon Managed Blockchain Vote On Proposal Input Structure
  property_count: 2
  slug: amazon-managed-blockchain-vote-on-proposal-input-structure
- name: Amazon Managed Blockchain Vote On Proposal Output Structure
  property_count: 0
  slug: amazon-managed-blockchain-vote-on-proposal-output-structure
- name: Amazon Managed Blockchain Vote Summary Structure
  property_count: 3
  slug: amazon-managed-blockchain-vote-summary-structure
- name: Amazon Managed Blockchain Vote Value Structure
  property_count: 0
  slug: amazon-managed-blockchain-vote-value-structure
- name: Amazon Managed Blockchain Voting Policy Structure
  property_count: 1
  slug: amazon-managed-blockchain-voting-policy-structure
jsonld:
- class_count: 93
  name: Amazon Managed Blockchain Context
  property_count: 68
  slug: amazon-managed-blockchain-context
layout: provider
modified: '2026-09-16'
name: Amazon Managed Blockchain
nav: Providers
network: true
overview: 'Amazon Managed Blockchain is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Accessors API, Invitations API, Networks API, and 2 more. Tagged areas include Amazon Web Services, Blockchain, Distributed Ledger, Hyperledger Fabric, and Ethereum.


  The Amazon Managed Blockchain catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Managed Blockchain''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 48 more developer resources.'
plans:
- name: Amazon Managed Blockchain Plans Pricing
  plan_count: 5
  slug: amazon-managed-blockchain-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 14
  name: Amazon Managed Blockchain Rate Limits
  slug: amazon-managed-blockchain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Managed Blockchain — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-managed-blockchain-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Managed Blockchain API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: amazon-managed-blockchain-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Managed Blockchain API Rules
  rule_count: 23
  severity_counts:
    error: 7
    hint: 0
    info: 5
    warn: 11
  slug: amazon-managed-blockchain-spectral-rules
score:
  band: exemplar
  composite: 80.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 76.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.26
  coverage:
    artifact_dirs: 48
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 72.7
    discoverability: 91.1
    operational_transparency: 78.6
  previous_composite: 80.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-managed-blockchain/amazon-managed-blockchain-2026-06-20T171732.png
security:
- kind: authentication
  name: Amazon Managed Blockchain Authentication
  slug: amazon-managed-blockchain-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Managed Blockchain Domain Security
  slug: amazon-managed-blockchain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Managed Blockchain Vulnerability Disclosure
  slug: amazon-managed-blockchain-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Managed Blockchain Trust Center
  slug: amazon-managed-blockchain-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: provision-fabric-node
  slug: amazon-managed-blockchain-provision-fabric-node
  url: https://artifacts.apis.io/amazon-managed-blockchain/skills/amazon-managed-blockchain-provision-fabric-node.md
- name: query-token-balances
  slug: amazon-managed-blockchain-query-token-balances
  url: https://artifacts.apis.io/amazon-managed-blockchain/skills/amazon-managed-blockchain-query-token-balances.md
slug: amazon-managed-blockchain
tags:
- Amazon Web Services
- Blockchain
- Distributed Ledger
- Hyperledger Fabric
- Ethereum
use_cases:
- description: Track products through supply chains with immutable blockchain records shared across organizations.
  name: Supply Chain Transparency
- description: Automate financial settlement processes with smart contracts on Hyperledger Fabric.
  name: Financial Settlement
- description: Share patient data securely across healthcare providers using blockchain consent records.
  name: Healthcare Data Sharing
- description: Manage digital assets and NFTs on Ethereum through a fully managed blockchain service.
  name: Digital Asset Management
website: https://aws.amazon.com/managed-blockchain/
---
