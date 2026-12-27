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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 16
  name: Google Cloud Storage Agentic Access
  operation_count: 78
  slug: gcp-cloud-storage-agentic-access
  summary_line: 78 operations · 49 acting · 16 human-in-the-loop
api_count: 13
apis:
- description: Amazon S3-compatible XML API for Google Cloud Storage.
  name: Google Cloud Storage XML API
  slug: google-cloud-storage-xml-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The AnywhereCaches API from Google Cloud Storage — 4 operation(s) for anywherecaches.
  name: Google Cloud Storage Anywhere Caches API
  phrasing_intents:
  - id: storage.anywhereCaches.insert
    intent: Create an Anywhere Cache instance
    question: How do I add an Anywhere Cache to a bucket?
  - id: storage.anywhereCaches.list
    intent: List Anywhere Cache instances
    question: Which Anywhere Cache instances exist in my bucket?
  - id: storage.anywhereCaches.update
    intent: Update an Anywhere Cache instance
    question: Can I change the TTL of an existing Anywhere Cache?
  - id: storage.anywhereCaches.get
    intent: Get an Anywhere Cache instance
    question: What state is a particular Anywhere Cache in?
  - id: storage.anywhereCaches.resume
    intent: Resume a disabled Anywhere Cache
    question: How do I turn a disabled Anywhere Cache back on?
  - id: storage.anywhereCaches.disable
    intent: Disable an Anywhere Cache
    question: How do I disable an Anywhere Cache so it stops serving?
  phrasing_ops: 6
  slug: gcp-cloud-storage-anywherecaches-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud Storage — 4 operation(s) for folders.
  name: Google Cloud Storage Folders API
  phrasing_intents:
  - id: storage.folders.delete
    intent: Delete a folder
    question: How do I permanently delete a folder from a hierarchical namespace bucket?
  - id: storage.folders.get
    intent: Get a hierarchical folder
    question: How do I read the metadata of a folder in a hierarchical namespace bucket?
  - id: storage.folders.deleteRecursive
    intent: Delete a folder recursively
    question: How do I delete a folder and all its contents recursively?
  - id: storage.folders.insert
    intent: Create a folder
    question: How do I create a folder in a hierarchical namespace bucket?
  - id: storage.folders.list
    intent: List folders in a hierarchical namespace bucket
    question: Which folders exist in my hierarchical namespace bucket?
  - id: storage.folders.rename
    intent: Rename a folder
    question: How do I rename a folder in a hierarchical namespace bucket?
  phrasing_ops: 6
  slug: gcp-cloud-storage-folders-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The ManagedFolders API from Google Cloud Storage — 4 operation(s) for managedfolders.
  name: Google Cloud Storage Managed Folders API
  phrasing_intents:
  - id: storage.managedFolders.delete
    intent: Delete a managed folder
    question: How do I permanently delete a managed folder?
  - id: storage.managedFolders.get
    intent: Get a managed folder's metadata
    question: How do I read the metadata of a managed folder?
  - id: storage.managedFolders.update
    intent: Update a managed folder's metadata
    question: How do I change the metadata of a managed folder?
  - id: storage.managedFolders.getIamPolicy
    intent: Get the IAM policy of a managed folder
    question: Who has access to a managed folder?
  - id: storage.managedFolders.setIamPolicy
    intent: Set the IAM policy of a managed folder
    question: How do I change who has access to a managed folder?
  - id: storage.managedFolders.insert
    intent: Create a managed folder
    question: How do I create a managed folder to group objects?
  - id: storage.managedFolders.list
    intent: List managed folders in a bucket
    question: Which managed folders exist in my bucket?
  - id: storage.managedFolders.testIamPermissions
    intent: Test permissions on a managed folder
    question: Does my account have a given permission on a managed folder?
  phrasing_ops: 8
  slug: gcp-cloud-storage-managedfolders-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The Notifications API from Google Cloud Storage — 2 operation(s) for notifications.
  name: Google Cloud Storage Notifications API
  phrasing_intents:
  - id: storage.notifications.delete
    intent: Delete a bucket notification configuration
    question: How do I stop Cloud Storage from sending notifications to a topic?
  - id: storage.notifications.get
    intent: Get a bucket notification configuration
    question: How do I view the details of one notification subscription on a bucket?
  - id: storage.notifications.insert
    intent: Create a bucket notification subscription
    question: How do I get Cloud Storage to publish object change events to a Pub/Sub topic?
  - id: storage.notifications.list
    intent: List a bucket's notification configurations
    question: Which notification subscriptions exist for a bucket?
  phrasing_ops: 4
  slug: gcp-cloud-storage-notifications-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Cloud Storage — 4 operation(s) for operations.
  name: Google Cloud Storage Operations API
  phrasing_intents:
  - id: storage.buckets.operations.cancel
    intent: Cancel a long-running bucket operation
    question: How do I stop a long-running operation on a bucket?
  - id: storage.buckets.operations.get
    intent: Check the status of a bucket operation
    question: Has my long-running bucket operation finished?
  - id: storage.buckets.operations.advanceRelocateBucket
    intent: Advance a bucket relocation operation
    question: How do I move a bucket to a new location?
  - id: storage.buckets.operations.list
    intent: List long-running operations on a bucket
    question: Which long-running operations are running on my bucket?
  phrasing_ops: 4
  slug: gcp-cloud-storage-operations-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The RapidCaches API from Google Cloud Storage — 3 operation(s) for rapidcaches.
  name: Google Cloud Storage Rapid Caches API
  phrasing_intents:
  - id: storage.rapidCaches.insert
    intent: Create a Rapid Cache instance
    question: How do I create a Rapid Cache to speed up reads of my bucket?
  - id: storage.rapidCaches.list
    intent: List Rapid Cache instances in a bucket
    question: Which Rapid Cache instances exist in my Cloud Storage bucket?
  - id: storage.rapidCaches.update
    intent: Update a Rapid Cache instance
    question: Can I change the TTL of an existing Rapid Cache?
  - id: storage.rapidCaches.get
    intent: Get a Rapid Cache instance
    question: What is the state and TTL of one Rapid Cache instance?
  - id: storage.rapidCaches.disable
    intent: Disable a Rapid Cache instance
    question: How do I turn off a Rapid Cache I no longer need?
  phrasing_ops: 5
  slug: gcp-cloud-storage-rapidcaches-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: Operations for managing bucket-level access control lists
  name: Google Cloud Storage Bucket Access Controls API
  phrasing_intents:
  - id: storage.bucketAccessControls.delete
    intent: Remove a bucket ACL entry
    question: How do I revoke a user's access to a bucket by deleting their ACL entry?
  - id: storage.bucketAccessControls.get
    intent: Get a bucket ACL entry
    question: What role does a given entity have on my bucket's ACL?
  - id: storage.bucketAccessControls.patch
    intent: Change a bucket ACL entry's role
    question: Can I change just the role of an existing bucket ACL entry without replacing it?
  - id: storage.bucketAccessControls.update
    intent: Replace a bucket ACL entry
    question: How do I change the role of an existing ACL entry on a bucket?
  - id: storage.bucketAccessControls.insert
    intent: Add an ACL entry to a bucket
    question: How do I grant a user or group access to a bucket?
  - id: storage.bucketAccessControls.list
    intent: List a bucket's ACL entries
    question: Who has access to my bucket and what roles do they hold?
  phrasing_ops: 6
  slug: gcp-cloud-storage-bucketaccesscontrols-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: Operations for managing Cloud Storage buckets
  name: Google Cloud Storage Buckets API
  phrasing_intents:
  - id: storage.buckets.delete
    intent: Delete an empty bucket
    question: How do I permanently delete a bucket that has no objects in it?
  - id: storage.buckets.get
    intent: Get a bucket's metadata
    question: How do I see the location, storage class and ACLs of a bucket?
  - id: storage.buckets.patch
    intent: Partially update a bucket's metadata
    question: Can I change just a bucket's labels without resending all its metadata?
  - id: storage.buckets.update
    intent: Replace a bucket's metadata
    question: How do I change a bucket's location or storage class?
  - id: storage.buckets.restore
    intent: Restore a soft-deleted bucket
    question: How do I bring back a bucket I soft-deleted?
  - id: storage.buckets.relocate
    intent: Relocate a bucket to a new location
    question: How do I move a bucket to a different region?
  - id: storage.buckets.getIamPolicy
    intent: Get a bucket's IAM policy
    question: What roles and members are granted on a bucket?
  - id: storage.buckets.setIamPolicy
    intent: Replace a bucket's IAM policy
    question: How do I grant a service account read access to a bucket?
  phrasing_ops: 13
  slug: gcp-cloud-storage-buckets-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: Operations for managing default object access controls on buckets
  name: Google Cloud Storage Default Object Access Controls API
  phrasing_intents:
  - id: storage.defaultObjectAccessControls.delete
    intent: Remove a bucket's default object ACL entry
    question: How do I remove a default object ACL entry from a bucket?
  - id: storage.defaultObjectAccessControls.get
    intent: Get a bucket's default object ACL entry
    question: What role does a given entity have on a bucket's default object ACL?
  - id: storage.defaultObjectAccessControls.patch
    intent: Change a bucket's default object ACL entry
    question: Can I change just the role on a default object ACL entry without replacing it?
  - id: storage.defaultObjectAccessControls.update
    intent: Replace a bucket's default object ACL entry
    question: How do I overwrite a default object ACL entry on a bucket?
  - id: storage.defaultObjectAccessControls.insert
    intent: Add a default object ACL entry to a bucket
    question: How do I give a new entity default access to objects in a bucket?
  - id: storage.defaultObjectAccessControls.list
    intent: List a bucket's default object ACL entries
    question: Which entities have default object access on a bucket?
  phrasing_ops: 6
  slug: gcp-cloud-storage-defaultobjectaccesscontrols-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: Operations for managing object-level access control lists
  name: Google Cloud Storage Object Access Controls API
  phrasing_intents:
  - id: storage.objectAccessControls.delete
    intent: Remove an object's ACL entry
    question: How do I revoke a user's access to an object?
  - id: storage.objectAccessControls.get
    intent: Get an object's ACL entry
    question: Who has access to a specific object in my bucket?
  - id: storage.objectAccessControls.patch
    intent: Change an object's ACL entry
    question: Can I change just the role on an object's ACL entry?
  - id: storage.objectAccessControls.update
    intent: Replace an object's ACL entry
    question: How do I change the permission on an object for a user?
  - id: storage.objectAccessControls.insert
    intent: Add an ACL entry to an object
    question: How do I give a user access to an object?
  - id: storage.objectAccessControls.list
    intent: List an object's ACL entries
    question: Which users or groups have access to an object?
  phrasing_ops: 6
  slug: gcp-cloud-storage-objectaccesscontrols-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: Operations for managing objects within Cloud Storage buckets
  name: Google Cloud Storage Objects API
  phrasing_intents:
  - id: storage.objects.compose
    intent: Concatenate objects into one
    question: How do I combine several small files into one large object?
  - id: storage.objects.copy
    intent: Copy one object to another bucket
    question: How do I copy a file to a different Cloud Storage bucket?
  - id: storage.objects.delete
    intent: Delete an object
    question: How do I permanently delete an object from a bucket?
  - id: storage.objects.get
    intent: Get an object's metadata
    question: What metadata is stored on a Cloud Storage object?
  - id: storage.objects.patch
    intent: Patch an object's metadata
    question: How do I change just the cache-control on an object without replacing it?
  - id: storage.objects.update
    intent: Update an object's metadata with PUT
    question: How do I update the metadata on an existing Cloud Storage object using a full update?
  - id: storage.objects.getIamPolicy
    intent: Get an object's IAM policy
    question: Who has what permissions on a Cloud Storage object?
  - id: storage.objects.setIamPolicy
    intent: Update an object's IAM policy
    question: How do I change who can read or write a Cloud Storage object?
  phrasing_ops: 16
  slug: gcp-cloud-storage-objects-api
