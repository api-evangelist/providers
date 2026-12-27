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
  band: agent-aware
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
    idempotency: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: Amazon Lake Formation Agentic Access
  operation_count: 69
  slug: amazon-lake-formation-agentic-access
  summary_line: 69 operations · 44 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://lakeformation.amazonaws.com
  baseurl_source: declared
  description: Data lake resource management
  name: Amazon Lake Formation Resources API
  phrasing_intents:
  - id: DeregisterResource
    intent: Deregister a registered data location
    question: How do I stop Lake Formation from managing an S3 path I registered?
  - id: DescribeResource
    intent: Get the data access role for a registered resource
    question: Which data access role is attached to a resource registered in Lake Formation?
  - id: GrantPermissions
    intent: Grant a principal access to a resource
    question: How do I give a user or role read and write access to a registered data location?
  - id: ListPermissions
    intent: List principal permissions on a resource
    question: Which permissions has a given principal been granted on a table?
  - id: ListResources
    intent: List registered data locations
    question: Which S3 paths have I registered with Lake Formation?
  - id: RegisterResource
    intent: Register an S3 path as managed by Lake Formation
    question: How do I register an S3 path so Lake Formation can manage its access?
  - id: RevokePermissions
    intent: Revoke a principal's access to a resource
    question: How do I take away a user's read access to a registered data location?
  phrasing_ops: 7
  slug: amazon-lake-formation-resources-api
- baseURL: https://lakeformation.amazonaws.com
  baseurl_source: declared
  description: The Lake Formation Operations API from Amazon Lake Formation — 62 operation(s) for lake formation operations.
  name: Amazon Lake Formation Lake Formation Operations API
  phrasing_intents:
  - id: AddLFTagsToResource
    intent: Attach LF-tags to a resource
    question: How do I tag a table or database with LF-tags for column-level filtering?
  - id: AssumeDecoratedRoleWithSAML
    intent: Assume a SAML-decorated role for Lake Formation
    question: How can a SAML user assume a role decorated for Lake Formation access?
  - id: AttachRLSPolicy
    intent: Attach a row-level security policy to a resource
    question: How do I restrict which rows a user sees on a table?
  - id: BatchGrantPermissions
    intent: Grant permissions to a principal in bulk
    question: Can I grant a principal permissions on many resources in one call?
  - id: BatchRevokePermissions
    intent: Revoke permissions from a principal in bulk
    question: Can I revoke a principal's permissions on many resources at once?
  - id: CancelTransaction
    intent: Cancel a Lake Formation transaction
    question: How do I roll back a transaction that hasn't committed yet?
  - id: CommitTransaction
    intent: Commit a Lake Formation transaction
    question: How do I finalize the changes made in a transaction?
  - id: CreateDataCellsFilter
    intent: Create a data cell filter
    question: How do I grant column-level access to certain rows of a table?
  phrasing_ops: 64
  slug: amazon-lake-formation-operations-api
arazzos:
- description: Enumerate registered data lake locations and list the permissions on a selected resource.
  name: Amazon Lake Formation Audit Resource Permissions
  slug: amazon-lake-formation-audit-resource-permissions-workflow
- description: Confirm a registered data lake location exists, deregister it, and verify removal.
  name: Amazon Lake Formation Deregister Resource Lifecycle
  slug: amazon-lake-formation-deregister-resource-workflow
- description: Grant a destination principal the same permissions and then revoke them from the source principal.
  name: Amazon Lake Formation Migrate Principal Permissions
  slug: amazon-lake-formation-migrate-principal-permissions-workflow
- description: Register an Amazon S3 location as a data lake resource and grant a principal access to it.
  name: Amazon Lake Formation Register Resource and Grant Permissions
  slug: amazon-lake-formation-register-and-grant-workflow
- description: Swap the IAM data access role on a registered data lake location by deregistering and re-registering it.
  name: Amazon Lake Formation Rotate Resource Data Access Role
  slug: amazon-lake-formation-reregister-resource-role-workflow
- description: Revoke a principal's permissions on a resource and verify they were removed.
  name: Amazon Lake Formation Revoke Permissions and Verify
  slug: amazon-lake-formation-revoke-and-verify-workflow
artifact_total: 47
collections:
- collection_type: postman
  name: Amazon Lake Formation API
  slug: postman-amazon-lake-formation
- collection_type: open
  name: Amazon Lake Formation Resources API
  slug: open-amazon-lake-formation-resources-api
