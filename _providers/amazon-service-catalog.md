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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 3
  name: Amazon Service Catalog Agentic Access
  operation_count: 90
  slug: amazon-service-catalog-agentic-access
  summary_line: 90 operations · 67 acting · 3 human-in-the-loop
api_count: 16
apis:
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: Portfolio management operations
  name: Amazon Service Catalog Portfolios API
  phrasing_intents:
  - id: CreatePortfolio
    intent: Create a portfolio
    question: How do I create a portfolio to organize my products?
  - id: DeletePortfolio
    intent: Delete a portfolio
    question: How do I delete a portfolio I no longer use?
  - id: DescribePortfolio
    intent: Describe a portfolio
    question: What details are stored for a portfolio?
  - id: ListPortfolios
    intent: List portfolios
    question: Which portfolios exist in my catalog?
  - id: ListPortfoliosForProduct
    intent: List portfolios a product is in
    question: Which portfolios contain a given product?
  - id: UpdatePortfolio
    intent: Update a portfolio
    question: How do I rename a portfolio?
  phrasing_ops: 6
  slug: amazon-service-catalog-portfolios-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: Product management operations
  name: Amazon Service Catalog Products API
  phrasing_intents:
  - id: AssociateProductWithPortfolio
    intent: Add a product to a portfolio
    question: How do I make a product available in a portfolio?
  - id: CreateProduct
    intent: Create a product
    question: How do I create a new product in Service Catalog?
  - id: DeleteProduct
    intent: Delete a product
    question: How do I delete a product I no longer offer?
  - id: DescribeProduct
    intent: Get a product's details
    question: What is the owner and type of a product?
  - id: DisassociateProductFromPortfolio
    intent: Remove a product from a portfolio
    question: How do I take a product out of a portfolio?
  - id: SearchProducts
    intent: Search products
    question: Which products can I access?
  - id: UpdateProduct
    intent: Update a product
    question: How do I change the owner or support email of a product?
  phrasing_ops: 7
  slug: amazon-service-catalog-products-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: Provisioned product management
  name: Amazon Service Catalog Provisioned Products API
  phrasing_intents:
  - id: DescribeProvisionedProduct
    intent: Get details of a provisioned product
    question: What is the status of a product I provisioned in Service Catalog?
  - id: SearchProvisionedProducts
    intent: Search provisioned products
    question: Which provisioned products have been created in my account?
  - id: UpdateProvisionedProduct
    intent: Update a provisioned product's configuration
    question: Can I change the configuration of a provisioned product after it's deployed?
  - id: ProvisionProduct
    intent: Provision a product into a provisioned product
    question: How do I provision a product into a provisioned product?
  - id: TerminateProvisionedProduct
    intent: Terminate a provisioned product
    question: How do I terminate a provisioned product I no longer need?
  phrasing_ops: 5
  slug: amazon-service-catalog-provisioned-products-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Budget API from Amazon Service Catalog — 3 operation(s) for service catalog budget.
  name: Amazon Service Catalog Service Catalog Budget API
  phrasing_intents:
  - id: AssociateBudgetWithResource
    intent: Associate a budget with a portfolio or product
    question: How do I attach a budget to a portfolio or product?
  - id: DisassociateBudgetFromResource
    intent: Remove a budget from a portfolio or product
    question: How do I unlink a budget from a portfolio?
  - id: ListBudgetsForResource
    intent: List budgets attached to a resource
    question: Which budgets are attached to a portfolio or product?
  phrasing_ops: 3
  slug: amazon-service-catalog-budget-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Constraint API from Amazon Service Catalog — 5 operation(s) for service catalog constraint.
  name: Amazon Service Catalog Service Catalog Constraint API
  phrasing_intents:
  - id: CreateConstraint
    intent: Create a portfolio constraint
    question: How do I restrict what a user can launch from a product in Service Catalog?
  - id: DeleteConstraint
    intent: Delete a portfolio constraint
    question: How do I remove a constraint from a product?
  - id: DescribeConstraint
    intent: Get a portfolio constraint
    question: What type and parameters does a given constraint have?
  - id: ListConstraintsForPortfolio
    intent: List constraints on a product
    question: Which constraints apply to a product in my portfolio?
  - id: UpdateConstraint
    intent: Update a portfolio constraint
    question: How do I change the parameters of an existing constraint?
  phrasing_ops: 5
  slug: amazon-service-catalog-constraint-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Operations API from Amazon Service Catalog — 29 operation(s) for service catalog operations.
  name: Amazon Service Catalog Service Catalog Operations API
  phrasing_intents:
  - id: CopyProduct
    intent: Copy a product to another account or region
    question: How do I copy a product from one account to another?
  - id: NotifyProvisionProductEngineWorkflowResult
    intent: Report a provisioning engine workflow result
    question: How do I tell Service Catalog whether a Terraform product provisioning workflow succeeded?
  - id: NotifyTerminateProvisionedProductEngineWorkflowResult
    intent: Report a termination engine workflow result
    question: How do I report that a Terraform product termination workflow failed?
  - id: NotifyUpdateProvisionedProductEngineWorkflowResult
    intent: Report an update engine workflow result
    question: How do I report that a Terraform product update workflow failed?
  - id: ProvisionProduct
    intent: Provision a product into a provisioned product
    question: How do I launch a product into a provisioned product?
  - id: ScanProvisionedProducts
    intent: List provisioned products
    question: Which provisioned products exist in my account?
  - id: TerminateProvisionedProduct
    intent: Terminate a provisioned product
    question: How do I terminate a provisioned product?
  - id: DescribeCopyProductStatus
    intent: Check a copy product operation
    question: Has my product copy finished?
  phrasing_ops: 33
  slug: amazon-service-catalog-operations-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Portfolio Share API from Amazon Service Catalog — 6 operation(s) for service catalog portfolio share.
  name: Amazon Service Catalog Service Catalog Portfolio Share API
  phrasing_intents:
  - id: AcceptPortfolioShare
    intent: Accept a shared portfolio
    question: How do I accept a portfolio that was shared with me?
  - id: CreatePortfolioShare
    intent: Share a portfolio with an account or organization
    question: How do I share a portfolio with a specific AWS account?
  - id: DeletePortfolioShare
    intent: Stop sharing a portfolio with an account or organization
    question: How do I stop sharing a portfolio with an account that already imported it?
  - id: DescribePortfolioShares
    intent: List shares of a portfolio
    question: Which accounts or organizations has a portfolio been shared with?
  - id: RejectPortfolioShare
    intent: Decline an offer to share a portfolio
    question: How do I turn down an offer to share a portfolio with me?
  - id: UpdatePortfolioShare
    intent: Update a shared portfolio's settings
    question: How do I turn TagOptions sharing on or off for an existing portfolio share?
  phrasing_ops: 6
  slug: amazon-service-catalog-portfolio-share-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Principal API from Amazon Service Catalog — 3 operation(s) for service catalog principal.
  name: Amazon Service Catalog Service Catalog Principal API
  phrasing_intents:
  - id: AssociatePrincipalWithPortfolio
    intent: Share a portfolio with a principal
    question: How do I let a user or role in another account launch products from my portfolio?
  - id: DisassociatePrincipalFromPortfolio
    intent: Revoke a principal's access to a portfolio
    question: How do I stop a user or role from launching products from my portfolio?
  - id: ListPrincipalsForPortfolio
    intent: List who has access to a portfolio
    question: Which users and roles can launch products from this portfolio?
  phrasing_ops: 3
  slug: amazon-service-catalog-principal-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Provisioned Product Plan API from Amazon Service Catalog — 5 operation(s) for service catalog provisioned product plan.
  name: Amazon Service Catalog Service Catalog Provisioned Product Plan API
  phrasing_intents:
  - id: CreateProvisionedProductPlan
    intent: Create a plan to provision or update a product
    question: How do I create a plan that provisions a new product?
  - id: DeleteProvisionedProductPlan
    intent: Delete a provisioned product plan
    question: How do I delete a plan I created for a provisioned product?
  - id: DescribeProvisionedProductPlan
    intent: Describe the resource changes in a plan
    question: What resources will change when I execute a plan?
  - id: ExecuteProvisionedProductPlan
    intent: Execute a provisioned product plan
    question: How do I provision or update a product from its plan?
  - id: ListProvisionedProductPlans
    intent: List provisioned product plans
    question: Which plans exist for a provisioned product?
  phrasing_ops: 5
  slug: amazon-service-catalog-provisioned-product-plan-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Provisioning Artifact API from Amazon Service Catalog — 6 operation(s) for service catalog provisioning artifact.
  name: Amazon Service Catalog Service Catalog Provisioning Artifact API
  phrasing_intents:
  - id: CreateProvisioningArtifact
    intent: Create a product version
    question: How do I add a new version to a product?
  - id: DeleteProvisioningArtifact
    intent: Delete a product version
    question: How do I remove an old version from a product?
  - id: DescribeProvisioningArtifact
    intent: Get a product version's details
    question: What template and parameters does a product version use?
  - id: ListProvisioningArtifacts
    intent: List a product's versions
    question: Which versions exist for a product?
  - id: ListProvisioningArtifactsForServiceAction
    intent: List versions for a self-service action
    question: Which product versions can a self-service action provision?
  - id: UpdateProvisioningArtifact
    intent: Update a product version
    question: How do I rename or deactivate a product version?
  phrasing_ops: 6
  slug: amazon-service-catalog-provisioning-artifact-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Service Action API from Amazon Service Catalog — 10 operation(s) for service catalog service action.
  name: Amazon Service Catalog Service Catalog Service Action API
  phrasing_intents:
  - id: AssociateServiceActionWithProvisioningArtifact
    intent: Link a self-service action to a product version
    question: How do I make a self-service action available on a product version?
  - id: BatchAssociateServiceActionWithProvisioningArtifact
    intent: Link several self-service actions to product versions
    question: Can I link many self-service actions to provisioning artifacts at once?
  - id: BatchDisassociateServiceActionFromProvisioningArtifact
    intent: Unlink several self-service actions from product versions
    question: Can I remove several self-service actions from product versions in one call?
  - id: CreateServiceAction
    intent: Create a self-service action
    question: How do I create a self-service action that users can run?
  - id: DeleteServiceAction
    intent: Delete a self-service action
    question: How do I delete a self-service action?
  - id: DescribeServiceAction
    intent: Describe a self-service action
    question: What does a particular self-service action define?
  - id: DisassociateServiceActionFromProvisioningArtifact
    intent: Remove a self-service action from a provisioning artifact
    question: How do I stop a self-service action from running on a product?
  - id: ListServiceActions
    intent: List all self-service actions
    question: Which self-service actions are available in my account?
  phrasing_ops: 10
  slug: amazon-service-catalog-service-action-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Tag Option API from Amazon Service Catalog — 7 operation(s) for service catalog tag option.
  name: Amazon Service Catalog Service Catalog Tag Option API
  phrasing_intents:
  - id: AssociateTagOptionWithResource
    intent: Associate a tag option with a product or portfolio
    question: How do I attach a tag option to a product or portfolio?
  - id: CreateTagOption
    intent: Create a tag option
    question: How do I create a tag option for tagging products and portfolios?
  - id: DeleteTagOption
    intent: Delete a tag option
    question: How do I delete a tag option I no longer need?
  - id: DescribeTagOption
    intent: Get a tag option's details
    question: What key and value does a tag option have?
  - id: DisassociateTagOptionFromResource
    intent: Remove a tag option from a product or portfolio
    question: How do I detach a tag option from a product or portfolio?
  - id: ListTagOptions
    intent: List tag options
    question: Which tag options exist in my Service Catalog?
  - id: UpdateTagOption
    intent: Update a tag option's value or active state
    question: How do I change the value of an existing tag option?
  phrasing_ops: 7
  slug: amazon-service-catalog-tag-option-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Applications API from Amazon Service Catalog — 2 operation(s) for service catalog applications.
  name: Amazon Service Catalog Service Catalog Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an application
    question: How do I create a new application as the top of a resource hierarchy?
  - id: ListApplications
    intent: List my applications
    question: Which applications have I created in Service Catalog Applications?
  - id: DeleteApplication
    intent: Delete an application
    question: How do I delete an application I no longer need?
  - id: GetApplication
    intent: Get an application's metadata
    question: What metadata is stored for one of my applications?
  - id: UpdateApplication
    intent: Update an application
    question: Can I change the description of an existing application?
  phrasing_ops: 5
  slug: amazon-service-catalog-applications-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Attribute Groups API from Amazon Service Catalog — 4 operation(s) for service catalog attribute groups.
  name: Amazon Service Catalog Service Catalog Attribute Groups API
  phrasing_intents:
  - id: AssociateAttributeGroup
    intent: Attach an attribute group to an application
    question: How do I add custom metadata attributes to an application?
  - id: DisassociateAttributeGroup
    intent: Detach an attribute group from an application
    question: How do I remove custom attributes from an application?
  - id: CreateAttributeGroup
    intent: Create an attribute group
    question: How do I create a container for custom attributes on an application?
  - id: ListAttributeGroups
    intent: List attribute groups
    question: Which attribute groups have I created for tagging applications?
  - id: DeleteAttributeGroup
    intent: Delete an attribute group
    question: How do I delete an attribute group I no longer use?
  - id: GetAttributeGroup
    intent: Get an attribute group
    question: What attributes does a particular attribute group hold?
  - id: UpdateAttributeGroup
    intent: Update an attribute group
    question: How do I change the attributes in an existing attribute group?
  - id: ListAssociatedAttributeGroups
    intent: List attribute groups attached to an application
    question: Which attribute groups are attached to a given application?
  phrasing_ops: 8
  slug: amazon-service-catalog-attribute-groups-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Resources API from Amazon Service Catalog — 2 operation(s) for service catalog resources.
  name: Amazon Service Catalog Service Catalog Resources API
  phrasing_intents:
  - id: ListResourcesForTagOption
    intent: List resources tagged with a TagOption
    question: Which portfolios and products are tagged with a given TagOption?
  - id: AssociateResource
    intent: Associate a resource with an application
    question: How do I link a portfolio to an application?
  - id: DisassociateResource
    intent: Remove a resource from an application
    question: How do I unlink a resource from an application?
  - id: GetAssociatedResource
    intent: Get a resource associated with an application
    question: What resource is linked to my application?
  - id: ListAssociatedResources
    intent: List resources linked to an application
    question: Which resources are associated with my application?
  phrasing_ops: 5
  slug: amazon-service-catalog-resources-api