- baseURL: https://storage.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Storage, for projects.
  name: Google Cloud Storage Projects API
  phrasing_intents:
  - id: storage.projects.hmacKeys.create
    intent: Create an HMAC key for a service account
    question: How do I generate a new HMAC key for a service account?
  - id: storage.projects.hmacKeys.list
    intent: List HMAC keys in a project
    question: Which HMAC keys exist for a service account in my project?
  - id: storage.projects.hmacKeys.delete
    intent: Delete an HMAC key
    question: How do I revoke an HMAC key I no longer use?
  - id: storage.projects.hmacKeys.get
    intent: Get HMAC key metadata
    question: What state is a particular HMAC key in?
  - id: storage.projects.hmacKeys.update
    intent: Activate or deactivate an HMAC key
    question: How do I deactivate an HMAC key that leaked?
  - id: storage.projects.serviceAccount.get
    intent: Get the project's Cloud Storage service account
    question: Which email address does Cloud Storage use for this project?
  - id: storagebatchoperations.projects.locations.list
    intent: List supported Cloud Storage locations
    question: Which regions and zones can I use for Cloud Storage operations?
  - id: storagebatchoperations.projects.locations.get
    intent: Get a Cloud Storage location
    question: What is the display name of a particular Cloud Storage location?
  phrasing_ops: 19
  slug: gcp-cloud-storage-projects-api
