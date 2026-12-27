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
    agent_skills: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 3
  name: Amazon Certificate Manager Agentic Access
  operation_count: 40
  slug: amazon-certificate-manager-agentic-access
  summary_line: 40 operations · 29 acting · 3 human-in-the-loop
api_count: 7
apis:
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: Operations for requesting, describing, and managing SSL/TLS certificates
  name: Amazon Certificate Manager Certificates API
  phrasing_intents:
  - id: DeleteCertificate
    intent: Delete a certificate and its private key
    question: How do I remove a certificate and its private key from ACM?
  - id: DescribeCertificate
    intent: Get detailed metadata about a certificate
    question: What status and expiry date does a given certificate have?
  - id: ExportCertificate
    intent: Export a certificate with its private key
    question: How do I export a private certificate so I can use it elsewhere?
  - id: GetCertificate
    intent: Get a certificate and its chain
    question: How do I retrieve a certificate and its certificate chain?
  - id: ImportCertificate
    intent: Import a certificate into ACM
    question: How do I import a certificate I already have into ACM?
  - id: ListCertificates
    intent: List certificates in ACM
    question: Which certificates do I have in ACM?
  - id: RevokeCertificate
    intent: Revoke a public certificate
    question: How do I revoke a public certificate I previously exported?
  - id: SearchCertificates
    intent: Search certificates with a filter
    question: Can I search certificates by domain name or status?
  phrasing_ops: 9
  slug: amazon-certificate-manager-certificates-api
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: The Certificate Manager Acme Account API from Amazon Certificate Manager — 3 operation(s) for certificate manager acme account.
  name: Amazon Certificate Manager Certificate Manager Acme Account API
  phrasing_intents:
  - id: DescribeAcmeAccount
    intent: Get details of an ACME account
    question: What status is my ACME account in, and what public key thumbprint does it use?
  - id: ListAcmeAccounts
    intent: List ACME accounts on an endpoint
    question: Which ACME accounts are registered with my ACME endpoint?
  - id: RevokeAcmeAccount
    intent: Revoke an ACME account
    question: How do I stop an ACME account from requesting or revoking certificates?
  phrasing_ops: 3
  slug: amazon-certificate-manager-acme-account-api
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: The Certificate Manager Acme Domain Validation API from Amazon Certificate Manager — 5 operation(s) for certificate manager acme domain validation.
  name: Amazon Certificate Manager Certificate Manager Acme Domain Validation API
  phrasing_intents:
  - id: CreateAcmeDomainValidation
    intent: Create a domain validation for an ACME endpoint
    question: How do I authorize an ACME endpoint to issue certificates for my domain?
  - id: DeleteAcmeDomainValidation
    intent: Delete an ACME domain validation
    question: Can I delete a domain validation so ACME stops issuing certificates for it?
  - id: DescribeAcmeDomainValidation
    intent: Describe a domain validation
    question: What status and DNS records does a domain validation have?
  - id: ListAcmeDomainValidations
    intent: List domain validations for an ACME endpoint
    question: Which domains have been validated for an ACME endpoint?
  - id: UpdateAcmeDomainValidation
    intent: Update a domain validation's prevalidation
    question: Can I change the prevalidation settings of an existing domain validation?
  phrasing_ops: 5
  slug: amazon-certificate-manager-acme-domain-validation-api
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: The Certificate Manager Acme Endpoint API from Amazon Certificate Manager — 5 operation(s) for certificate manager acme endpoint.
  name: Amazon Certificate Manager Certificate Manager Acme Endpoint API
  phrasing_intents:
  - id: CreateAcmeEndpoint
    intent: Create a managed ACME endpoint
    question: How do I set up a managed ACME server for automated certificate issuance?
  - id: DeleteAcmeEndpoint
    intent: Delete an ACME endpoint
    question: Can I stop issuing certificates by deleting an ACME endpoint?
  - id: DescribeAcmeEndpoint
    intent: Describe an ACME endpoint
    question: What status and URL does my ACME endpoint have?
  - id: ListAcmeEndpoints
    intent: List ACME endpoints
    question: Which managed ACME endpoints exist in my account?
  - id: UpdateAcmeEndpoint
    intent: Update an ACME endpoint's settings
    question: Can I change the authorization behavior of an existing ACME endpoint?
  phrasing_ops: 5
  slug: amazon-certificate-manager-acme-endpoint-api
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: The Certificate Manager Acme External Account Binding API from Amazon Certificate Manager — 5 operation(s) for certificate manager acme external account binding.
  name: Amazon Certificate Manager Certificate Manager Acme External Account Binding API
  phrasing_intents:
  - id: CreateAcmeExternalAccountBinding
    intent: Create an external account binding for an ACME endpoint
    question: How do I let an ACME client register an account with my endpoint?
  - id: DeleteAcmeExternalAccountBinding
    intent: Delete an external account binding
    question: Can I delete an external account binding so its credentials stop working?
  - id: DescribeAcmeExternalAccountBinding
    intent: Describe an external account binding
    question: Which IAM role and when does an external account binding expire?
  - id: ListAcmeExternalAccountBindings
    intent: List external account bindings for an endpoint
    question: Which external account bindings exist for my ACME endpoint?
  - id: RevokeAcmeExternalAccountBinding
    intent: Revoke an external account binding
    question: Can I stop new ACME accounts being registered with a binding without deleting it?
  phrasing_ops: 5
  slug: amazon-certificate-manager-acme-external-account-binding-api
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: The Certificate Manager Operations API from Amazon Certificate Manager — 9 operation(s) for certificate manager operations.
  name: Amazon Certificate Manager Certificate Manager Operations API
  phrasing_intents:
  - id: RenewCertificate
    intent: Renew an ACM certificate
    question: Can I have ACM renew a certificate automatically when it expires?
  - id: RequestCertificate
    intent: Request a public or private certificate
    question: How do I request a certificate for my domain name?
  - id: ResendValidationEmail
    intent: Resend a domain validation email
    question: How do I get the domain validation email sent again?
  - id: GetAccountConfiguration
    intent: Get the ACM account configuration
    question: Which ACM options are configured for this account?
  - id: PutAccountConfiguration
    intent: Set ACM account settings
    question: How do I change when ACM sends expiry events?
  - id: GetAcmeExternalAccountBindingCredentials
    intent: Get ACME binding credentials
    question: Where do I get the key ID and MAC key for an ACME binding?
  - id: ListCertificateDomainValidations
    intent: List domain validation status for a certificate
    question: Is my domain still validating for a certificate?
  - id: TagResource
    intent: Tag an ACM resource
    question: How do I tag an ACM resource with a key and value?
  phrasing_ops: 10
  slug: amazon-certificate-manager-operations-api
