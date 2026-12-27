---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Amazon Secrets Manager Agentic Access
  operation_count: 24
  slug: amazon-secrets-manager-agentic-access
  summary_line: 24 operations · 19 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for generating passwords.
  name: Amazon Secrets Manager Passwords API
  phrasing_intents:
  - id: GetRandomPassword
    intent: Generate a random password
    question: Can Secrets Manager generate a strong random password for a new database user?
  phrasing_ops: 1
  slug: amazon-secrets-manager-passwords-api
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for rotating secrets.
  name: Amazon Secrets Manager Rotation API
  phrasing_intents:
  - id: RotateSecret
    intent: Rotate a secret
    question: How do I set up automatic rotation for a stored database credential?
  phrasing_ops: 1
  slug: amazon-secrets-manager-rotation-api
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing secrets.
  name: Amazon Secrets Manager Secrets API
  phrasing_intents:
  - id: DeleteSecret
    intent: Delete a secret
    question: How do I delete a secret and all of its versions?
  - id: DescribeSecret
    intent: View a secret's metadata
    question: What rotation settings and tags does a particular secret have?
  - id: ListSecrets
    intent: List secrets in the account
    question: Which secrets are stored in my AWS account?
  - id: RestoreSecret
    intent: Restore a secret scheduled for deletion
    question: How do I undo the deletion of a secret during its recovery window?
  - id: UpdateSecret
    intent: Update a secret's details
    question: How can I change the description of a secret I already created?
  - id: GetSecretValue
    intent: Retrieve a secret's value
    question: How do I read the actual password stored inside a secret?
  - id: PutSecretValue
    intent: Add a new version of a secret's value
    question: How do I store a new value for an existing secret as a fresh version?
  phrasing_ops: 7
  slug: amazon-secrets-manager-secrets-api
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: The Amazon Secrets Manager API API from Amazon Secrets Manager — 2 operation(s) for amazon secrets manager api.
  name: Amazon Secrets Manager Amazon Secrets Manager API
  phrasing_intents:
  - id: TagResource
    intent: Add tags to a secret
    question: How do I attach cost-allocation tags to a secret in AWS Secrets Manager?
  - id: UntagResource
    intent: Remove tags from a secret
    question: How can I strip specific tag keys off a secret?
  phrasing_ops: 2
  slug: amazon-secrets-manager-amazon-secrets-manager-api-api
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: The Secrets Manager Operations API from Amazon Secrets Manager — 5 operation(s) for secrets manager operations.
  name: Amazon Secrets Manager Secrets Manager Operations API
  phrasing_intents:
  - id: CancelRotateSecret
    intent: Stop automatic rotation of a secret
    question: How do I stop automatic rotation on a secret?
  - id: ListSecretVersionIds
    intent: List versions of a secret
    question: Which versions exist for a secret?
  - id: RemoveRegionsFromReplication
    intent: Delete replica copies of a secret
    question: How do I delete a secret's replica in a Region?
  - id: StopReplicationToReplica
    intent: Promote a replica to a primary secret
    question: How do I promote a replica secret to primary?
  - id: UpdateSecretVersionStage
    intent: Move a staging label on a secret version
    question: How do I move the AWSCURRENT label to a new version?
  phrasing_ops: 5
  slug: amazon-secrets-manager-operations-api
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: The Secrets Manager Resource Policy API from Amazon Secrets Manager — 4 operation(s) for secrets manager resource policy.
  name: Amazon Secrets Manager Secrets Manager Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a secret's resource policy
    question: How do I remove the resource-based policy from a secret?
  - id: GetResourcePolicy
    intent: Get a secret's resource policy
    question: What resource-based policy is attached to a secret?
  - id: PutResourcePolicy
    intent: Attach a resource policy to a secret
    question: How do I attach a resource-based policy to a secret?
  - id: ValidateResourcePolicy
    intent: Validate a resource policy for a secret
    question: Does this resource policy on my secret allow broad access?
  phrasing_ops: 4
  slug: amazon-secrets-manager-resource-policy-api