artifact_total: 112
collections:
- collection_type: postman
  name: Google Cloud Storage JSON BucketAccessControls API
  slug: postman-gcp-cloud-storage-bucketaccesscontrols-api
- collection_type: postman
  name: Google Cloud Storage JSON BucketAccessControls Buckets API
  slug: postman-gcp-cloud-storage-buckets-api
- collection_type: postman
  name: Google Cloud Storage JSON BucketAccessControls DefaultObjectAccessControls API
  slug: postman-gcp-cloud-storage-defaultobjectaccesscontrols-api
- collection_type: postman
  name: Google Cloud Storage JSON BucketAccessControls ObjectAccessControls API
  slug: postman-gcp-cloud-storage-objectaccesscontrols-api
- collection_type: postman
  name: Google Cloud Storage JSON BucketAccessControls Objects API
  slug: postman-gcp-cloud-storage-objects-api
- collection_type: open
  name: Google Cloud Storage JSON BucketAccessControls API
  slug: open-gcp-cloud-storage-bucketaccesscontrols-api
- collection_type: open
  name: Google Cloud Storage JSON BucketAccessControls Buckets API
  slug: open-gcp-cloud-storage-buckets-api
- collection_type: open
  name: Google Cloud Storage JSON BucketAccessControls DefaultObjectAccessControls API
  slug: open-gcp-cloud-storage-defaultobjectaccesscontrols-api