- baseURL: https://acm.amazonaws.com
  baseurl_source: declared
  description: The Certificate Manager Tag API from Amazon Certificate Manager — 4 operation(s) for certificate manager tag.
  name: Amazon Certificate Manager Certificate Manager Tag API
  phrasing_intents:
  - id: AddTagsToCertificate
    intent: Add tags to an ACM certificate
    question: How do I tag an ACM certificate so I can group it in cost reports?
  - id: ListTagsForCertificate
    intent: List tags on an ACM certificate
    question: What tags are applied to a specific ACM certificate?
  - id: ListTagsForResource
    intent: List tags on an ACM resource
    question: How do I list tags on an ACM resource like a domain validation record?
  - id: RemoveTagsFromCertificate
    intent: Remove tags from an ACM certificate
    question: How do I remove tags from an ACM certificate?
  phrasing_ops: 4
  slug: amazon-certificate-manager-tag-api
artifact_total: 82
collections:
- collection_type: open
  name: Amazon Certificate Manager Certificates API
  slug: open-amazon-certificate-manager-certificates-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-certificate-manager/finops/amazon-certificate-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-certificate-manager-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-certificate-manager/rate-limits/amazon-certificate-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-certificate-manager-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/rules/amazon-certificate-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-certificate-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/rules/amazon-certificate-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-certificate-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/rules/amazon-certificate-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-certificate-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/vocabulary/amazon-certificate-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-certificate-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/data-model/amazon-certificate-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-certificate-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-certificate-manager/cli/amazon-certificate-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-certificate-manager-cli.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/acm/latest/userguide/