- baseURL: https://secretsmanager.{region}.amazonaws.com
  baseurl_source: declared
  description: The Secrets Manager Secret Value API from Amazon Secrets Manager — 3 operation(s) for secrets manager secret value.
  name: Amazon Secrets Manager Secrets Manager Secret Value API
  phrasing_intents:
  - id: BatchGetSecretValue
    intent: Get the values of several secrets at once
    question: How do I fetch the secret strings of up to 20 secrets in one call?
  - id: GetSecretValue
    intent: Get one secret's value
    question: How do I read the current value of a secret?
  - id: PutSecretValue
    intent: Add a new version to a secret
    question: How do I rotate a secret by adding a new encrypted value?
  phrasing_ops: 3
  slug: amazon-secrets-manager-secret-value-api
arazzos:
- description: Create a new secret, then immediately retrieve its decrypted value to confirm it was stored.
  name: Amazon Secrets Manager Create and Read Secret
  slug: amazon-secrets-manager-create-and-read-secret-workflow
- description: List secrets filtered by name, branch on whether a match exists, then describe and schedule deletion of the matched secret.
  name: Amazon Secrets Manager Find and Delete Secret
  slug: amazon-secrets-manager-find-and-delete-secret-workflow
- description: Generate a random password, store it as a new secret, then read the secret value back to confirm it was saved.
  name: Amazon Secrets Manager Generate Password and Store Secret
  slug: amazon-secrets-manager-generate-password-and-store-secret-workflow
- description: Cancel the scheduled deletion of a secret with RestoreSecret, then describe it to confirm the DeletedDate was cleared.
  name: Amazon Secrets Manager Restore Deleted Secret
  slug: amazon-secrets-manager-restore-deleted-secret-workflow
- description: Start rotation on a secret with a Lambda rotation function, then describe it to confirm rotation is configured.
  name: Amazon Secrets Manager Rotate and Describe
  slug: amazon-secrets-manager-rotate-and-describe-workflow
- description: Store a new encrypted version of a secret with PutSecretValue, then read the current value to confirm the update.
  name: Amazon Secrets Manager Put New Version and Verify
  slug: amazon-secrets-manager-rotate-version-and-verify-workflow
- description: Attach tags to a secret with TagResource, then describe the secret to confirm the tags are present in its metadata.
  name: Amazon Secrets Manager Tag Secret and Verify
  slug: amazon-secrets-manager-tag-secret-and-verify-workflow
- description: Update a secret's description and KMS key with UpdateSecret, then describe it to confirm the new metadata was applied.
  name: Amazon Secrets Manager Update Metadata and Verify
  slug: amazon-secrets-manager-update-metadata-and-verify-workflow
artifact_total: 94
collections:
- collection_type: postman
  name: Amazon Secrets Manager API
  slug: postman-amazon-secrets-manager
- collection_type: open
  name: Amazon Secrets Manager Passwords API
  slug: open-amazon-secrets-manager-passwords-api
- collection_type: open
  name: Amazon Secrets Manager Passwords Rotation API
  slug: open-amazon-secrets-manager-rotation-api
- collection_type: open
  name: Amazon Manager Passwords Secrets API
  slug: open-amazon-secrets-manager-secrets-api
- collection_type: open
  name: 'Amazon Secrets Manager Passwords #TagResource API'
  slug: open-amazon-secrets-manager-tagresource-api
- collection_type: open
  name: 'Amazon Secrets Manager Passwords #UntagResource API'
  slug: open-amazon-secrets-manager-untagresource-api
- collection_type: open
  name: Amazon Secrets Manager API
  slug: open-amazon-secrets-manager
