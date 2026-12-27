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
    cli: na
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 14
  name: Amazon Payment Cryptography Agentic Access
  operation_count: 32
  slug: amazon-payment-cryptography-agentic-access
  summary_line: 32 operations · 21 acting · 14 human-in-the-loop
api_count: 5
apis:
- baseURL: https://controlplane.payment-cryptography.amazonaws.com
  baseurl_source: declared
  description: The Payment Cryptography Control Plane API from Amazon Payment Cryptography — 20 operation(s) for payment cryptography control plane.
  name: Amazon Payment Cryptography Payment Cryptography Control Plane API
  phrasing_intents:
  - id: ExportKey
    intent: Export a key from Payment Cryptography
    question: How do I export a key from Payment Cryptography so a partner can use it?
  - id: ImportKey
    intent: Import a key into Payment Cryptography
    question: How do I import a symmetric key into Payment Cryptography?
  - id: RestoreKey
    intent: Restore a key scheduled for deletion
    question: How do I undo a scheduled key deletion?
  - id: CreateKey
    intent: Create a Payment Cryptography key
    question: How do I create a new key for encryption and decryption?
  - id: GetKey
    intent: Get a key's metadata
    question: What are the attributes and state of a key?
  - id: DeleteKey
    intent: Delete a key
    question: How do I permanently delete a key?
  - id: ListKeys
    intent: List keys in the account
    question: Which keys exist in my account?
  - id: GetParametersForExport
    intent: Get parameters to export a key
    question: What do I need before exporting a key?
  phrasing_ops: 20
  slug: amazon-payment-cryptography-payment-cryptography-control-plane-api
- baseURL: https://controlplane.payment-cryptography.amazonaws.com
  baseurl_source: declared
  description: The Payment Cryptography Default Key Replication Region API from Amazon Payment Cryptography — 3 operation(s) for payment cryptography default key replication region.
  name: Amazon Payment Cryptography Payment Cryptography Default Key Replication Region API
  phrasing_intents:
  - id: DisableDefaultKeyReplicationRegions
    intent: Stop automatic key replication to regions
    question: How do I stop new keys from being replicated to certain regions automatically?
  - id: EnableDefaultKeyReplicationRegions
    intent: Enable automatic key replication to regions
    question: How do I make new keys replicate automatically to other regions?
  - id: GetDefaultKeyReplicationRegions
    intent: List default Multi-Region key replication regions
    question: In which regions are new Multi-Region keys replicated automatically?
  phrasing_ops: 3
  slug: amazon-payment-cryptography-default-key-replication-region-api
- baseURL: https://dataplane.payment-cryptography.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Payment Cryptography Operations API from Amazon Payment Cryptography — 6 operation(s) for payment cryptography operations.
  name: Amazon Payment Cryptography Payment Cryptography Operations API
  phrasing_intents:
  - id: AssociateMpaTeam
    intent: Require multi-party approval for a protected operation
    question: How do I require two people to approve a protected operation before it runs?
  - id: DisassociateMpaTeam
    intent: Remove an MPA team from a protected operation
    question: How do I stop a Multi-Party Approval team from protecting a protected operation?
  - id: GetCertificateSigningRequest
    intent: Create a certificate signing request
    question: How do I generate a CSR for a key pair to get a certificate?
  - id: GetMpaTeamAssociation
    intent: Check which MPA team protects an operation
    question: Which Multi-Party Approval team is protecting a protected operation?
  - id: AddKeyReplicationRegions
    intent: Add replication regions to a key
    question: How do I make a key available in more regions?
  - id: RemoveKeyReplicationRegions
    intent: Remove replication regions from a key
    question: How do I stop a key from being used in certain regions?
  - id: DecryptData
    intent: Decrypt encrypted data
    question: How do I get the original plaintext data back from ciphertext?
  - id: EncryptData
    intent: Encrypt plaintext data
    question: How do I protect sensitive data as ciphertext?
  phrasing_ops: 18
  slug: amazon-payment-cryptography-operations-api
- baseURL: https://controlplane.payment-cryptography.amazonaws.com
  baseurl_source: declared
  description: The Payment Cryptography Resource Policy API from Amazon Payment Cryptography — 3 operation(s) for payment cryptography resource policy.
  name: Amazon Payment Cryptography Payment Cryptography Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Remove a key's resource-based policy
    question: How do I revoke the resource-based policy attached to a Payment Cryptography key?
  - id: GetResourcePolicy
    intent: Get a key's resource-based policy
    question: What resource-based policy is attached to a Payment Cryptography key?
  - id: PutResourcePolicy
    intent: Attach or replace a key's resource-based policy
    question: How do I grant cross-account access to a Payment Cryptography key with a resource-based policy?
  phrasing_ops: 3
  slug: amazon-payment-cryptography-resource-policy-api
- baseURL: https://dataplane.payment-cryptography.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Payment Cryptography Pindata API from Amazon Payment Cryptography — 3 operation(s) for payment cryptography pindata.
  name: Amazon Payment Cryptography Payment Cryptography Pindata API
  phrasing_intents:
  - id: GeneratePinData
    intent: Generate a PIN and PVV for a card
    question: How do I generate a new card PIN and PVV for issuance?
  - id: TranslatePinData
    intent: Translate an encrypted PIN block between keys
    question: How do I change an encrypted PIN block from one encryption key to another?
  - id: VerifyPinData
    intent: Verify a cardholder's PIN
    question: How do I check whether a cardholder's entered PIN is correct?
  phrasing_ops: 3
  slug: amazon-payment-cryptography-pindata-api