- baseURL: https://servicecatalog.amazonaws.com
  baseurl_source: declared
  description: The Service Catalog Tags API from Amazon Service Catalog — 1 operation(s) for service catalog tags.
  name: Amazon Service Catalog Service Catalog Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: What tags are attached to a Service Catalog portfolio or product?
  - id: TagResource
    intent: Tag a resource with key-value pairs
    question: How do I add tags to a portfolio or product?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from a portfolio or product?
  phrasing_ops: 3
  slug: amazon-service-catalog-tags-api
artifact_total: 143
collections:
- collection_type: postman
  name: Amazon Service Catalog Portfolios API
  slug: postman-amazon-service-catalog-portfolios-api
- collection_type: postman
  name: Amazon Service Catalog Portfolios Products API
  slug: postman-amazon-service-catalog-products-api
- collection_type: postman
  name: Amazon Service Catalog Portfolios Provisioned Products API
  slug: postman-amazon-service-catalog-provisioned-products-api
- collection_type: open
  name: Amazon Service Catalog Portfolios API
  slug: open-amazon-service-catalog-portfolios-api
- collection_type: open
  name: Amazon Service Catalog Portfolios Products API
  slug: open-amazon-service-catalog-products-api
- collection_type: open
  name: Amazon Service Catalog Portfolios Provisioned Products API
  slug: open-amazon-service-catalog-provisioned-products-api