common:
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/rules/amazon-secrets-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-secrets-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/rules/amazon-secrets-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-secrets-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/rules/amazon-secrets-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-secrets-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/vocabulary/amazon-secrets-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-secrets-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/conventions/amazon-secrets-manager-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-secrets-manager-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/sdkref/latest/guide/overview.html
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/hosts/amazon-secrets-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-secrets-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/vendors/amazon-secrets-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-secrets-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/packages/amazon-secrets-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-secrets-manager-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: operate
  href: https://artifacts.apis.io/amazon-secrets-manager/rate-limits/amazon-secrets-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-secrets-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-secrets-manager/finops/amazon-secrets-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-secrets-manager-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-secrets-manager/plans/amazon-secrets-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-secrets-manager-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/secrets-manager/
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/capabilities/amazon-secrets-manager-capability-edges.yml
  title: Amazon Secrets Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-secrets-manager-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-secrets-manager/agentic-access/amazon-secrets-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-secrets-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-secrets-manager/security/amazon-secrets-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-secrets-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-secrets-manager/security/amazon-secrets-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-secrets-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-secrets-manager/security/amazon-secrets-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-secrets-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-secrets-manager/authentication/amazon-secrets-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-secrets-manager-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/packages/amazon-secrets-manager-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-secrets-manager-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-secrets-manager/well-known/amazon-secrets-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-secrets-manager-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-secrets-manager/well-known/amazon-secrets-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-secrets-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-secrets-manager/mcp/amazon-secrets-manager-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-secrets-manager-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-secrets-manager/llms/amazon-secrets-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-secrets-manager-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/overlays/amazon-secrets-manager-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-secrets-manager-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/conformance/amazon-secrets-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-secrets-manager-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/errors/amazon-secrets-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-secrets-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/lifecycle/amazon-secrets-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-secrets-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/conventions/amazon-secrets-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-secrets-manager-conventions.yml
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/cli/amazon-secrets-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-secrets-manager-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/data-model/amazon-secrets-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-secrets-manager-data-model.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-secrets-manager/overview
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-create-and-read-secret-workflow.yml
  title: Amazon Secrets Manager Create and Read Secret
  type: Arazzo
  url: arazzo/amazon-secrets-manager-create-and-read-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-find-and-delete-secret-workflow.yml
  title: Amazon Secrets Manager Find and Delete Secret
  type: Arazzo
  url: arazzo/amazon-secrets-manager-find-and-delete-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-generate-password-and-store-secret-workflow.yml
  title: Amazon Secrets Manager Generate Password and Store Secret
  type: Arazzo
  url: arazzo/amazon-secrets-manager-generate-password-and-store-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-restore-deleted-secret-workflow.yml
  title: Amazon Secrets Manager Restore Deleted Secret
  type: Arazzo
  url: arazzo/amazon-secrets-manager-restore-deleted-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-rotate-and-describe-workflow.yml
  title: Amazon Secrets Manager Rotate and Describe
  type: Arazzo
  url: arazzo/amazon-secrets-manager-rotate-and-describe-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-rotate-version-and-verify-workflow.yml
  title: Amazon Secrets Manager Put New Version and Verify
  type: Arazzo
  url: arazzo/amazon-secrets-manager-rotate-version-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-tag-secret-and-verify-workflow.yml
  title: Amazon Secrets Manager Tag Secret and Verify
  type: Arazzo
  url: arazzo/amazon-secrets-manager-tag-secret-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/arazzo/amazon-secrets-manager-update-metadata-and-verify-workflow.yml
  title: Amazon Secrets Manager Update Metadata and Verify
  type: Arazzo
  url: arazzo/amazon-secrets-manager-update-metadata-and-verify-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/secrets-manager/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/secretsmanager/latest/userguide/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/secretsmanager/latest/apireference/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/secretsmanager/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/secrets-manager/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/secrets-manager/faqs/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/secretsmanager/latest/userguide/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-secrets-manager
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/rules/amazon-secrets-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-secrets-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/vocabulary/amazon-secrets-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-secrets-manager-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-ld/amazon-secrets-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-secrets-manager-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-secrets-manager/json-schema/amazon-secrets-manager-get-random-password-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-secrets-manager-get-random-password-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-secrets-manager/json-schema/amazon-secrets-manager-list-secrets-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-secrets-manager-list-secrets-response-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-secrets-manager/json-schema/amazon-secrets-manager-tag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-secrets-manager-tag-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-structure/amazon-secrets-manager-get-random-password-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-secrets-manager-get-random-password-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-structure/amazon-secrets-manager-list-secrets-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-secrets-manager-list-secrets-response-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-structure/amazon-secrets-manager-rotation-rules-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-secrets-manager-rotation-rules-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-structure/amazon-secrets-manager-secret-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-secrets-manager-secret-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-structure/amazon-secrets-manager-secret-value-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-secrets-manager-secret-value-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-secrets-manager/json-structure/amazon-secrets-manager-tag-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-secrets-manager-tag-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/examples/amazon-secrets-manager-get-random-password-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-secrets-manager-get-random-password-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/examples/amazon-secrets-manager-list-secrets-response-example.json
  title: ''
  type: Examples
  url: examples/amazon-secrets-manager-list-secrets-response-example.json
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/examples/amazon-secrets-manager-rotation-rules-example.json
  title: ''
  type: Examples
  url: examples/amazon-secrets-manager-rotation-rules-example.json
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/examples/amazon-secrets-manager-secret-example.json
  title: ''
  type: Examples
  url: examples/amazon-secrets-manager-secret-example.json
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/examples/amazon-secrets-manager-secret-value-example.json
  title: ''
  type: Examples
  url: examples/amazon-secrets-manager-secret-value-example.json