artifact_total: 376
collections:
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-createalias-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateKey API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-createkey-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.DeleteAlias API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-deletealias-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.DeleteKey API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-deletekey-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ExportKey API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-exportkey-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetAlias API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getalias-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetKey API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getkey-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetParametersForExport API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getparametersforexport-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetParametersForImport API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getparametersforimport-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetPublicKeyCertificate API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getpublickeycertificate-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ImportKey API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-importkey-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ListAliases API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-listaliases-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ListKeys API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-listkeys-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ListTagsForResource API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-listtagsforresource-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.RestoreKey API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-restorekey-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.StartKeyUsage API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-startkeyusage-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.StopKeyUsage API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-stopkeyusage-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.TagResource API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-tagresource-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.UntagResource API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-untagresource-api
- collection_type: postman
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.UpdateAlias API'
  slug: postman-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-updatealias-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-createalias-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateKey API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-createkey-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.DeleteAlias API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-deletealias-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.DeleteKey API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-deletekey-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ExportKey API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-exportkey-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetAlias API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getalias-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetKey API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getkey-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetParametersForExport API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getparametersforexport-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetParametersForImport API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getparametersforimport-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.GetPublicKeyCertificate API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-getpublickeycertificate-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ImportKey API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-importkey-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ListAliases API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-listaliases-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ListKeys API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-listkeys-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.ListTagsForResource API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-listtagsforresource-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.RestoreKey API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-restorekey-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.StartKeyUsage API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-startkeyusage-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.StopKeyUsage API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-stopkeyusage-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.TagResource API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-tagresource-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.UntagResource API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-untagresource-api
- collection_type: open
  name: 'Payment Cryptography Control Plane #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.CreateAlias #X Amz Target=PaymentCryptographyControlPlane.UpdateAlias API'
  slug: open-amazon-payment-cryptography-x-amz-target-paymentcryptographycontrolplane-updatealias-api
- collection_type: open
  name: Payment Cryptography Control Plane
  slug: open-amazon-payment-cryptography
common:
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/rules/amazon-payment-cryptography-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-payment-cryptography-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/rules/amazon-payment-cryptography-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-payment-cryptography-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/rules/amazon-payment-cryptography-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-payment-cryptography-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-ld/amazon-payment-cryptography-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-payment-cryptography-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/vocabulary/amazon-payment-cryptography-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-payment-cryptography-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-payment-cryptography/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/data-model/amazon-payment-cryptography-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-payment-cryptography-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-payment-cryptography/changelog/amazon-payment-cryptography-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-payment-cryptography-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/conventions/amazon-payment-cryptography-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-payment-cryptography-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/lifecycle/amazon-payment-cryptography-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-payment-cryptography-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/errors/amazon-payment-cryptography-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-payment-cryptography-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/conformance/amazon-payment-cryptography-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-payment-cryptography-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-payment-cryptography/llms/amazon-payment-cryptography-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-payment-cryptography-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-payment-cryptography/well-known/amazon-payment-cryptography-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-payment-cryptography-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-payment-cryptography/well-known/amazon-payment-cryptography-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-payment-cryptography-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-payment-cryptography/hosts/amazon-payment-cryptography-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-payment-cryptography-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-payment-cryptography/vendors/amazon-payment-cryptography-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-payment-cryptography-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-payment-cryptography/packages/amazon-payment-cryptography-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-payment-cryptography-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-payment-cryptography/packages/amazon-payment-cryptography-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-payment-cryptography-packages.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-payment-cryptography/plans/amazon-payment-cryptography-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-payment-cryptography-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-payment-cryptography/rate-limits/amazon-payment-cryptography-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-payment-cryptography-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-payment-cryptography/finops/amazon-payment-cryptography-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-payment-cryptography-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-payment-cryptography/capabilities/amazon-payment-cryptography-capability-edges.yml
  title: Amazon Payment Cryptography Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-payment-cryptography-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-payment-cryptography/overview
- group: agent
  href: https://artifacts.apis.io/amazon-payment-cryptography/agentic-access/amazon-payment-cryptography-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-payment-cryptography-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-payment-cryptography/security/amazon-payment-cryptography-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-payment-cryptography-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-payment-cryptography/security/amazon-payment-cryptography-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-payment-cryptography-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-payment-cryptography/security/amazon-payment-cryptography-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-payment-cryptography-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-payment-cryptography/authentication/amazon-payment-cryptography-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-payment-cryptography-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/payment-cryptography/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/payment-cryptography/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/payment-cryptography/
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
  url: https://console.aws.amazon.com/payment-cryptography/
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
  href: https://artifacts.apis.io/amazon-payment-cryptography/rules/amazon-payment-cryptography-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-payment-cryptography-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/vocabulary/amazon-payment-cryptography-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-payment-cryptography-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-ld/amazon-payment-cryptography-openapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-payment-cryptography-openapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-schema/openapi-access-denied-exception-schema.json
  title: Openapi Access Denied Exception
  type: JSONSchema
  url: json-schema/openapi-access-denied-exception-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-schema/openapi-alias-name-schema.json
  title: Openapi Alias Name
  type: JSONSchema
  url: json-schema/openapi-alias-name-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-schema/openapi-alias-schema.json
  title: Openapi Alias
  type: JSONSchema
  url: json-schema/openapi-alias-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-schema/openapi-aliases-schema.json
  title: Openapi Aliases
  type: JSONSchema
  url: json-schema/openapi-aliases-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-payment-cryptography/json-schema/openapi-boolean-schema.json
  title: Openapi Boolean
  type: JSONSchema
  url: json-schema/openapi-boolean-schema.json
- group: commercial
  href: https://artifacts.apis.io/amazon-payment-cryptography/terms/amazon-payment-cryptography-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-payment-cryptography-terms-of-service.yml
created: '2026-03-16'
description: AWS Payment Cryptography is a managed service that makes it easy to build and maintain payment processing applications by providing cloud-based cryptographic capabilities. It enables you to perform cryptographic operations required by payment card industry standards without managing hardware security modules.
examples:
- key_count: 0
  name: Openapi Access Denied Exception Example
  slug: openapi-access-denied-exception-example
- key_count: 2
  name: Openapi Alias Example
  slug: openapi-alias-example
- key_count: 0
  name: Openapi Alias Name Example
  slug: openapi-alias-name-example
- key_count: 0
  name: Openapi Boolean Example
  slug: openapi-boolean-example