- collection_type: open
  name: Amazon Service Catalog API
  slug: open-amazon-service-catalog
common:
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/rules/amazon-service-catalog-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-service-catalog-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/rules/amazon-service-catalog-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-service-catalog-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/rules/amazon-service-catalog-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-service-catalog-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/vocabulary/amazon-service-catalog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-service-catalog-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-service-catalog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/data-model/amazon-service-catalog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-service-catalog-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-service-catalog/cli/amazon-service-catalog-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-service-catalog-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/conventions/amazon-service-catalog-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-service-catalog-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/conventions/amazon-service-catalog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-service-catalog-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/errors/amazon-service-catalog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-service-catalog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/conformance/amazon-service-catalog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-service-catalog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-service-catalog/llms/amazon-service-catalog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-service-catalog-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-service-catalog/well-known/amazon-service-catalog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-service-catalog-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-service-catalog/well-known/amazon-service-catalog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-service-catalog-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-service-catalog/hosts/amazon-service-catalog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-service-catalog-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-service-catalog/vendors/amazon-service-catalog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-service-catalog-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/servicecatalog/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-service-catalog/plans/amazon-service-catalog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-service-catalog-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-service-catalog/rate-limits/amazon-service-catalog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-service-catalog-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-service-catalog/finops/amazon-service-catalog-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-service-catalog-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-service-catalog/overview
- group: agent
  href: https://artifacts.apis.io/amazon-service-catalog/agentic-access/amazon-service-catalog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-service-catalog-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-service-catalog/security/amazon-service-catalog-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-service-catalog-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-service-catalog/security/amazon-service-catalog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-service-catalog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-service-catalog/security/amazon-service-catalog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-service-catalog-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-service-catalog/authentication/amazon-service-catalog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-service-catalog-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/servicecatalog/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/servicecatalog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/servicecatalog/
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
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mt/tag/aws-service-catalog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/servicecatalog/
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
  href: https://artifacts.apis.io/amazon-service-catalog/json-ld/amazon-service-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-service-catalog-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-service-catalog/json-schema/amazon-service-catalog-portfolio-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-service-catalog-portfolio-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-service-catalog/json-schema/amazon-service-catalog-product-view-summary-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-service-catalog-product-view-summary-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-service-catalog/json-schema/amazon-service-catalog-provisioned-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-service-catalog-provisioned-product-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/json-structure/amazon-service-catalog-portfolio-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-service-catalog-portfolio-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/json-structure/amazon-service-catalog-product-view-summary-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-service-catalog-product-view-summary-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/json-structure/amazon-service-catalog-provisioned-product-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-service-catalog-provisioned-product-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-service-catalog/examples/amazon-service-catalog-portfolio-example.json
  title: ''
  type: Examples
  url: examples/amazon-service-catalog-portfolio-example.json