- collection_type: open
  name: Amazon Lake Formation API
  slug: open-amazon-lake-formation
common:
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/rules/amazon-lake-formation-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lake-formation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/rules/amazon-lake-formation-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lake-formation-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/rules/amazon-lake-formation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lake-formation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/vocabulary/amazon-lake-formation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-lake-formation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/data-model/amazon-lake-formation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-lake-formation-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-lake-formation/cli/amazon-lake-formation-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-lake-formation-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lake-formation/changelog/amazon-lake-formation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-lake-formation-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/lifecycle/amazon-lake-formation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-lake-formation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/errors/amazon-lake-formation-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-lake-formation-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/errors/amazon-lake-formation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-lake-formation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/conformance/amazon-lake-formation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-lake-formation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-lake-formation/llms/amazon-lake-formation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-lake-formation-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-lake-formation/well-known/amazon-lake-formation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-lake-formation-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-lake-formation/well-known/amazon-lake-formation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-lake-formation-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-lake-formation/hosts/amazon-lake-formation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-lake-formation-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-lake-formation/vendors/amazon-lake-formation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-lake-formation-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-lake-formation/packages/amazon-lake-formation-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-lake-formation-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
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
  href: https://artifacts.apis.io/amazon-lake-formation/capabilities/amazon-lake-formation-capability-edges.yml
  title: Amazon Lake Formation Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-lake-formation-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-lake-formation/plans/amazon-lake-formation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-lake-formation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lake-formation/rate-limits/amazon-lake-formation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-lake-formation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-lake-formation/finops/amazon-lake-formation-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-lake-formation-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/lake-formation/
- group: agent
  href: https://artifacts.apis.io/amazon-lake-formation/agentic-access/amazon-lake-formation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-lake-formation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lake-formation/security/amazon-lake-formation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-lake-formation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lake-formation/security/amazon-lake-formation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-lake-formation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lake-formation/security/amazon-lake-formation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-lake-formation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lake-formation/authentication/amazon-lake-formation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-lake-formation-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-lake-formation/overview
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/arazzo/amazon-lake-formation-audit-resource-permissions-workflow.yml
  title: Amazon Lake Formation Audit Resource Permissions
  type: Arazzo
  url: arazzo/amazon-lake-formation-audit-resource-permissions-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/arazzo/amazon-lake-formation-deregister-resource-workflow.yml
  title: Amazon Lake Formation Deregister Resource Lifecycle
  type: Arazzo
  url: arazzo/amazon-lake-formation-deregister-resource-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/arazzo/amazon-lake-formation-migrate-principal-permissions-workflow.yml
  title: Amazon Lake Formation Migrate Principal Permissions
  type: Arazzo
  url: arazzo/amazon-lake-formation-migrate-principal-permissions-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/arazzo/amazon-lake-formation-register-and-grant-workflow.yml
  title: Amazon Lake Formation Register Resource and Grant Permissions
  type: Arazzo
  url: arazzo/amazon-lake-formation-register-and-grant-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/arazzo/amazon-lake-formation-reregister-resource-role-workflow.yml
  title: Amazon Lake Formation Rotate Resource Data Access Role
  type: Arazzo
  url: arazzo/amazon-lake-formation-reregister-resource-role-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/arazzo/amazon-lake-formation-revoke-and-verify-workflow.yml
  title: Amazon Lake Formation Revoke Permissions and Verify
  type: Arazzo
  url: arazzo/amazon-lake-formation-revoke-and-verify-workflow.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/big-data/category/analytics/aws-lake-formation/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/lakeformation/home
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/lakeformation/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/lake-formation/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/lake-formation/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/lake-formation/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/lake-formation/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/rules/amazon-lake-formation-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-lake-formation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lake-formation/vocabulary/amazon-lake-formation-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-lake-formation-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: commercial
  href: https://artifacts.apis.io/amazon-lake-formation/terms/amazon-lake-formation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-lake-formation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-lake-formation/compliance/amazon-lake-formation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-lake-formation-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-lake-formation/ai-preferences/amazon-lake-formation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-lake-formation-ai-preferences.yml
created: '2024-01-15'
description: AWS Lake Formation is a service that makes it easy to set up a secure data lake in days, providing centralized governance and security for data stored in Amazon S3 and other AWS data stores with fine-grained access control.
examples:
- key_count: 3
  name: Amazon Lake Formation Permission Example
  slug: amazon-lake-formation-permission-example
- key_count: 3
  name: Amazon Lake Formation Resource Example
  slug: amazon-lake-formation-resource-example