- key_count: 0
  name: Openapi Certificate Type Example
  slug: openapi-certificate-type-example
- key_count: 0
  name: Openapi Conflict Exception Example
  slug: openapi-conflict-exception-example
- key_count: 2
  name: Openapi Create Alias Input Example
  slug: openapi-create-alias-input-example
- key_count: 1
  name: Openapi Create Alias Output Example
  slug: openapi-create-alias-output-example
- key_count: 5
  name: Openapi Create Key Input Example
  slug: openapi-create-key-input-example
- key_count: 1
  name: Openapi Create Key Output Example
  slug: openapi-create-key-output-example
- key_count: 1
  name: Openapi Delete Alias Input Example
  slug: openapi-delete-alias-input-example
- key_count: 0
  name: Openapi Delete Alias Output Example
  slug: openapi-delete-alias-output-example
- key_count: 0
  name: Openapi Delete Key Input Delete Key In Days Integer Example
  slug: openapi-delete-key-input-delete-key-in-days-integer-example
- key_count: 2
  name: Openapi Delete Key Input Example
  slug: openapi-delete-key-input-example
- key_count: 1
  name: Openapi Delete Key Output Example
  slug: openapi-delete-key-output-example
- key_count: 2
  name: Openapi Export Key Input Example
  slug: openapi-export-key-input-example
- key_count: 2
  name: Openapi Export Key Material Example
  slug: openapi-export-key-material-example
- key_count: 1
  name: Openapi Export Key Output Example
  slug: openapi-export-key-output-example
- key_count: 0
  name: Openapi Export Token Id Example
  slug: openapi-export-token-id-example
- key_count: 1
  name: Openapi Export Tr31 Key Block Example
  slug: openapi-export-tr31-key-block-example
- key_count: 5
  name: Openapi Export Tr34 Key Block Example
  slug: openapi-export-tr34-key-block-example
- key_count: 1
  name: Openapi Get Alias Input Example
  slug: openapi-get-alias-input-example
- key_count: 1
  name: Openapi Get Alias Output Example
  slug: openapi-get-alias-output-example
- key_count: 1
  name: Openapi Get Key Input Example
  slug: openapi-get-key-input-example
- key_count: 1
  name: Openapi Get Key Output Example
  slug: openapi-get-key-output-example
- key_count: 2
  name: Openapi Get Parameters For Export Input Example
  slug: openapi-get-parameters-for-export-input-example
- key_count: 5
  name: Openapi Get Parameters For Export Output Example
  slug: openapi-get-parameters-for-export-output-example
- key_count: 2
  name: Openapi Get Parameters For Import Input Example
  slug: openapi-get-parameters-for-import-input-example
- key_count: 5
  name: Openapi Get Parameters For Import Output Example
  slug: openapi-get-parameters-for-import-output-example
- key_count: 1
  name: Openapi Get Public Key Certificate Input Example
  slug: openapi-get-public-key-certificate-input-example
- key_count: 2
  name: Openapi Get Public Key Certificate Output Example
  slug: openapi-get-public-key-certificate-output-example
- key_count: 0
  name: Openapi Hex Length16 Example
  slug: openapi-hex-length16-example
- key_count: 4
  name: Openapi Import Key Input Example
  slug: openapi-import-key-input-example
- key_count: 4
  name: Openapi Import Key Material Example
  slug: openapi-import-key-material-example
- key_count: 1
  name: Openapi Import Key Output Example
  slug: openapi-import-key-output-example
- key_count: 0
  name: Openapi Import Token Id Example
  slug: openapi-import-token-id-example
- key_count: 2
  name: Openapi Import Tr31 Key Block Example
  slug: openapi-import-tr31-key-block-example
- key_count: 6
  name: Openapi Import Tr34 Key Block Example
  slug: openapi-import-tr34-key-block-example
- key_count: 0
  name: Openapi Internal Server Exception Example
  slug: openapi-internal-server-exception-example
- key_count: 0
  name: Openapi Key Algorithm Example
  slug: openapi-key-algorithm-example
- key_count: 0
  name: Openapi Key Arn Example
  slug: openapi-key-arn-example
- key_count: 0
  name: Openapi Key Arn Or Key Alias Type Example
  slug: openapi-key-arn-or-key-alias-type-example
- key_count: 4
  name: Openapi Key Attributes Example
  slug: openapi-key-attributes-example
- key_count: 0
  name: Openapi Key Check Value Algorithm Example
  slug: openapi-key-check-value-algorithm-example
- key_count: 0
  name: Openapi Key Check Value Example
  slug: openapi-key-check-value-example
- key_count: 0
  name: Openapi Key Class Example
  slug: openapi-key-class-example
- key_count: 13
  name: Openapi Key Example
  slug: openapi-key-example
- key_count: 0
  name: Openapi Key Material Example
  slug: openapi-key-material-example
- key_count: 0
  name: Openapi Key Material Type Example
  slug: openapi-key-material-type-example
- key_count: 9
  name: Openapi Key Modes Of Use Example
  slug: openapi-key-modes-of-use-example
- key_count: 0
  name: Openapi Key Origin Example
  slug: openapi-key-origin-example
- key_count: 0
  name: Openapi Key State Example
  slug: openapi-key-state-example
- key_count: 6
  name: Openapi Key Summary Example
  slug: openapi-key-summary-example
- key_count: 0
  name: Openapi Key Usage Example
  slug: openapi-key-usage-example
- key_count: 2
  name: Openapi List Aliases Input Example
  slug: openapi-list-aliases-input-example
- key_count: 2
  name: Openapi List Aliases Output Example
  slug: openapi-list-aliases-output-example
- key_count: 3
  name: Openapi List Keys Input Example
  slug: openapi-list-keys-input-example
- key_count: 2
  name: Openapi List Keys Output Example
  slug: openapi-list-keys-output-example
- key_count: 3
  name: Openapi List Tags For Resource Input Example
  slug: openapi-list-tags-for-resource-input-example