- group: build
  href: https://artifacts.apis.io/amazon-service-catalog/examples/amazon-service-catalog-product-view-summary-example.json
  title: ''
  type: Examples
  url: examples/amazon-service-catalog-product-view-summary-example.json
- group: build
  href: https://artifacts.apis.io/amazon-service-catalog/examples/amazon-service-catalog-provisioned-product-example.json
  title: ''
  type: Examples
  url: examples/amazon-service-catalog-provisioned-product-example.json
- group: design
  href: https://artifacts.apis.io/amazon-service-catalog/rules/amazon-service-catalog-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-service-catalog-spectral-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-service-catalog/terms/amazon-service-catalog-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-service-catalog-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-service-catalog/privacy/amazon-service-catalog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-service-catalog-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-service-catalog/compliance/amazon-service-catalog-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-service-catalog-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-service-catalog/eligibility/amazon-service-catalog-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-service-catalog-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-service-catalog/ai-preferences/amazon-service-catalog-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-service-catalog-ai-preferences.yml
created: '2026-03-16'
description: AWS Service Catalog enables organizations to create and manage catalogs of IT services that are approved for use on AWS. IT administrators can create and manage a portfolio of products (services, applications, and others) and control which users have access to which products.
examples:
- key_count: 6
  name: Amazon Service Catalog Portfolio Example
  slug: amazon-service-catalog-portfolio-example