features:
- description: Grant table, column, row, and cell-level permissions to data in your data lake.
  name: Fine-Grained Access Control
- description: Centrally define and manage security, governance, and auditing policies across the data lake.
  name: Centralized Governance
- description: Integrates with AWS Glue Data Catalog to discover, catalog, and share metadata.
  name: Data Catalog Integration
- description: Securely share data across AWS accounts without copying it.
  name: Cross-Account Data Sharing
- description: ACID transactions and automatic compaction for governed tables stored in S3.
  name: Governed Tables
finops:
- has_sources: true
  method: derived
  name: Amazon Lake Formation Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-lake-formation-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Manage and secure data stored in S3 as the data lake storage layer.
  name: Amazon S3
- description: Use Glue Data Catalog as the metadata store and Glue ETL for data transformation.
  name: AWS Glue
- description: Query data lake data using Athena with Lake Formation access controls enforced.
  name: Amazon Athena
- description: Use Redshift Spectrum to query data lake with Lake Formation permissions.
  name: Amazon Redshift
json_schemas:
- name: CreateLakeFormationIdentityCenterConfigurationRequest
  property_count: 5
  slug: amazon-lake-formation-create-lake-formation-identity-center-configuration-request
- name: DescribeLakeFormationIdentityCenterConfigurationResponse
  property_count: 7
  slug: amazon-lake-formation-describe-lake-formation-identity-center-configuration-response
- name: GetTableObjectsRequest
  property_count: 8
  slug: amazon-lake-formation-get-table-objects-request
- name: GetTemporaryGluePartitionCredentialsRequest
  property_count: 6
  slug: amazon-lake-formation-get-temporary-glue-partition-credentials-request
- name: GetTemporaryGlueTableCredentialsRequest
  property_count: 7
  slug: amazon-lake-formation-get-temporary-glue-table-credentials-request
- name: Permission
  property_count: 3
  slug: amazon-lake-formation-permission
- name: DataLakeResource
  property_count: 3
  slug: amazon-lake-formation-resource
- name: UpdateLakeFormationIdentityCenterConfigurationRequest
  property_count: 5
  slug: amazon-lake-formation-update-lake-formation-identity-center-configuration-request
json_structures:
- name: Amazon Lake Formation Permission Structure
  property_count: 3
  slug: amazon-lake-formation-permission-structure
- name: Amazon Lake Formation Resource Structure
  property_count: 3
  slug: amazon-lake-formation-resource-structure
jsonld:
- class_count: 2
  name: Amazon Lake Formation Context
  property_count: 7
  slug: amazon-lake-formation-context
layout: provider
modified: '2026-09-16'
name: Amazon Lake Formation
nav: Providers
network: true
overview: 'Amazon Lake Formation is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Resources API and Lake Formation Operations API. Tagged areas include Access Control, Analytics, Amazon Web Services, Data Governance, and Data Lake.


  The Amazon Lake Formation catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Lake Formation''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, engineering blog, support, and 53 more developer resources.'
plans:
- name: Amazon Lake Formation Plans Pricing
  plan_count: 0
  slug: amazon-lake-formation-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: Amazon Lake Formation Rate Limits
  slug: amazon-lake-formation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Lake Formation — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-lake-formation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Amazon Lake Formation API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: amazon-lake-formation-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon Lake Formation API Rules
  rule_count: 22
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 13
  slug: amazon-lake-formation-spectral-rules
score:
  band: exemplar
  composite: 71.4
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
    base: 68.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.41
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 80.2
    discoverability: 85.7
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/amazon-lake-formation/amazon-lake-formation-2026-06-20T171721.png
security:
- kind: authentication
  name: Amazon Lake Formation Authentication
  slug: amazon-lake-formation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Lake Formation Domain Security
  slug: amazon-lake-formation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Lake Formation Vulnerability Disclosure
  slug: amazon-lake-formation-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Lake Formation Trust Center
  slug: amazon-lake-formation-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-lake-formation
tags:
- Access Control
- Analytics
- Amazon Web Services
- Data Governance
- Data Lake
- S3
use_cases:
- description: Implement fine-grained access control for data stored in S3 with row and column-level security.
  name: Data Lake Security
- description: Enable business users to discover and access approved data without manual provisioning.
  name: Self-Service Analytics
- description: Share data lake resources across AWS accounts and organizations.
  name: Cross-Account Data Sharing
website: https://aws.amazon.com/lake-formation/
---