- key_count: 2
  name: Openapi List Tags For Resource Output Example
  slug: openapi-list-tags-for-resource-output-example
- key_count: 0
  name: Openapi Max Results Example
  slug: openapi-max-results-example
- key_count: 0
  name: Openapi Next Token Example
  slug: openapi-next-token-example
- key_count: 0
  name: Openapi Primitive Boolean Example
  slug: openapi-primitive-boolean-example
- key_count: 0
  name: Openapi Resource Arn Example
  slug: openapi-resource-arn-example
- key_count: 0
  name: Openapi Resource Not Found Exception Example
  slug: openapi-resource-not-found-exception-example
- key_count: 1
  name: Openapi Restore Key Input Example
  slug: openapi-restore-key-input-example
- key_count: 1
  name: Openapi Restore Key Output Example
  slug: openapi-restore-key-output-example
- key_count: 2
  name: Openapi Root Certificate Public Key Example
  slug: openapi-root-certificate-public-key-example
- key_count: 0
  name: Openapi Service Quota Exceeded Exception Example
  slug: openapi-service-quota-exceeded-exception-example
- key_count: 0
  name: Openapi Service Unavailable Exception Example
  slug: openapi-service-unavailable-exception-example
- key_count: 1
  name: Openapi Start Key Usage Input Example
  slug: openapi-start-key-usage-input-example
- key_count: 1
  name: Openapi Start Key Usage Output Example
  slug: openapi-start-key-usage-output-example
- key_count: 1
  name: Openapi Stop Key Usage Input Example
  slug: openapi-stop-key-usage-input-example
- key_count: 1
  name: Openapi Stop Key Usage Output Example
  slug: openapi-stop-key-usage-output-example
- key_count: 2
  name: Openapi Tag Example
  slug: openapi-tag-example
- key_count: 0
  name: Openapi Tag Key Example
  slug: openapi-tag-key-example
- key_count: 2
  name: Openapi Tag Resource Input Example
  slug: openapi-tag-resource-input-example
- key_count: 0
  name: Openapi Tag Resource Output Example
  slug: openapi-tag-resource-output-example
- key_count: 0
  name: Openapi Tag Value Example
  slug: openapi-tag-value-example
- key_count: 0
  name: Openapi Throttling Exception Example
  slug: openapi-throttling-exception-example
- key_count: 0
  name: Openapi Timestamp Example
  slug: openapi-timestamp-example
- key_count: 0
  name: Openapi Tr31 Wrapped Key Block Example
  slug: openapi-tr31-wrapped-key-block-example
- key_count: 0
  name: Openapi Tr34 Key Block Format Example
  slug: openapi-tr34-key-block-format-example
- key_count: 0
  name: Openapi Tr34 Wrapped Key Block Example
  slug: openapi-tr34-wrapped-key-block-example
- key_count: 3
  name: Openapi Trusted Certificate Public Key Example
  slug: openapi-trusted-certificate-public-key-example
- key_count: 2
  name: Openapi Untag Resource Input Example
  slug: openapi-untag-resource-input-example
- key_count: 0
  name: Openapi Untag Resource Output Example
  slug: openapi-untag-resource-output-example
- key_count: 2
  name: Openapi Update Alias Input Example
  slug: openapi-update-alias-input-example
- key_count: 1
  name: Openapi Update Alias Output Example
  slug: openapi-update-alias-output-example
- key_count: 0
  name: Openapi Validation Exception Example
  slug: openapi-validation-exception-example
- key_count: 3
  name: Openapi Wrapped Key Example
  slug: openapi-wrapped-key-example
- key_count: 0
  name: Openapi Wrapped Key Material Format Example
  slug: openapi-wrapped-key-material-format-example
finops:
- has_sources: true
  method: derived
  name: Amazon Payment Cryptography Finops
  primary_unit: 10,000 api calls
  service_category: ''
  slug: amazon-payment-cryptography-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-payment-cryptography.png
json_schemas:
- name: CreateKeyInput
  property_count: 7
  slug: amazon-payment-cryptography-create-key-input
- name: DeleteResourcePolicyInput
  property_count: 1
  slug: amazon-payment-cryptography-delete-resource-policy-input
- name: DeleteResourcePolicyOutput
  property_count: 0
  slug: amazon-payment-cryptography-delete-resource-policy-output
- name: DisableDefaultKeyReplicationRegionsInput
  property_count: 1
  slug: amazon-payment-cryptography-disable-default-key-replication-regions-input
- name: DisableDefaultKeyReplicationRegionsOutput
  property_count: 1
  slug: amazon-payment-cryptography-disable-default-key-replication-regions-output
- name: EnableDefaultKeyReplicationRegionsInput
  property_count: 1
  slug: amazon-payment-cryptography-enable-default-key-replication-regions-input
- name: EnableDefaultKeyReplicationRegionsOutput
  property_count: 1
  slug: amazon-payment-cryptography-enable-default-key-replication-regions-output
- name: EncryptDataInput
  property_count: 4
  slug: amazon-payment-cryptography-encrypt-data-input
- name: GenerateAuthRequestCryptogramInput
  property_count: 4
  slug: amazon-payment-cryptography-generate-auth-request-cryptogram-input
- name: GenerateMacEmvPinChangeInput
  property_count: 7
  slug: amazon-payment-cryptography-generate-mac-emv-pin-change-input
- name: GenerateMacEmvPinChangeOutput
  property_count: 9
  slug: amazon-payment-cryptography-generate-mac-emv-pin-change-output
- name: GeneratePinDataInput
  property_count: 7
  slug: amazon-payment-cryptography-generate-pin-data-input
- name: GeneratePinDataOutput
  property_count: 6
  slug: amazon-payment-cryptography-generate-pin-data-output
- name: GetDefaultKeyReplicationRegionsInput
  property_count: 0
  slug: amazon-payment-cryptography-get-default-key-replication-regions-input
- name: GetDefaultKeyReplicationRegionsOutput
  property_count: 1
  slug: amazon-payment-cryptography-get-default-key-replication-regions-output