- collection_type: open
  name: Google Cloud Storage JSON API
  slug: open-gcp-cloud-storage-json-api
- collection_type: open
  name: Google Cloud Storage JSON BucketAccessControls ObjectAccessControls API
  slug: open-gcp-cloud-storage-objectaccesscontrols-api
- collection_type: open
  name: Google Cloud Storage JSON BucketAccessControls Objects API
  slug: open-gcp-cloud-storage-objects-api
common:
- group: other
  href: https://artifacts.apis.io/gcp-cloud-storage/overlays/gcp-cloud-storage-anywherecaches-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gcp-cloud-storage-anywherecaches-api-phrasing-overlay.yaml
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/rules/gcp-cloud-storage-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gcp-cloud-storage-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/rules/gcp-cloud-storage-rules.yml
  title: ''
  type: Spectral
  url: rules/gcp-cloud-storage-rules.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/rules/gcp-cloud-storage-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gcp-cloud-storage-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/vocabulary/gcp-cloud-storage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gcp-cloud-storage-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gcp-cloud-storage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/data-model/gcp-cloud-storage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gcp-cloud-storage-data-model.yml
- group: build
  href: https://artifacts.apis.io/gcp-cloud-storage/cli/gcp-cloud-storage-cli.yml
  title: ''
  type: CLI
  url: cli/gcp-cloud-storage-cli.yml