- group: build
  href: https://artifacts.apis.io/amazon-secrets-manager/examples/amazon-secrets-manager-tag-example.json
  title: ''
  type: Examples
  url: examples/amazon-secrets-manager-tag-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-secrets-manager/terms/amazon-secrets-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-secrets-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/privacy/amazon-secrets-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-secrets-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/compliance/amazon-secrets-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-secrets-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-secrets-manager/eligibility/amazon-secrets-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-secrets-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-secrets-manager/ai-preferences/amazon-secrets-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-secrets-manager-ai-preferences.yml
created: '2024-01-01'
description: Amazon Secrets Manager helps you manage, retrieve, and rotate database credentials, API keys, and other secrets throughout their lifecycle. It provides centralized secrets management with built-in integration for Amazon RDS, Amazon Redshift, and Amazon DocumentDB, enabling automatic rotation of secrets without requiring application changes.
examples:
- key_count: 1
  name: Amazon Secrets Manager Get Random Password Response Example
  slug: amazon-secrets-manager-get-random-password-response-example
- key_count: 2
  name: Amazon Secrets Manager List Secrets Response Example
  slug: amazon-secrets-manager-list-secrets-response-example
- key_count: 3
  name: Amazon Secrets Manager Rotation Rules Example
  slug: amazon-secrets-manager-rotation-rules-example
- key_count: 16
  name: Amazon Secrets Manager Secret Example
  slug: amazon-secrets-manager-secret-example
- key_count: 7
  name: Amazon Secrets Manager Secret Value Example
  slug: amazon-secrets-manager-secret-value-example
- key_count: 2
  name: Amazon Secrets Manager Tag Example
  slug: amazon-secrets-manager-tag-example
features:
- description: Automatically rotate secrets on a schedule using AWS Lambda rotation functions without changing application code.
  name: Automatic Secret Rotation
- description: Store and manage all secrets in a single, centralized location with fine-grained access controls.
  name: Centralized Secret Storage
- description: Built-in integration with Amazon RDS, Aurora, Redshift, and DocumentDB for automatic credential rotation.
  name: Native Database Integration
- description: Maintain multiple versions of a secret simultaneously to support zero-downtime rotation.
  name: Secret Versioning
- description: Log all secret access and management actions via AWS CloudTrail for compliance and audit purposes.
  name: Audit and Compliance