- group: other
  href: https://artifacts.apis.io/amazon-certificate-manager/hosts/amazon-certificate-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-certificate-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-certificate-manager/vendors/amazon-certificate-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-certificate-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-certificate-manager/packages/amazon-certificate-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-certificate-manager-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/acm/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: auth
  href: https://artifacts.apis.io/amazon-certificate-manager/authentication/amazon-certificate-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-certificate-manager-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-certificate-manager/plans/amazon-certificate-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-certificate-manager-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-certificate-manager/overview
- group: other
  href: https://artifacts.apis.io/amazon-certificate-manager/capabilities/amazon-certificate-manager-capability-edges.yml
  title: Amazon Certificate Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-certificate-manager-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-certificate-manager/mcp/amazon-certificate-manager-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-certificate-manager-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-certificate-manager/overlays/amazon-certificate-manager-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-certificate-manager-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-certificate-manager/agentic-access/amazon-certificate-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-certificate-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-certificate-manager/security/amazon-certificate-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-certificate-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-certificate-manager/security/amazon-certificate-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-certificate-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-certificate-manager/security/amazon-certificate-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-certificate-manager-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/certificate-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/acm/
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
  url: https://aws.amazon.com/blogs/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/acm/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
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
  url: https://stackoverflow.com/questions/tagged/aws-certificate-manager
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/acm/latest/userguide/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/rules/amazon-certificate-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-certificate-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/vocabulary/amazon-certificate-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-certificate-manager-vocabulary.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-certificate-manager/well-known/amazon-certificate-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-certificate-manager-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-certificate-manager/well-known/amazon-certificate-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-certificate-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-certificate-manager/llms/amazon-certificate-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-certificate-manager-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/conformance/amazon-certificate-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-certificate-manager-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-certificate-manager/lifecycle/amazon-certificate-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-certificate-manager-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-certificate-manager/terms/amazon-certificate-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-certificate-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-certificate-manager/compliance/amazon-certificate-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-certificate-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-certificate-manager/eligibility/amazon-certificate-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-certificate-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-certificate-manager/ai-preferences/amazon-certificate-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-certificate-manager-ai-preferences.yml
created: '2024-01-15'
description: AWS Certificate Manager (ACM) handles the complexity of creating, storing, and renewing public and private SSL/TLS X.509 certificates and keys that protect your AWS websites and applications, enabling you to manage certificate lifecycles centrally.
examples:
- key_count: 1
  name: Certificate Manager Describe Certificate Response Example
  slug: certificate-manager-describe-certificate-response-example
- key_count: 2
  name: Certificate Manager List Certificates Response Example
  slug: certificate-manager-list-certificates-response-example
- key_count: 4
  name: Certificate Manager Request Certificate Request Example
  slug: certificate-manager-request-certificate-request-example
- key_count: 1
  name: Certificate Manager Request Certificate Response Example
  slug: certificate-manager-request-certificate-response-example
features:
- description: Managed renewal for Amazon-issued SSL/TLS certificates, reducing manual maintenance overhead.
  name: Automated Certificate Renewal
- description: Provision both public certificates validated via DNS or email, and private certificates issued by a private CA.
  name: Public and Private Certificates
- description: Strong encryption and key management best practices for protecting and storing private keys.
  name: FIPS-Compliant Key Storage
- description: Deploy certificates to CloudFront, Elastic Load Balancing, API Gateway, and other integrated AWS services at no cost.
  name: Integrated AWS Service Deployment
- description: Provision and manage certificates for EC2, containers, on-premises hosts, and multicloud workloads.
  name: Hybrid and Multicloud Support
finops:
- has_sources: true
  method: derived
  name: Amazon Certificate Manager Finops
  primary_unit: domain
  service_category: ''
  slug: amazon-certificate-manager-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-certificate-manager.png
integrations:
- description: Deploy ACM certificates to CloudFront distributions for HTTPS content delivery.
  name: Amazon CloudFront
- description: Attach ACM certificates to Application, Network, and Classic Load Balancers.
  name: Elastic Load Balancing
- description: Use ACM certificates for custom domain names in API Gateway.
  name: Amazon API Gateway