- group: operate
  href: https://artifacts.apis.io/gcp-cloud-storage/changelog/gcp-cloud-storage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gcp-cloud-storage-changelog.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/conventions/gcp-cloud-storage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gcp-cloud-storage-conventions.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/conventions/gcp-cloud-storage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gcp-cloud-storage-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/lifecycle/gcp-cloud-storage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gcp-cloud-storage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/errors/gcp-cloud-storage-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gcp-cloud-storage-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/errors/gcp-cloud-storage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gcp-cloud-storage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/conformance/gcp-cloud-storage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gcp-cloud-storage-conformance.yml
- group: other
  href: https://artifacts.apis.io/gcp-cloud-storage/grpc/gcp-cloud-storage-storage-v2.proto
  title: ''
  type: Protobuf
  url: grpc/gcp-cloud-storage-storage-v2.proto
- group: agent
  href: https://artifacts.apis.io/gcp-cloud-storage/llms/gcp-cloud-storage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gcp-cloud-storage-llms.txt
- group: auth
  href: https://artifacts.apis.io/gcp-cloud-storage/well-known/gcp-cloud-storage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gcp-cloud-storage-security.txt
- group: agent
  href: https://artifacts.apis.io/gcp-cloud-storage/well-known/gcp-cloud-storage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gcp-cloud-storage-well-known.yml
- group: other
  href: https://artifacts.apis.io/gcp-cloud-storage/hosts/gcp-cloud-storage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gcp-cloud-storage-hosts.yml
- group: build
  href: https://artifacts.apis.io/gcp-cloud-storage/integrations/gcp-cloud-storage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gcp-cloud-storage-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/gcp-cloud-storage/packages/gcp-cloud-storage-packages.yml
  title: ''
  type: Packages
  url: packages/gcp-cloud-storage-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1862456855:1793821621877504
- group: agent
  href: https://artifacts.apis.io/gcp-cloud-storage/mcp/gcp-cloud-storage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gcp-cloud-storage-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/gcp-cloud-storage/finops/gcp-cloud-storage-finops.yml
  title: ''
  type: FinOps
  url: finops/gcp-cloud-storage-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/storage/pricing
- group: operate
  href: https://artifacts.apis.io/gcp-cloud-storage/rate-limits/gcp-cloud-storage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gcp-cloud-storage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gcp-cloud-storage/plans/gcp-cloud-storage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gcp-cloud-storage-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/gcp-cloud-storage/capabilities/gcp-cloud-storage-capability-edges.yml
  title: Google Cloud Storage Business Capability Map
  type: X-CapabilityMap
  url: capabilities/gcp-cloud-storage-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-storage/overview
- group: agent
  href: https://artifacts.apis.io/gcp-cloud-storage/agentic-access/gcp-cloud-storage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gcp-cloud-storage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gcp-cloud-storage/security/gcp-cloud-storage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gcp-cloud-storage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gcp-cloud-storage/security/gcp-cloud-storage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gcp-cloud-storage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gcp-cloud-storage/authentication/gcp-cloud-storage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gcp-cloud-storage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gcp-cloud-storage/scopes/gcp-cloud-storage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gcp-cloud-storage-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/storage/docs/quickstarts
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/storage/docs/reference/libraries
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/storage
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/storage-data-transfer
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/storage/docs/release-notes
- group: other
  title: ''
  type: BestPractices
  url: https://cloud.google.com/storage/docs/best-practices
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/security/compliance
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/storage/docs/apis
- group: build
  title: ''
  type: CLI
  url: https://cloud.google.com/storage/docs/discover-object-storage-gsutil
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/rules/gcp-cloud-storage-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/gcp-cloud-storage-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gcp-cloud-storage/vocabulary/gcp-cloud-storage-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/gcp-cloud-storage-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/storage
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/storage/docs
- group: commercial
  href: https://artifacts.apis.io/gcp-cloud-storage/terms/gcp-cloud-storage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gcp-cloud-storage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gcp-cloud-storage/compliance/gcp-cloud-storage-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gcp-cloud-storage-compliance.yml