- description: Share secrets across AWS accounts using resource-based policies.
  name: Cross-Account Access
- description: All secrets are encrypted at rest using AWS KMS keys you control.
  name: Encryption at Rest
- description: Generate cryptographically secure random passwords with configurable complexity requirements.
  name: Random Password Generation
finops:
- has_sources: true
  method: derived
  name: Amazon Secrets Manager Finops
  primary_unit: secret
  service_category: ''
  slug: amazon-secrets-manager-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-secrets-manager.png
integrations:
- description: Native integration for automatic rotation of RDS database credentials.
  name: Amazon RDS
- description: Built-in support for rotating Aurora database master user passwords.
  name: Amazon Aurora
- description: Automatic rotation of Redshift cluster credentials.
  name: Amazon Redshift
- description: Native rotation support for DocumentDB user credentials.
  name: Amazon DocumentDB
- description: Lambda-powered custom rotation functions for any secret type.
  name: AWS Lambda
- description: Audit logging of all Secrets Manager API calls via CloudTrail.
  name: AWS CloudTrail
- description: Encryption of secrets at rest using customer-managed KMS keys.
  name: AWS KMS
- description: Fine-grained access control for secrets using IAM policies and resource-based policies.
  name: AWS IAM
- description: Provision and manage secrets as part of CloudFormation stacks.
  name: AWS CloudFormation
json_schemas:
- name: BatchGetSecretValueRequest
  property_count: 4
  slug: amazon-secrets-manager-batch-get-secret-value-request
- name: BatchGetSecretValueResponse
  property_count: 3
  slug: amazon-secrets-manager-batch-get-secret-value-response
- name: CancelRotateSecretResponse
  property_count: 3
  slug: amazon-secrets-manager-cancel-rotate-secret-response
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-secrets-manager-delete-resource-policy-request
- name: GetRandomPasswordResponse
  property_count: 1
  slug: amazon-secrets-manager-get-random-password-response
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-secrets-manager-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 3
  slug: amazon-secrets-manager-get-resource-policy-response
- name: GetSecretValueRequest
  property_count: 3
  slug: amazon-secrets-manager-get-secret-value-request
- name: GetSecretValueResponse
  property_count: 7
  slug: amazon-secrets-manager-get-secret-value-response
- name: ListSecretVersionIdsRequest
  property_count: 4
  slug: amazon-secrets-manager-list-secret-version-ids-request
- name: ListSecretVersionIdsResponse
  property_count: 4
  slug: amazon-secrets-manager-list-secret-version-ids-response
- name: ListSecretsResponse
  property_count: 2
  slug: amazon-secrets-manager-list-secrets-response
- name: PutResourcePolicyRequest
  property_count: 3
  slug: amazon-secrets-manager-put-resource-policy-request
- name: PutSecretValueRequest
  property_count: 6
  slug: amazon-secrets-manager-put-secret-value-request
- name: PutSecretValueResponse
  property_count: 4
  slug: amazon-secrets-manager-put-secret-value-response
- name: RemoveRegionsFromReplicationRequest
  property_count: 2
  slug: amazon-secrets-manager-remove-regions-from-replication-request
- name: RemoveRegionsFromReplicationResponse
  property_count: 2
  slug: amazon-secrets-manager-remove-regions-from-replication-response
- name: RotationRules
  property_count: 3
  slug: amazon-secrets-manager-rotation-rules
- name: Secret
  property_count: 16
  slug: amazon-secrets-manager-secret
- name: SecretValue
  property_count: 7
  slug: amazon-secrets-manager-secret-value
- name: Tag
  property_count: 2
  slug: amazon-secrets-manager-tag
- name: UpdateSecretVersionStageRequest
  property_count: 4
  slug: amazon-secrets-manager-update-secret-version-stage-request
- name: ValidateResourcePolicyRequest
  property_count: 2
  slug: amazon-secrets-manager-validate-resource-policy-request