- description: Control access to ACM operations via IAM policies and roles.
  name: AWS IAM
- description: Audit all ACM API calls via CloudTrail for compliance and security monitoring.
  name: AWS CloudTrail
json_schemas:
- name: AddTagsToCertificateRequest
  property_count: 2
  slug: amazon-certificate-manager-add-tags-to-certificate-request
- name: Amazon Certificate Manager Certificate
  property_count: 13
  slug: amazon-certificate-manager-certificate
- name: CreateAcmeDomainValidationRequest
  property_count: 5
  slug: amazon-certificate-manager-create-acme-domain-validation-request
- name: CreateAcmeDomainValidationResponse
  property_count: 1
  slug: amazon-certificate-manager-create-acme-domain-validation-response
- name: CreateAcmeEndpointRequest
  property_count: 6
  slug: amazon-certificate-manager-create-acme-endpoint-request
- name: CreateAcmeExternalAccountBindingRequest
  property_count: 5
  slug: amazon-certificate-manager-create-acme-external-account-binding-request
- name: DeleteAcmeDomainValidationRequest
  property_count: 1
  slug: amazon-certificate-manager-delete-acme-domain-validation-request
- name: DeleteAcmeEndpointRequest
  property_count: 1
  slug: amazon-certificate-manager-delete-acme-endpoint-request
- name: DeleteAcmeExternalAccountBindingRequest
  property_count: 1
  slug: amazon-certificate-manager-delete-acme-external-account-binding-request
- name: DescribeAcmeAccountRequest
  property_count: 2
  slug: amazon-certificate-manager-describe-acme-account-request
- name: DescribeAcmeAccountResponse
  property_count: 1
  slug: amazon-certificate-manager-describe-acme-account-response
- name: DescribeAcmeEndpointRequest
  property_count: 1
  slug: amazon-certificate-manager-describe-acme-endpoint-request
- name: DescribeAcmeExternalAccountBindingRequest
  property_count: 1
  slug: amazon-certificate-manager-describe-acme-external-account-binding-request
- name: ListAcmeAccountsRequest
  property_count: 3
  slug: amazon-certificate-manager-list-acme-accounts-request
- name: ListAcmeAccountsResponse
  property_count: 2
  slug: amazon-certificate-manager-list-acme-accounts-response
- name: ListAcmeDomainValidationsRequest
  property_count: 3
  slug: amazon-certificate-manager-list-acme-domain-validations-request
- name: ListAcmeDomainValidationsResponse
  property_count: 2
  slug: amazon-certificate-manager-list-acme-domain-validations-response
- name: ListAcmeEndpointsRequest
  property_count: 2
  slug: amazon-certificate-manager-list-acme-endpoints-request
- name: ListAcmeEndpointsResponse
  property_count: 2
  slug: amazon-certificate-manager-list-acme-endpoints-response
- name: ListAcmeExternalAccountBindingsRequest
  property_count: 3
  slug: amazon-certificate-manager-list-acme-external-account-bindings-request
- name: ListAcmeExternalAccountBindingsResponse
  property_count: 2
  slug: amazon-certificate-manager-list-acme-external-account-bindings-response
- name: ListCertificateDomainValidationsRequest
  property_count: 3
  slug: amazon-certificate-manager-list-certificate-domain-validations-request
- name: ListCertificateDomainValidationsResponse
  property_count: 2
  slug: amazon-certificate-manager-list-certificate-domain-validations-response
- name: ListTagsForCertificateRequest
  property_count: 1
  slug: amazon-certificate-manager-list-tags-for-certificate-request
- name: ListTagsForCertificateResponse
  property_count: 1
  slug: amazon-certificate-manager-list-tags-for-certificate-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-certificate-manager-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-certificate-manager-list-tags-for-resource-response
- name: PutAccountConfigurationRequest
  property_count: 2
  slug: amazon-certificate-manager-put-account-configuration-request
- name: RemoveTagsFromCertificateRequest
  property_count: 2
  slug: amazon-certificate-manager-remove-tags-from-certificate-request
- name: RenewCertificateRequest
  property_count: 1
  slug: amazon-certificate-manager-renew-certificate-request
- name: RequestCertificateRequest
  property_count: 10
  slug: amazon-certificate-manager-request-certificate-request