- group: other
  href: https://artifacts.apis.io/gcp-cloud-storage/eligibility/gcp-cloud-storage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gcp-cloud-storage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gcp-cloud-storage/ai-preferences/gcp-cloud-storage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gcp-cloud-storage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gcp-cloud-storage/data-license/gcp-cloud-storage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gcp-cloud-storage-data-license.yml
created: '2024-01-01'
description: Object storage service offering high durability, availability, and scalability for storing and accessing data on Google Cloud Platform.
examples:
- key_count: 11
  name: Google Cloud Storage Json Bucket Access Control Example
  slug: gcp-cloud-storage-json-bucket-access-control-example
- key_count: 30
  name: Google Cloud Storage Json Bucket Example
  slug: gcp-cloud-storage-json-bucket-example
- key_count: 3
  name: Google Cloud Storage Json Bucket List Example
  slug: gcp-cloud-storage-json-bucket-list-example
- key_count: 10
  name: Google Cloud Storage Json Channel Example
  slug: gcp-cloud-storage-json-channel-example
- key_count: 2
  name: Google Cloud Storage Json Compose Request Example
  slug: gcp-cloud-storage-json-compose-request-example
- key_count: 1
  name: Google Cloud Storage Json Error Example
  slug: gcp-cloud-storage-json-error-example
- key_count: 13
  name: Google Cloud Storage Json Object Access Control Example
  slug: gcp-cloud-storage-json-object-access-control-example
- key_count: 34
  name: Google Cloud Storage Json Object Example
  slug: gcp-cloud-storage-json-object-example
- key_count: 4
  name: Google Cloud Storage Json Object List Example
  slug: gcp-cloud-storage-json-object-list-example
- key_count: 5
  name: Google Cloud Storage Json Policy Example
  slug: gcp-cloud-storage-json-policy-example
- key_count: 5
  name: Google Cloud Storage Json Rewrite Response Example
  slug: gcp-cloud-storage-json-rewrite-response-example
features:
- description: Store data across multiple regions for high availability and low-latency access worldwide.
  name: Multi-Regional Storage
- description: Automatically transition objects between storage classes or delete them based on configurable rules.
  name: Object Lifecycle Management
- description: Maintain multiple versions of objects for data protection and recovery.
  name: Versioning
- description: Control access using IAM policies, ACLs, and signed URLs for secure data sharing.
  name: Fine-Grained Access Control
- description: Compose multiple objects into a single object without downloading and re-uploading data.
  name: Object Composition
- description: Watch for changes to objects in a bucket and receive push notifications.
  name: Change Notifications
- description: Lock retention policies to prevent object deletion for regulatory compliance.
  name: Retention Policies
finops:
- has_sources: true
  method: derived
  name: Google Cloud Storage Finops
  primary_unit: gibibyte hour
  service_category: ''
  slug: gcp-cloud-storage-finops
  template: false
image: https://cloud.google.com/images/social-icon-google-cloud-1200-630.png
integrations:
- description: Load data directly from Cloud Storage into BigQuery for analytics and data warehousing.
  name: BigQuery
- description: Trigger serverless functions on object creation, deletion, or metadata changes.
  name: Cloud Functions
- description: Process data stored in Cloud Storage using Apache Beam pipelines.
  name: Dataflow
- description: Transfer data between on-premises storage, other clouds, and Cloud Storage.
  name: Transfer Service
- description: Cache and serve Cloud Storage content through Google's global edge network.
  name: Cloud CDN
json_schemas:
- name: AdvanceRelocateBucketOperationRequest
  property_count: 2
  slug: gcp-cloud-storage-advance-relocate-bucket-operation-request