- name: GetParametersForExportInput
  property_count: 3
  slug: amazon-payment-cryptography-get-parameters-for-export-input
- name: GetParametersForExportOutput
  property_count: 5
  slug: amazon-payment-cryptography-get-parameters-for-export-output
- name: GetParametersForImportInput
  property_count: 3
  slug: amazon-payment-cryptography-get-parameters-for-import-input
- name: GetParametersForImportOutput
  property_count: 5
  slug: amazon-payment-cryptography-get-parameters-for-import-output
- name: GetResourcePolicyInput
  property_count: 1
  slug: amazon-payment-cryptography-get-resource-policy-input
- name: GetResourcePolicyOutput
  property_count: 2
  slug: amazon-payment-cryptography-get-resource-policy-output
- name: ImportKeyInput
  property_count: 6
  slug: amazon-payment-cryptography-import-key-input
- name: PutResourcePolicyInput
  property_count: 2
  slug: amazon-payment-cryptography-put-resource-policy-input
- name: PutResourcePolicyOutput
  property_count: 2
  slug: amazon-payment-cryptography-put-resource-policy-output
- name: ReEncryptDataInput
  property_count: 7
  slug: amazon-payment-cryptography-re-encrypt-data-input
- name: TranslatePinDataInput
  property_count: 10
  slug: amazon-payment-cryptography-translate-pin-data-input
- name: TranslatePinDataOutput
  property_count: 3
  slug: amazon-payment-cryptography-translate-pin-data-output
- name: VerifyAuthRequestCryptogramInput
  property_count: 6
  slug: amazon-payment-cryptography-verify-auth-request-cryptogram-input
- name: VerifyPinDataInput
  property_count: 9
  slug: amazon-payment-cryptography-verify-pin-data-input
- name: VerifyPinDataOutput
  property_count: 4
  slug: amazon-payment-cryptography-verify-pin-data-output
- name: AccessDeniedException
  property_count: 0
  slug: openapi-access-denied-exception
- name: AliasName
  property_count: 0
  slug: openapi-alias-name
- name: Alias
  property_count: 2
  slug: openapi-alias
- name: Aliases
  property_count: 0
  slug: openapi-aliases
- name: Boolean
  property_count: 0
  slug: openapi-boolean
- name: CertificateType
  property_count: 0
  slug: openapi-certificate-type
- name: ConflictException
  property_count: 0
  slug: openapi-conflict-exception
- name: CreateAliasInput
  property_count: 2
  slug: openapi-create-alias-input
- name: CreateAliasOutput
  property_count: 1
  slug: openapi-create-alias-output
- name: CreateKeyInput
  property_count: 5
  slug: openapi-create-key-input
- name: CreateKeyOutput
  property_count: 1
  slug: openapi-create-key-output
- name: DeleteAliasInput
  property_count: 1
  slug: openapi-delete-alias-input
- name: DeleteAliasOutput
  property_count: 0
  slug: openapi-delete-alias-output
- name: DeleteKeyInputDeleteKeyInDaysInteger
  property_count: 0
  slug: openapi-delete-key-input-delete-key-in-days-integer
- name: DeleteKeyInput
  property_count: 2
  slug: openapi-delete-key-input
- name: DeleteKeyOutput
  property_count: 1
  slug: openapi-delete-key-output
- name: ExportKeyInput
  property_count: 2
  slug: openapi-export-key-input
- name: ExportKeyMaterial
  property_count: 2
  slug: openapi-export-key-material
- name: ExportKeyOutput
  property_count: 1
  slug: openapi-export-key-output
- name: ExportTokenId
  property_count: 0
  slug: openapi-export-token-id
- name: ExportTr31KeyBlock
  property_count: 1
  slug: openapi-export-tr31-key-block
- name: ExportTr34KeyBlock
  property_count: 5
  slug: openapi-export-tr34-key-block
- name: GetAliasInput
  property_count: 1
  slug: openapi-get-alias-input
- name: GetAliasOutput
  property_count: 1
  slug: openapi-get-alias-output
- name: GetKeyInput
  property_count: 1
  slug: openapi-get-key-input
- name: GetKeyOutput
  property_count: 1
  slug: openapi-get-key-output
- name: GetParametersForExportInput
  property_count: 2
  slug: openapi-get-parameters-for-export-input
- name: GetParametersForExportOutput
  property_count: 5
  slug: openapi-get-parameters-for-export-output
- name: GetParametersForImportInput
  property_count: 2
  slug: openapi-get-parameters-for-import-input
- name: GetParametersForImportOutput
  property_count: 5
  slug: openapi-get-parameters-for-import-output
- name: GetPublicKeyCertificateInput
  property_count: 1
  slug: openapi-get-public-key-certificate-input
- name: GetPublicKeyCertificateOutput
  property_count: 2
  slug: openapi-get-public-key-certificate-output
- name: HexLength16
  property_count: 0
  slug: openapi-hex-length16
- name: ImportKeyInput
  property_count: 4
  slug: openapi-import-key-input
- name: ImportKeyMaterial
  property_count: 4
  slug: openapi-import-key-material
- name: ImportKeyOutput
  property_count: 1
  slug: openapi-import-key-output
- name: ImportTokenId
  property_count: 0
  slug: openapi-import-token-id
- name: ImportTr31KeyBlock
  property_count: 2
  slug: openapi-import-tr31-key-block
- name: ImportTr34KeyBlock
  property_count: 6
  slug: openapi-import-tr34-key-block
- name: InternalServerException
  property_count: 0
  slug: openapi-internal-server-exception
- name: KeyAlgorithm
  property_count: 0
  slug: openapi-key-algorithm
- name: KeyArnOrKeyAliasType
  property_count: 0
  slug: openapi-key-arn-or-key-alias-type
- name: KeyArn
  property_count: 0
  slug: openapi-key-arn
- name: KeyAttributes
  property_count: 4
  slug: openapi-key-attributes