- key_count: 6
  name: Amazon Service Catalog Product View Summary Example
  slug: amazon-service-catalog-product-view-summary-example
- key_count: 1
  name: Amazon Service Catalog Provisioned Product Example
  slug: amazon-service-catalog-provisioned-product-example
finops:
- has_sources: true
  method: derived
  name: Amazon Service Catalog Finops
  primary_unit: api call
  service_category: ''
  slug: amazon-service-catalog-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-service-catalog.png
json_schemas:
- name: AcceptPortfolioShareInput
  property_count: 3
  slug: amazon-service-catalog-accept-portfolio-share-input
- name: AssociateAttributeGroupResponse
  property_count: 2
  slug: amazon-service-catalog-associate-attribute-group-response
- name: AssociateBudgetWithResourceInput
  property_count: 2
  slug: amazon-service-catalog-associate-budget-with-resource-input
- name: AssociateBudgetWithResourceOutput
  property_count: 0
  slug: amazon-service-catalog-associate-budget-with-resource-output
- name: AssociatePrincipalWithPortfolioInput
  property_count: 4
  slug: amazon-service-catalog-associate-principal-with-portfolio-input
- name: AssociatePrincipalWithPortfolioOutput
  property_count: 0
  slug: amazon-service-catalog-associate-principal-with-portfolio-output
- name: AssociateProductWithPortfolioInput
  property_count: 4
  slug: amazon-service-catalog-associate-product-with-portfolio-input
- name: AssociateResourceRequest
  property_count: 4
  slug: amazon-service-catalog-associate-resource-request
- name: AssociateResourceResponse
  property_count: 3
  slug: amazon-service-catalog-associate-resource-response
- name: AssociateServiceActionWithProvisioningArtifactInput
  property_count: 5
  slug: amazon-service-catalog-associate-service-action-with-provisioning-artifact-input
- name: AssociateTagOptionWithResourceInput
  property_count: 2
  slug: amazon-service-catalog-associate-tag-option-with-resource-input