- name: AnywhereCache
  property_count: 13
  slug: gcp-cloud-storage-anywhere-cache
- name: AnywhereCaches
  property_count: 3
  slug: gcp-cloud-storage-anywhere-caches
- name: Google Cloud Storage Bucket
  property_count: 30
  slug: gcp-cloud-storage-bucket
- name: Folder
  property_count: 9
  slug: gcp-cloud-storage-folder
- name: Folders
  property_count: 3
  slug: gcp-cloud-storage-folders
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: gcp-cloud-storage-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 7
  slug: gcp-cloud-storage-google-longrunning-operation
- name: HmacKeyMetadata
  property_count: 10
  slug: gcp-cloud-storage-hmac-key-metadata
- name: HmacKey
  property_count: 3
  slug: gcp-cloud-storage-hmac-key
- name: HmacKeysMetadata
  property_count: 3
  slug: gcp-cloud-storage-hmac-keys-metadata
- name: BucketAccessControl
  property_count: 11
  slug: gcp-cloud-storage-json-bucket-access-control
- name: BucketList
  property_count: 3
  slug: gcp-cloud-storage-json-bucket-list
- name: Bucket
  property_count: 30
  slug: gcp-cloud-storage-json-bucket
- name: Channel
  property_count: 10
  slug: gcp-cloud-storage-json-channel
- name: ComposeRequest
  property_count: 2
  slug: gcp-cloud-storage-json-compose-request
- name: Error
  property_count: 1
  slug: gcp-cloud-storage-json-error
- name: ObjectAccessControl
  property_count: 13
  slug: gcp-cloud-storage-json-object-access-control
- name: ObjectList
  property_count: 4
  slug: gcp-cloud-storage-json-object-list
- name: Object
  property_count: 34
  slug: gcp-cloud-storage-json-object
- name: Policy
  property_count: 5
  slug: gcp-cloud-storage-json-policy
- name: RewriteResponse
  property_count: 5
  slug: gcp-cloud-storage-json-rewrite-response
- name: ManagedFolder
  property_count: 9
  slug: gcp-cloud-storage-managed-folder
- name: ManagedFolders
  property_count: 3
  slug: gcp-cloud-storage-managed-folders
- name: Notification
  property_count: 9
  slug: gcp-cloud-storage-notification
- name: Notifications
  property_count: 2
  slug: gcp-cloud-storage-notifications
- name: ObjectAccessControl
  property_count: 13
  slug: gcp-cloud-storage-object-access-control
- name: Object
  property_count: 38
  slug: gcp-cloud-storage-object
- name: Policy
  property_count: 5
  slug: gcp-cloud-storage-policy
- name: RapidCache
  property_count: 14
  slug: gcp-cloud-storage-rapid-cache
- name: RapidCaches
  property_count: 3
  slug: gcp-cloud-storage-rapid-caches
- name: ServiceAccount
  property_count: 2
  slug: gcp-cloud-storage-service-account
- name: TestIamPermissionsResponse
  property_count: 2
  slug: gcp-cloud-storage-test-iam-permissions-response
json_structures:
- name: Google Cloud Storage Json Bucket Access Control Structure
  property_count: 11
  slug: gcp-cloud-storage-json-bucket-access-control-structure
- name: Google Cloud Storage Json Bucket List Structure
  property_count: 3
  slug: gcp-cloud-storage-json-bucket-list-structure
- name: Google Cloud Storage Json Bucket Structure
  property_count: 30
  slug: gcp-cloud-storage-json-bucket-structure
- name: Google Cloud Storage Json Channel Structure
  property_count: 10
  slug: gcp-cloud-storage-json-channel-structure
- name: Google Cloud Storage Json Compose Request Structure
  property_count: 2
  slug: gcp-cloud-storage-json-compose-request-structure
- name: Google Cloud Storage Json Error Structure
  property_count: 1
  slug: gcp-cloud-storage-json-error-structure