- name: KeyCheckValueAlgorithm
  property_count: 0
  slug: openapi-key-check-value-algorithm
- name: KeyCheckValue
  property_count: 0
  slug: openapi-key-check-value
- name: KeyClass
  property_count: 0
  slug: openapi-key-class
- name: KeyMaterial
  property_count: 0
  slug: openapi-key-material
- name: KeyMaterialType
  property_count: 0
  slug: openapi-key-material-type
- name: KeyModesOfUse
  property_count: 9
  slug: openapi-key-modes-of-use
- name: KeyOrigin
  property_count: 0
  slug: openapi-key-origin
- name: Key
  property_count: 13
  slug: openapi-key
- name: KeyState
  property_count: 0
  slug: openapi-key-state
- name: KeySummaryList
  property_count: 0
  slug: openapi-key-summary-list
- name: KeySummary
  property_count: 6
  slug: openapi-key-summary
- name: KeyUsage
  property_count: 0
  slug: openapi-key-usage
- name: ListAliasesInput
  property_count: 2
  slug: openapi-list-aliases-input
- name: ListAliasesOutput
  property_count: 2
  slug: openapi-list-aliases-output
- name: ListKeysInput
  property_count: 3
  slug: openapi-list-keys-input
- name: ListKeysOutput
  property_count: 2
  slug: openapi-list-keys-output
- name: ListTagsForResourceInput
  property_count: 3
  slug: openapi-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 2
  slug: openapi-list-tags-for-resource-output
- name: MaxResults
  property_count: 0
  slug: openapi-max-results
- name: NextToken
  property_count: 0
  slug: openapi-next-token
- name: PrimitiveBoolean
  property_count: 0
  slug: openapi-primitive-boolean
- name: ResourceArn
  property_count: 0
  slug: openapi-resource-arn
- name: ResourceNotFoundException
  property_count: 0
  slug: openapi-resource-not-found-exception
- name: RestoreKeyInput
  property_count: 1
  slug: openapi-restore-key-input
- name: RestoreKeyOutput
  property_count: 1
  slug: openapi-restore-key-output
- name: RootCertificatePublicKey
  property_count: 2
  slug: openapi-root-certificate-public-key
- name: ServiceQuotaExceededException
  property_count: 0
  slug: openapi-service-quota-exceeded-exception
- name: ServiceUnavailableException
  property_count: 0
  slug: openapi-service-unavailable-exception
- name: StartKeyUsageInput
  property_count: 1
  slug: openapi-start-key-usage-input
- name: StartKeyUsageOutput
  property_count: 1
  slug: openapi-start-key-usage-output
- name: StopKeyUsageInput
  property_count: 1
  slug: openapi-stop-key-usage-input
- name: StopKeyUsageOutput
  property_count: 1
  slug: openapi-stop-key-usage-output
- name: TagKey
  property_count: 0
  slug: openapi-tag-key
- name: TagKeys
  property_count: 0
  slug: openapi-tag-keys
- name: TagResourceInput
  property_count: 2
  slug: openapi-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: openapi-tag-resource-output
- name: Tag
  property_count: 2
  slug: openapi-tag
- name: TagValue
  property_count: 0
  slug: openapi-tag-value
- name: Tags
  property_count: 0
  slug: openapi-tags
- name: ThrottlingException
  property_count: 0
  slug: openapi-throttling-exception
- name: Timestamp
  property_count: 0
  slug: openapi-timestamp
- name: Tr31WrappedKeyBlock
  property_count: 0
  slug: openapi-tr31-wrapped-key-block
- name: Tr34KeyBlockFormat
  property_count: 0
  slug: openapi-tr34-key-block-format
- name: Tr34WrappedKeyBlock
  property_count: 0
  slug: openapi-tr34-wrapped-key-block
- name: TrustedCertificatePublicKey
  property_count: 3
  slug: openapi-trusted-certificate-public-key
- name: UntagResourceInput
  property_count: 2
  slug: openapi-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: openapi-untag-resource-output
- name: UpdateAliasInput
  property_count: 2
  slug: openapi-update-alias-input
- name: UpdateAliasOutput
  property_count: 1
  slug: openapi-update-alias-output
- name: ValidationException
  property_count: 0
  slug: openapi-validation-exception
- name: WrappedKeyMaterialFormat
  property_count: 0
  slug: openapi-wrapped-key-material-format
- name: WrappedKey
  property_count: 3
  slug: openapi-wrapped-key
json_structures:
- name: Openapi Access Denied Exception Structure
  property_count: 0
  slug: openapi-access-denied-exception-structure
- name: Openapi Alias Name Structure
  property_count: 0
  slug: openapi-alias-name-structure
- name: Openapi Alias Structure
  property_count: 2
  slug: openapi-alias-structure
- name: Openapi Aliases Structure
  property_count: 0
  slug: openapi-aliases-structure
- name: Openapi Boolean Structure
  property_count: 0
  slug: openapi-boolean-structure
- name: Openapi Certificate Type Structure
  property_count: 0
  slug: openapi-certificate-type-structure
- name: Openapi Conflict Exception Structure
  property_count: 0
  slug: openapi-conflict-exception-structure
- name: Openapi Create Alias Input Structure
  property_count: 2
  slug: openapi-create-alias-input-structure
- name: Openapi Create Alias Output Structure
  property_count: 1
  slug: openapi-create-alias-output-structure
- name: Openapi Create Key Input Structure
  property_count: 5
  slug: openapi-create-key-input-structure
- name: Openapi Create Key Output Structure
  property_count: 1
  slug: openapi-create-key-output-structure
- name: Openapi Delete Alias Input Structure
  property_count: 1
  slug: openapi-delete-alias-input-structure
- name: Openapi Delete Alias Output Structure
  property_count: 0
  slug: openapi-delete-alias-output-structure
- name: Openapi Delete Key Input Delete Key In Days Integer Structure
  property_count: 0
  slug: openapi-delete-key-input-delete-key-in-days-integer-structure