- name: ResendValidationEmailRequest
  property_count: 3
  slug: amazon-certificate-manager-resend-validation-email-request
- name: RevokeAcmeAccountRequest
  property_count: 2
  slug: amazon-certificate-manager-revoke-acme-account-request
- name: RevokeAcmeExternalAccountBindingRequest
  property_count: 1
  slug: amazon-certificate-manager-revoke-acme-external-account-binding-request
- name: UpdateAcmeDomainValidationRequest
  property_count: 2
  slug: amazon-certificate-manager-update-acme-domain-validation-request
- name: UpdateAcmeEndpointRequest
  property_count: 4
  slug: amazon-certificate-manager-update-acme-endpoint-request
- name: DescribeCertificateResponse
  property_count: 1
  slug: certificate-manager-describe-certificate-response
- name: ListCertificatesResponse
  property_count: 2
  slug: certificate-manager-list-certificates-response
- name: RequestCertificateRequest
  property_count: 4
  slug: certificate-manager-request-certificate-request
- name: RequestCertificateResponse
  property_count: 1
  slug: certificate-manager-request-certificate-response
json_structures:
- name: Certificate Manager Describe Certificate Response Structure
  property_count: 1
  slug: certificate-manager-describe-certificate-response-structure
- name: Certificate Manager List Certificates Response Structure
  property_count: 2
  slug: certificate-manager-list-certificates-response-structure
- name: Certificate Manager Request Certificate Request Structure
  property_count: 4
  slug: certificate-manager-request-certificate-request-structure
- name: Certificate Manager Request Certificate Response Structure
  property_count: 1
  slug: certificate-manager-request-certificate-response-structure
jsonld:
- class_count: 4
  name: Amazon Certificate Manager Context
  property_count: 8
  slug: amazon-certificate-manager-context
layout: provider
modified: '2026-06-20'
name: Amazon Certificate Manager
nav: Providers
network: true
overview: 'Amazon Certificate Manager is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Certificates API, Certificate Manager Acme Account API, Certificate Manager Acme Domain Validation API, and 4 more. Tagged areas include Amazon Web Services, Certificates, Encryption, Security, and SSL.


  The Amazon Certificate Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Certificate Manager''s developer surface includes CLI, API reference, getting-started guide, authentication, developer portal, documentation, support, and 47 more developer resources.'
plans:
- name: Amazon Certificate Manager Plans Pricing
  plan_count: 12
  slug: amazon-certificate-manager-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 50
  name: Amazon Certificate Manager Rate Limits
  slug: amazon-certificate-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Certificate Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-certificate-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Certificate Manager API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: amazon-certificate-manager-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Amazon Certificate Manager API Rules
  rule_count: 32
  severity_counts:
    error: 15
    hint: 0
    info: 4
    warn: 13
  slug: amazon-certificate-manager-spectral-rules
score:
  band: exemplar
  composite: 77.7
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
    base: 75.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.68
  coverage:
    artifact_dirs: 43
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 80.7
    developer_ergonomics: 80.2
    discoverability: 80.4
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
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
screenshot: https://apis.io/screenshots/amazon-certificate-manager/amazon-certificate-manager-2026-07-25T195941.png
security:
- kind: authentication
  name: Amazon Certificate Manager Authentication
  slug: amazon-certificate-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Certificate Manager Domain Security
  slug: amazon-certificate-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Certificate Manager Vulnerability Disclosure
  slug: amazon-certificate-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Certificate Manager Trust Center
  slug: amazon-certificate-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-certificate-manager
tags:
- Amazon Web Services
- Certificates
- Encryption
- Security
- SSL
- TLS
use_cases:
- description: Securely terminate HTTPS traffic to public websites and web applications using ACM certificates.
  name: Website Protection
- description: Protect private network communication between servers, mobile devices, IoT devices, and internal applications.
  name: Internal Service Security
- description: Automated certificate lifecycle management prevents certificate expiration-related service downtime.
  name: Uptime Maintenance
- description: Centralize certificate management to meet compliance requirements and simplify security audits.
  name: Compliance and Audit
website: https://aws.amazon.com/certificate-manager/
---