- name: Google Cloud Storage Json Object Access Control Structure
  property_count: 13
  slug: gcp-cloud-storage-json-object-access-control-structure
- name: Google Cloud Storage Json Object List Structure
  property_count: 4
  slug: gcp-cloud-storage-json-object-list-structure
- name: Google Cloud Storage Json Object Structure
  property_count: 34
  slug: gcp-cloud-storage-json-object-structure
- name: Google Cloud Storage Json Policy Structure
  property_count: 5
  slug: gcp-cloud-storage-json-policy-structure
- name: Google Cloud Storage Json Rewrite Response Structure
  property_count: 5
  slug: gcp-cloud-storage-json-rewrite-response-structure
jsonld:
- class_count: 0
  name: Gcp Cloud Storage Context
  property_count: 6
  slug: gcp-cloud-storage-context
- class_count: 0
  name: Gcp Cloud Storage Json Context
  property_count: 0
  slug: gcp-cloud-storage-json-context
layout: provider
mcp_servers:
- description: Remote MCP server at storage.googleapis.com requiring OAuth; 10 tools listed.
  name: Cloud Storage MCP server
  slug: cloud-storage-mcp-server
modified: '2026-05-19'
name: Google Cloud Storage
nav: Providers
network: true
overview: 'Google Cloud Storage publishes 13 API contracts indexed on the [APIs.io](https://apis.io/) network, including Anywhere Caches API, Folders API, Managed Folders API, and 10 more. Tagged areas include Archival, Backup, Blob Storage, Cloud Storage, and Data.


  The Google Cloud Storage catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Cloud Storage''s developer surface includes support, CLI, changelog, pricing, authentication, getting-started guide, developer console, and 54 more developer resources.'
plans:
- name: Google Cloud Storage Plans Pricing
  plan_count: 23
  slug: gcp-cloud-storage-plans-pricing
- name: Google Cloud Storage Price Estimates
  plan_count: 0
  slug: gcp-cloud-storage-price-estimates
random_paper: 16
rate_limits:
- limit_count: 16
  name: Google Cloud Storage Rate Limits
  slug: gcp-cloud-storage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Storage — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: gcp-cloud-storage-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Google Cloud Storage API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 6
  slug: gcp-cloud-storage-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Google Cloud Storage API Rules
  rule_count: 19
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 10
  slug: gcp-cloud-storage-spectral-rules
scopes:
- name: Google Cloud Storage Scopes
  scope_count: 5
  slug: gcp-cloud-storage-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 78.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.6
  coverage:
    artifact_dirs: 51
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 78.4
    developer_ergonomics: 75.0
    discoverability: 81.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gcp-cloud-storage/gcp-cloud-storage-2026-06-20T181701.png
security:
- kind: authentication
  name: Google Cloud Storage Authentication
  slug: gcp-cloud-storage-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Storage Domain Security
  slug: gcp-cloud-storage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Storage Vulnerability Disclosure
  slug: gcp-cloud-storage-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: recover-deleted-object
  slug: gcp-cloud-storage-recover-deleted-object
  url: https://artifacts.apis.io/gcp-cloud-storage/skills/gcp-cloud-storage-recover-deleted-object.md
- name: upload-and-share-object
  slug: gcp-cloud-storage-upload-and-share-object
  url: https://artifacts.apis.io/gcp-cloud-storage/skills/gcp-cloud-storage-upload-and-share-object.md
slug: gcp-cloud-storage
tags:
- Archival
- Backup
- Blob Storage
- Cloud Storage
- Data
- File Storage
- Google Cloud
- Object Storage
- Storage
use_cases:
- description: Store structured and unstructured data at scale for analytics and machine learning pipelines.
  name: Data Lake Storage
- description: Store backups with configurable retention and cross-region replication for business continuity.
  name: Backup and Disaster Recovery
- description: Serve static web content directly from Cloud Storage buckets with custom domains.
  name: Static Website Hosting
- description: Store and serve media assets with CDN integration for low-latency content delivery.
  name: Media Content Delivery
website: https://www.google.com/
---