- name: CopyProductInput
  property_count: 7
  slug: amazon-service-catalog-copy-product-input
- name: CreateApplicationRequest
  property_count: 4
  slug: amazon-service-catalog-create-application-request
- name: CreateAttributeGroupRequest
  property_count: 5
  slug: amazon-service-catalog-create-attribute-group-request
- name: CreateConstraintInput
  property_count: 7
  slug: amazon-service-catalog-create-constraint-input
- name: CreateConstraintOutput
  property_count: 3
  slug: amazon-service-catalog-create-constraint-output
- name: CreatePortfolioInput
  property_count: 6
  slug: amazon-service-catalog-create-portfolio-input
- name: CreatePortfolioShareInput
  property_count: 6
  slug: amazon-service-catalog-create-portfolio-share-input
- name: CreateProductInput
  property_count: 13
  slug: amazon-service-catalog-create-product-input
- name: CreateProvisionedProductPlanInput
  property_count: 11
  slug: amazon-service-catalog-create-provisioned-product-plan-input
- name: CreateProvisionedProductPlanOutput
  property_count: 5
  slug: amazon-service-catalog-create-provisioned-product-plan-output
- name: CreateProvisioningArtifactInput
  property_count: 4
  slug: amazon-service-catalog-create-provisioning-artifact-input
- name: CreateProvisioningArtifactOutput
  property_count: 3
  slug: amazon-service-catalog-create-provisioning-artifact-output
- name: CreateServiceActionInput
  property_count: 6
  slug: amazon-service-catalog-create-service-action-input
- name: CreateTagOptionInput
  property_count: 2
  slug: amazon-service-catalog-create-tag-option-input
- name: DeleteApplicationRequest
  property_count: 1
  slug: amazon-service-catalog-delete-application-request
- name: DeleteServiceActionInput
  property_count: 3
  slug: amazon-service-catalog-delete-service-action-input
- name: DescribeConstraintOutput
  property_count: 3
  slug: amazon-service-catalog-describe-constraint-output
- name: DescribePortfolioOutput
  property_count: 4
  slug: amazon-service-catalog-describe-portfolio-output
- name: DescribePortfolioSharesInput
  property_count: 4
  slug: amazon-service-catalog-describe-portfolio-shares-input
- name: DescribeProductOutput
  property_count: 4
  slug: amazon-service-catalog-describe-product-output
- name: DescribeProvisionedProductInput
  property_count: 3
  slug: amazon-service-catalog-describe-provisioned-product-input
- name: DescribeProvisionedProductOutput
  property_count: 2
  slug: amazon-service-catalog-describe-provisioned-product-output
- name: DescribeProvisionedProductPlanInput
  property_count: 4
  slug: amazon-service-catalog-describe-provisioned-product-plan-input
- name: DescribeProvisionedProductPlanOutput
  property_count: 3
  slug: amazon-service-catalog-describe-provisioned-product-plan-output
- name: DescribeProvisioningArtifactInput
  property_count: 7
  slug: amazon-service-catalog-describe-provisioning-artifact-input
- name: DescribeProvisioningArtifactOutput
  property_count: 4
  slug: amazon-service-catalog-describe-provisioning-artifact-output
- name: DescribeProvisioningParametersOutput
  property_count: 7
  slug: amazon-service-catalog-describe-provisioning-parameters-output
- name: DisassociateBudgetFromResourceInput
  property_count: 2
  slug: amazon-service-catalog-disassociate-budget-from-resource-input
- name: DisassociateBudgetFromResourceOutput
  property_count: 0
  slug: amazon-service-catalog-disassociate-budget-from-resource-output
- name: DisassociatePrincipalFromPortfolioInput
  property_count: 4
  slug: amazon-service-catalog-disassociate-principal-from-portfolio-input
- name: DisassociatePrincipalFromPortfolioOutput
  property_count: 0
  slug: amazon-service-catalog-disassociate-principal-from-portfolio-output
- name: DisassociateResourceRequest
  property_count: 3
  slug: amazon-service-catalog-disassociate-resource-request
- name: DisassociateServiceActionFromProvisioningArtifactInput
  property_count: 5
  slug: amazon-service-catalog-disassociate-service-action-from-provisioning-artifact-input
- name: DisassociateTagOptionFromResourceInput
  property_count: 2
  slug: amazon-service-catalog-disassociate-tag-option-from-resource-input