- name: Openapi Delete Key Input Structure
  property_count: 2
  slug: openapi-delete-key-input-structure
- name: Openapi Delete Key Output Structure
  property_count: 1
  slug: openapi-delete-key-output-structure
- name: Openapi Export Key Input Structure
  property_count: 2
  slug: openapi-export-key-input-structure
- name: Openapi Export Key Material Structure
  property_count: 2
  slug: openapi-export-key-material-structure
- name: Openapi Export Key Output Structure
  property_count: 1
  slug: openapi-export-key-output-structure
- name: Openapi Export Token Id Structure
  property_count: 0
  slug: openapi-export-token-id-structure
- name: Openapi Export Tr31 Key Block Structure
  property_count: 1
  slug: openapi-export-tr31-key-block-structure
- name: Openapi Export Tr34 Key Block Structure
  property_count: 5
  slug: openapi-export-tr34-key-block-structure
- name: Openapi Get Alias Input Structure
  property_count: 1
  slug: openapi-get-alias-input-structure
- name: Openapi Get Alias Output Structure
  property_count: 1
  slug: openapi-get-alias-output-structure
- name: Openapi Get Key Input Structure
  property_count: 1
  slug: openapi-get-key-input-structure
- name: Openapi Get Key Output Structure
  property_count: 1
  slug: openapi-get-key-output-structure
- name: Openapi Get Parameters For Export Input Structure
  property_count: 2
  slug: openapi-get-parameters-for-export-input-structure
- name: Openapi Get Parameters For Export Output Structure
  property_count: 5
  slug: openapi-get-parameters-for-export-output-structure
- name: Openapi Get Parameters For Import Input Structure
  property_count: 2
  slug: openapi-get-parameters-for-import-input-structure
- name: Openapi Get Parameters For Import Output Structure
  property_count: 5
  slug: openapi-get-parameters-for-import-output-structure
- name: Openapi Get Public Key Certificate Input Structure
  property_count: 1
  slug: openapi-get-public-key-certificate-input-structure
- name: Openapi Get Public Key Certificate Output Structure
  property_count: 2
  slug: openapi-get-public-key-certificate-output-structure
- name: Openapi Hex Length16 Structure
  property_count: 0
  slug: openapi-hex-length16-structure
- name: Openapi Import Key Input Structure
  property_count: 4
  slug: openapi-import-key-input-structure
- name: Openapi Import Key Material Structure
  property_count: 4
  slug: openapi-import-key-material-structure
- name: Openapi Import Key Output Structure
  property_count: 1
  slug: openapi-import-key-output-structure
- name: Openapi Import Token Id Structure
  property_count: 0
  slug: openapi-import-token-id-structure
- name: Openapi Import Tr31 Key Block Structure
  property_count: 2
  slug: openapi-import-tr31-key-block-structure
- name: Openapi Import Tr34 Key Block Structure
  property_count: 6
  slug: openapi-import-tr34-key-block-structure
- name: Openapi Internal Server Exception Structure
  property_count: 0
  slug: openapi-internal-server-exception-structure
- name: Openapi Key Algorithm Structure
  property_count: 0
  slug: openapi-key-algorithm-structure
- name: Openapi Key Arn Or Key Alias Type Structure
  property_count: 0
  slug: openapi-key-arn-or-key-alias-type-structure
- name: Openapi Key Arn Structure
  property_count: 0
  slug: openapi-key-arn-structure
- name: Openapi Key Attributes Structure
  property_count: 4
  slug: openapi-key-attributes-structure
- name: Openapi Key Check Value Algorithm Structure
  property_count: 0
  slug: openapi-key-check-value-algorithm-structure
- name: Openapi Key Check Value Structure
  property_count: 0
  slug: openapi-key-check-value-structure
- name: Openapi Key Class Structure
  property_count: 0
  slug: openapi-key-class-structure
- name: Openapi Key Material Structure
  property_count: 0
  slug: openapi-key-material-structure
- name: Openapi Key Material Type Structure
  property_count: 0
  slug: openapi-key-material-type-structure
- name: Openapi Key Modes Of Use Structure
  property_count: 9
  slug: openapi-key-modes-of-use-structure
- name: Openapi Key Origin Structure
  property_count: 0
  slug: openapi-key-origin-structure
- name: Openapi Key State Structure
  property_count: 0
  slug: openapi-key-state-structure
- name: Openapi Key Structure
  property_count: 13
  slug: openapi-key-structure
- name: Openapi Key Summary List Structure
  property_count: 0
  slug: openapi-key-summary-list-structure
- name: Openapi Key Summary Structure
  property_count: 6
  slug: openapi-key-summary-structure
- name: Openapi Key Usage Structure
  property_count: 0
  slug: openapi-key-usage-structure
- name: Openapi List Aliases Input Structure
  property_count: 2
  slug: openapi-list-aliases-input-structure
- name: Openapi List Aliases Output Structure
  property_count: 2
  slug: openapi-list-aliases-output-structure
- name: Openapi List Keys Input Structure
  property_count: 3
  slug: openapi-list-keys-input-structure
- name: Openapi List Keys Output Structure
  property_count: 2
  slug: openapi-list-keys-output-structure
- name: Openapi List Tags For Resource Input Structure
  property_count: 3
  slug: openapi-list-tags-for-resource-input-structure
- name: Openapi List Tags For Resource Output Structure
  property_count: 2
  slug: openapi-list-tags-for-resource-output-structure
- name: Openapi Max Results Structure
  property_count: 0
  slug: openapi-max-results-structure
- name: Openapi Next Token Structure
  property_count: 0
  slug: openapi-next-token-structure
- name: Openapi Primitive Boolean Structure
  property_count: 0
  slug: openapi-primitive-boolean-structure
- name: Openapi Resource Arn Structure
  property_count: 0
  slug: openapi-resource-arn-structure
- name: Openapi Resource Not Found Exception Structure
  property_count: 0
  slug: openapi-resource-not-found-exception-structure