- name: ValidateResourcePolicyResponse
  property_count: 2
  slug: amazon-secrets-manager-validate-resource-policy-response
json_structures:
- name: Amazon Secrets Manager Get Random Password Response Structure
  property_count: 1
  slug: amazon-secrets-manager-get-random-password-response-structure
- name: Amazon Secrets Manager List Secrets Response Structure
  property_count: 2
  slug: amazon-secrets-manager-list-secrets-response-structure
- name: Amazon Secrets Manager Rotation Rules Structure
  property_count: 3
  slug: amazon-secrets-manager-rotation-rules-structure
- name: Amazon Secrets Manager Secret Structure
  property_count: 16
  slug: amazon-secrets-manager-secret-structure
- name: Amazon Secrets Manager Secret Value Structure
  property_count: 7
  slug: amazon-secrets-manager-secret-value-structure
- name: Amazon Secrets Manager Tag Structure
  property_count: 2
  slug: amazon-secrets-manager-tag-structure
jsonld:
- class_count: 6
  name: Amazon Secrets Manager Context
  property_count: 27
  slug: amazon-secrets-manager-context
layout: provider
modified: '2026-09-16'
name: Amazon Secrets Manager
nav: Providers
network: true
overview: 'Amazon Secrets Manager is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Passwords API, Rotation API, Secrets API, and 4 more. Tagged areas include Amazon Web Services, Configuration, Credentials, Rotation, and Secrets.


  The Amazon Secrets Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Secrets Manager''s developer surface includes signup flow, authentication, CLI, developer portal, getting-started guide, documentation, API reference, and 79 more developer resources.'
plans:
- name: Amazon Secrets Manager Plans Pricing
  plan_count: 3
  slug: amazon-secrets-manager-plans-pricing
- name: Amazon Secrets Manager Price Estimates
  plan_count: 0
  slug: amazon-secrets-manager-price-estimates
random_paper: 28
rate_limits:
- limit_count: 13
  name: Amazon Secrets Manager Rate Limits
  slug: amazon-secrets-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Secrets Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-secrets-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Secrets Manager API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-secrets-manager-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Secrets Manager API Rules
  rule_count: 23
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 13
  slug: amazon-secrets-manager-spectral-rules
score:
  band: exemplar
  composite: 79.5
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
    base: 77.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.53
  coverage:
    artifact_dirs: 47
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 86.8
    developer_ergonomics: 80.2
    discoverability: 75.0
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.5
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
screenshot: https://apis.io/screenshots/amazon-secrets-manager/amazon-secrets-manager-2026-06-20T171815.png
security:
- kind: authentication
  name: Amazon Secrets Manager Authentication
  slug: amazon-secrets-manager-authentication
  summary_line: aws-sigv4 · 1 scheme
- kind: domain-security
  name: Amazon Secrets Manager Domain Security
  slug: amazon-secrets-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Secrets Manager Vulnerability Disclosure
  slug: amazon-secrets-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Secrets Manager Trust Center
  slug: amazon-secrets-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-secrets-manager
tags:
- Amazon Web Services
- Configuration
- Credentials
- Rotation
- Secrets
- Security
use_cases:
- description: Automatically rotate and manage database credentials for RDS, Aurora, and other databases.
  name: Database Credential Management
- description: Securely store and retrieve API keys, OAuth tokens, and other third-party service credentials.
  name: API Key Storage
- description: Centralize sensitive application configuration such as connection strings and encryption keys.
  name: Application Configuration
- description: Share service-to-service credentials securely across microservices without embedding in code.
  name: Cross-Service Credentials
- description: Meet compliance requirements like PCI DSS and SOC 2 by enforcing regular credential rotation.
  name: Compliance Secret Rotation
- description: Enforce organizational policies on secret creation, rotation schedules, and access patterns.
  name: Secrets Lifecycle Governance
website: https://aws.amazon.com/secrets-manager/
---