- name: ExecuteProvisionedProductPlanInput
  property_count: 3
  slug: amazon-service-catalog-execute-provisioned-product-plan-input
- name: GetApplicationResponse
  property_count: 10
  slug: amazon-service-catalog-get-application-response
- name: GetAssociatedResourceRequest
  property_count: 6
  slug: amazon-service-catalog-get-associated-resource-request
- name: GetAssociatedResourceResponse
  property_count: 3
  slug: amazon-service-catalog-get-associated-resource-response
- name: GetAttributeGroupResponse
  property_count: 9
  slug: amazon-service-catalog-get-attribute-group-response
- name: ListApplicationsRequest
  property_count: 2
  slug: amazon-service-catalog-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-service-catalog-list-applications-response
- name: ListAssociatedAttributeGroupsRequest
  property_count: 3
  slug: amazon-service-catalog-list-associated-attribute-groups-request
- name: ListAssociatedResourcesRequest
  property_count: 3
  slug: amazon-service-catalog-list-associated-resources-request
- name: ListAttributeGroupsRequest
  property_count: 2
  slug: amazon-service-catalog-list-attribute-groups-request
- name: ListBudgetsForResourceInput
  property_count: 4
  slug: amazon-service-catalog-list-budgets-for-resource-input
- name: ListBudgetsForResourceOutput
  property_count: 2
  slug: amazon-service-catalog-list-budgets-for-resource-output
- name: ListConstraintsForPortfolioInput
  property_count: 5
  slug: amazon-service-catalog-list-constraints-for-portfolio-input
- name: ListConstraintsForPortfolioOutput
  property_count: 2
  slug: amazon-service-catalog-list-constraints-for-portfolio-output
- name: ListPortfoliosForProductInput
  property_count: 4
  slug: amazon-service-catalog-list-portfolios-for-product-input
- name: ListPortfoliosForProductOutput
  property_count: 2
  slug: amazon-service-catalog-list-portfolios-for-product-output
- name: ListPortfoliosInput
  property_count: 3
  slug: amazon-service-catalog-list-portfolios-input
- name: ListPrincipalsForPortfolioInput
  property_count: 4
  slug: amazon-service-catalog-list-principals-for-portfolio-input
- name: ListPrincipalsForPortfolioOutput
  property_count: 2
  slug: amazon-service-catalog-list-principals-for-portfolio-output
- name: ListProvisionedProductPlansInput
  property_count: 5
  slug: amazon-service-catalog-list-provisioned-product-plans-input
- name: ListProvisioningArtifactsForServiceActionInput
  property_count: 4
  slug: amazon-service-catalog-list-provisioning-artifacts-for-service-action-input
- name: ListServiceActionsForProvisioningArtifactInput
  property_count: 5
  slug: amazon-service-catalog-list-service-actions-for-provisioning-artifact-input
- name: ListTagOptionsInput
  property_count: 3
  slug: amazon-service-catalog-list-tag-options-input
- name: ListTagOptionsOutput
  property_count: 2
  slug: amazon-service-catalog-list-tag-options-output
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-service-catalog-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-service-catalog-list-tags-for-resource-response
- name: Portfolio
  property_count: 6
  slug: amazon-service-catalog-portfolio
- name: ProductViewSummary
  property_count: 6
  slug: amazon-service-catalog-product-view-summary
- name: ProvisionProductInput
  property_count: 13
  slug: amazon-service-catalog-provision-product-input
- name: ProvisionedProduct
  property_count: 1
  slug: amazon-service-catalog-provisioned-product
- name: RejectPortfolioShareInput
  property_count: 3
  slug: amazon-service-catalog-reject-portfolio-share-input
- name: SearchProductsAsAdminInput
  property_count: 8
  slug: amazon-service-catalog-search-products-as-admin-input
- name: SearchProductsInput
  property_count: 6
  slug: amazon-service-catalog-search-products-input
- name: SearchProductsOutput
  property_count: 3
  slug: amazon-service-catalog-search-products-output
- name: SearchProvisionedProductsInput
  property_count: 7
  slug: amazon-service-catalog-search-provisioned-products-input
- name: SearchProvisionedProductsOutput
  property_count: 3
  slug: amazon-service-catalog-search-provisioned-products-output
- name: TagResourceRequest
  property_count: 2
  slug: amazon-service-catalog-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-service-catalog-tag-resource-response