- name: Openapi Restore Key Input Structure
  property_count: 1
  slug: openapi-restore-key-input-structure
- name: Openapi Restore Key Output Structure
  property_count: 1
  slug: openapi-restore-key-output-structure
- name: Openapi Root Certificate Public Key Structure
  property_count: 2
  slug: openapi-root-certificate-public-key-structure
- name: Openapi Service Quota Exceeded Exception Structure
  property_count: 0
  slug: openapi-service-quota-exceeded-exception-structure
- name: Openapi Service Unavailable Exception Structure
  property_count: 0
  slug: openapi-service-unavailable-exception-structure
- name: Openapi Start Key Usage Input Structure
  property_count: 1
  slug: openapi-start-key-usage-input-structure
- name: Openapi Start Key Usage Output Structure
  property_count: 1
  slug: openapi-start-key-usage-output-structure
- name: Openapi Stop Key Usage Input Structure
  property_count: 1
  slug: openapi-stop-key-usage-input-structure
- name: Openapi Stop Key Usage Output Structure
  property_count: 1
  slug: openapi-stop-key-usage-output-structure
- name: Openapi Tag Key Structure
  property_count: 0
  slug: openapi-tag-key-structure
- name: Openapi Tag Keys Structure
  property_count: 0
  slug: openapi-tag-keys-structure
- name: Openapi Tag Resource Input Structure
  property_count: 2
  slug: openapi-tag-resource-input-structure
- name: Openapi Tag Resource Output Structure
  property_count: 0
  slug: openapi-tag-resource-output-structure
- name: Openapi Tag Structure
  property_count: 2
  slug: openapi-tag-structure
- name: Openapi Tag Value Structure
  property_count: 0
  slug: openapi-tag-value-structure
- name: Openapi Tags Structure
  property_count: 0
  slug: openapi-tags-structure
- name: Openapi Throttling Exception Structure
  property_count: 0
  slug: openapi-throttling-exception-structure
- name: Openapi Timestamp Structure
  property_count: 0
  slug: openapi-timestamp-structure
- name: Openapi Tr31 Wrapped Key Block Structure
  property_count: 0
  slug: openapi-tr31-wrapped-key-block-structure
- name: Openapi Tr34 Key Block Format Structure
  property_count: 0
  slug: openapi-tr34-key-block-format-structure
- name: Openapi Tr34 Wrapped Key Block Structure
  property_count: 0
  slug: openapi-tr34-wrapped-key-block-structure
- name: Openapi Trusted Certificate Public Key Structure
  property_count: 3
  slug: openapi-trusted-certificate-public-key-structure
- name: Openapi Untag Resource Input Structure
  property_count: 2
  slug: openapi-untag-resource-input-structure
- name: Openapi Untag Resource Output Structure
  property_count: 0
  slug: openapi-untag-resource-output-structure
- name: Openapi Update Alias Input Structure
  property_count: 2
  slug: openapi-update-alias-input-structure
- name: Openapi Update Alias Output Structure
  property_count: 1
  slug: openapi-update-alias-output-structure
- name: Openapi Validation Exception Structure
  property_count: 0
  slug: openapi-validation-exception-structure
- name: Openapi Wrapped Key Material Format Structure
  property_count: 0
  slug: openapi-wrapped-key-material-format-structure
- name: Openapi Wrapped Key Structure
  property_count: 3
  slug: openapi-wrapped-key-structure
jsonld:
- class_count: 120
  name: Amazon Payment Cryptography Context
  property_count: 167
  slug: amazon-payment-cryptography-context
- class_count: 71
  name: Amazon Payment Cryptography Openapi Context
  property_count: 66
  slug: amazon-payment-cryptography-openapi-context
layout: provider
modified: '2026-05-19'
name: Amazon Payment Cryptography
nav: Providers
network: true
overview: 'Amazon Payment Cryptography is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Payment Cryptography Control Plane API, Payment Cryptography Default Key Replication Region API, Payment Cryptography Operations API, and 2 more. Tagged areas include Amazon Web Services, Cryptography, Financial Services, Payment Processing, and PCI.


  The Amazon Payment Cryptography catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Payment Cryptography''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, developer console, and 47 more developer resources.'
plans:
- name: Amazon Payment Cryptography Plans Pricing
  plan_count: 3
  slug: amazon-payment-cryptography-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Amazon Payment Cryptography Rate Limits
  slug: amazon-payment-cryptography-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Payment Cryptography — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-payment-cryptography-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Payment Cryptography API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-payment-cryptography-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon Payment Cryptography API Rules
  rule_count: 25
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 14
  slug: amazon-payment-cryptography-spectral-rules
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.53
  coverage:
    artifact_dirs: 43
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 63.4
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 73.5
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-payment-cryptography/amazon-payment-cryptography-2026-06-20T171758.png
security:
- kind: authentication
  name: Amazon Payment Cryptography Authentication
  slug: amazon-payment-cryptography-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Payment Cryptography Domain Security
  slug: amazon-payment-cryptography-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Payment Cryptography Vulnerability Disclosure
  slug: amazon-payment-cryptography-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Payment Cryptography Trust Center
  slug: amazon-payment-cryptography-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: import-export-keys
  slug: amazon-payment-cryptography-import-export-keys
  url: https://artifacts.apis.io/amazon-payment-cryptography/skills/amazon-payment-cryptography-import-export-keys.md
- name: manage-key-lifecycle
  slug: amazon-payment-cryptography-manage-key-lifecycle
  url: https://artifacts.apis.io/amazon-payment-cryptography/skills/amazon-payment-cryptography-manage-key-lifecycle.md
- name: pin-and-card-verification
  slug: amazon-payment-cryptography-pin-and-card-verification
  url: https://artifacts.apis.io/amazon-payment-cryptography/skills/amazon-payment-cryptography-pin-and-card-verification.md
slug: amazon-payment-cryptography
tags:
- Amazon Web Services
- Cryptography
- Financial Services
- Payment Processing
- PCI
website: https://aws.amazon.com/payment-cryptography/
---