- name: TerminateProvisionedProductInput
  property_count: 6
  slug: amazon-service-catalog-terminate-provisioned-product-input
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-service-catalog-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-service-catalog-untag-resource-response
- name: UpdateApplicationRequest
  property_count: 3
  slug: amazon-service-catalog-update-application-request
- name: UpdateAttributeGroupRequest
  property_count: 4
  slug: amazon-service-catalog-update-attribute-group-request
- name: UpdateConstraintInput
  property_count: 4
  slug: amazon-service-catalog-update-constraint-input
- name: UpdatePortfolioInput
  property_count: 7
  slug: amazon-service-catalog-update-portfolio-input
- name: UpdatePortfolioShareInput
  property_count: 6
  slug: amazon-service-catalog-update-portfolio-share-input
- name: UpdatePortfolioShareOutput
  property_count: 2
  slug: amazon-service-catalog-update-portfolio-share-output
- name: UpdateProductInput
  property_count: 12
  slug: amazon-service-catalog-update-product-input
- name: UpdateProvisionedProductInput
  property_count: 13
  slug: amazon-service-catalog-update-provisioned-product-input
- name: UpdateProvisionedProductOutput
  property_count: 1
  slug: amazon-service-catalog-update-provisioned-product-output
- name: UpdateProvisionedProductPropertiesInput
  property_count: 4
  slug: amazon-service-catalog-update-provisioned-product-properties-input
- name: UpdateProvisioningArtifactInput
  property_count: 7
  slug: amazon-service-catalog-update-provisioning-artifact-input
- name: UpdateServiceActionInput
  property_count: 5
  slug: amazon-service-catalog-update-service-action-input
- name: UpdateTagOptionInput
  property_count: 3
  slug: amazon-service-catalog-update-tag-option-input
json_structures:
- name: Amazon Service Catalog Portfolio Structure
  property_count: 6
  slug: amazon-service-catalog-portfolio-structure
- name: Amazon Service Catalog Product View Summary Structure
  property_count: 6
  slug: amazon-service-catalog-product-view-summary-structure
- name: Amazon Service Catalog Provisioned Product Structure
  property_count: 1
  slug: amazon-service-catalog-provisioned-product-structure
jsonld:
- class_count: 3
  name: Amazon Service Catalog Context
  property_count: 12
  slug: amazon-service-catalog-context
layout: provider
modified: '2026-05-19'
name: Amazon Service Catalog
nav: Providers
network: true
overview: 'Amazon Service Catalog is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including Portfolios API, Products API, Provisioned Products API, and 13 more. Tagged areas include Amazon Web Services, Cloud Governance, Compliance, IT Governance, and Service Catalog.


  The Amazon Service Catalog catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Service Catalog''s developer surface includes CLI, API reference, getting-started guide, authentication, developer portal, documentation, support, and 53 more developer resources.'
plans:
- name: Amazon Service Catalog Plans Pricing
  plan_count: 2
  slug: amazon-service-catalog-plans-pricing
- name: Amazon Service Catalog Price Estimates
  plan_count: 0
  slug: amazon-service-catalog-price-estimates
random_paper: 20
rate_limits:
- limit_count: 5
  name: Amazon Service Catalog Rate Limits
  slug: amazon-service-catalog-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Service Catalog — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-service-catalog-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Service Catalog API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-service-catalog-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Service Catalog API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 15
  slug: amazon-service-catalog-spectral-rules
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.61
  coverage:
    artifact_dirs: 45
    catalog_earned: 76.8
    catalog_earned_first_party: 8.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 83.2
    developer_ergonomics: 75.0
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 72.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-service-catalog/amazon-service-catalog-2026-06-20T171823.png
security:
- kind: authentication
  name: Amazon Service Catalog Authentication
  slug: amazon-service-catalog-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Service Catalog Domain Security
  slug: amazon-service-catalog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Service Catalog Vulnerability Disclosure
  slug: amazon-service-catalog-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Service Catalog Trust Center
  slug: amazon-service-catalog-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: provision-product
  slug: amazon-service-catalog-provision-product
  url: https://artifacts.apis.io/amazon-service-catalog/skills/amazon-service-catalog-provision-product.md
- name: publish-portfolio
  slug: amazon-service-catalog-publish-portfolio
  url: https://artifacts.apis.io/amazon-service-catalog/skills/amazon-service-catalog-publish-portfolio.md
slug: amazon-service-catalog
tags:
- Amazon Web Services
- Cloud Governance
- Compliance
- IT Governance
- Service Catalog
website: https://aws.amazon.com/servicecatalog/
---
