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
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Amazon Verified Permissions Agentic Access
  operation_count: 34
  slug: amazon-verified-permissions-agentic-access
  summary_line: 34 operations · 22 acting
api_count: 34
apis:
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The BatchGetPolicy API from Amazon Verified Permissions — 1 operation(s) for batchgetpolicy.
  name: Amazon Verified Permissions BatchGetPolicy API
  phrasing_intents:
  - id: BatchGetPolicy
    intent: Look up several policies at once
    question: How do I fetch information about a batch of policies in one call?
  phrasing_ops: 1
  slug: amazon-verified-permissions-batchgetpolicy-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The BatchIsAuthorized API from Amazon Verified Permissions — 1 operation(s) for batchisauthorized.
  name: Amazon Verified Permissions BatchIsAuthorized API
  phrasing_intents:
  - id: BatchIsAuthorized
    intent: Evaluate authorization for several requests at once
    question: How do I check whether a principal is allowed to perform several actions on a resource in one call?
  phrasing_ops: 1
  slug: amazon-verified-permissions-batchisauthorized-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The BatchIsAuthorizedWithToken API from Amazon Verified Permissions — 1 operation(s) for batchisauthorizedwithtoken.
  name: Amazon Verified Permissions BatchIsAuthorizedWithToken API
  phrasing_intents:
  - id: BatchIsAuthorizedWithToken
    intent: Check several authorization requests at once
    question: Can I check whether a principal is allowed to perform several actions in one call?
  phrasing_ops: 1
  slug: amazon-verified-permissions-batchisauthorizedwithtoken-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The CreateIdentitySource API from Amazon Verified Permissions — 1 operation(s) for createidentitysource.
  name: Amazon Verified Permissions CreateIdentitySource API
  phrasing_intents:
  - id: CreateIdentitySource
    intent: Add a Cognito user pool or OIDC identity source
    question: How do I let users authenticate against a Cognito user pool in Verified Permissions?
  phrasing_ops: 1
  slug: amazon-verified-permissions-createidentitysource-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The CreatePolicy API from Amazon Verified Permissions — 1 operation(s) for createpolicy.
  name: Amazon Verified Permissions CreatePolicy API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create a Cedar policy in a policy store
    question: How do I save a Cedar policy in a Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-createpolicy-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The CreatePolicyStore API from Amazon Verified Permissions — 1 operation(s) for createpolicystore.
  name: Amazon Verified Permissions CreatePolicyStore API
  phrasing_intents:
  - id: CreatePolicyStore
    intent: Create a policy store
    question: How do I create a container for my Cedar policy resources?
  phrasing_ops: 1
  slug: amazon-verified-permissions-createpolicystore-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The CreatePolicyStoreAlias API from Amazon Verified Permissions — 1 operation(s) for createpolicystorealias.
  name: Amazon Verified Permissions CreatePolicyStoreAlias API
  phrasing_intents:
  - id: CreatePolicyStoreAlias
    intent: Create an alias for a policy store
    question: How do I give a policy store a shorter name I can reference in calls?
  phrasing_ops: 1
  slug: amazon-verified-permissions-createpolicystorealias-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The CreatePolicyTemplate API from Amazon Verified Permissions — 1 operation(s) for createpolicytemplate.
  name: Amazon Verified Permissions CreatePolicyTemplate API
  phrasing_intents:
  - id: CreatePolicyTemplate
    intent: Create a policy template
    question: How do I create a template that can be reused across principals and resources?
  phrasing_ops: 1
  slug: amazon-verified-permissions-createpolicytemplate-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The DeleteIdentitySource API from Amazon Verified Permissions — 1 operation(s) for deleteidentitysource.
  name: Amazon Verified Permissions DeleteIdentitySource API
  phrasing_intents:
  - id: DeleteIdentitySource
    intent: Delete an identity source
    question: How do I stop using tokens from an identity provider in authorization queries?
  phrasing_ops: 1
  slug: amazon-verified-permissions-deleteidentitysource-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The DeletePolicy API from Amazon Verified Permissions — 1 operation(s) for deletepolicy.
  name: Amazon Verified Permissions DeletePolicy API
  phrasing_intents:
  - id: DeletePolicy
    intent: Delete a policy from a policy store
    question: How do I remove a policy from a Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-deletepolicy-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The DeletePolicyStore API from Amazon Verified Permissions — 1 operation(s) for deletepolicystore.
  name: Amazon Verified Permissions DeletePolicyStore API
  phrasing_intents:
  - id: DeletePolicyStore
    intent: Delete a policy store
    question: How do I delete a policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-deletepolicystore-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The DeletePolicyStoreAlias API from Amazon Verified Permissions — 1 operation(s) for deletepolicystorealias.
  name: Amazon Verified Permissions DeletePolicyStoreAlias API
  phrasing_intents:
  - id: DeletePolicyStoreAlias
    intent: Delete a policy store alias
    question: How do I delete a policy store alias?
  phrasing_ops: 1
  slug: amazon-verified-permissions-deletepolicystorealias-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The DeletePolicyTemplate API from Amazon Verified Permissions — 1 operation(s) for deletepolicytemplate.
  name: Amazon Verified Permissions DeletePolicyTemplate API
  phrasing_intents:
  - id: DeletePolicyTemplate
    intent: Delete a policy template
    question: How do I delete a policy template from a Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-deletepolicytemplate-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The GetIdentitySource API from Amazon Verified Permissions — 1 operation(s) for getidentitysource.
  name: Amazon Verified Permissions GetIdentitySource API
  phrasing_intents:
  - id: GetIdentitySource
    intent: Get an identity source
    question: How do I look up the details of an identity source in Verified Permissions?
  phrasing_ops: 1
  slug: amazon-verified-permissions-getidentitysource-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The GetPolicy API from Amazon Verified Permissions — 1 operation(s) for getpolicy.
  name: Amazon Verified Permissions GetPolicy API
  phrasing_intents:
  - id: GetPolicy
    intent: Get a policy
    question: How do I look up a policy by its ID?
  phrasing_ops: 1
  slug: amazon-verified-permissions-getpolicy-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The GetPolicyStore API from Amazon Verified Permissions — 1 operation(s) for getpolicystore.
  name: Amazon Verified Permissions GetPolicyStore API
  phrasing_intents:
  - id: GetPolicyStore
    intent: Get a policy store
    question: How do I look up the details of a policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-getpolicystore-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The GetPolicyStoreAlias API from Amazon Verified Permissions — 1 operation(s) for getpolicystorealias.
  name: Amazon Verified Permissions GetPolicyStoreAlias API
  phrasing_intents:
  - id: GetPolicyStoreAlias
    intent: Look up a policy store alias
    question: Which policy store does a given alias point to?
  phrasing_ops: 1
  slug: amazon-verified-permissions-getpolicystorealias-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The GetPolicyTemplate API from Amazon Verified Permissions — 1 operation(s) for getpolicytemplate.
  name: Amazon Verified Permissions GetPolicyTemplate API
  phrasing_intents:
  - id: GetPolicyTemplate
    intent: Get a policy template
    question: How do I read the details of a policy template in a Verified Permissions store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-getpolicytemplate-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The GetSchema API from Amazon Verified Permissions — 1 operation(s) for getschema.
  name: Amazon Verified Permissions GetSchema API
  phrasing_intents:
  - id: GetSchema
    intent: Get a policy store schema
    question: What does the schema of a Verified Permissions policy store look like?
  phrasing_ops: 1
  slug: amazon-verified-permissions-getschema-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The IsAuthorized API from Amazon Verified Permissions — 1 operation(s) for isauthorized.
  name: Amazon Verified Permissions IsAuthorized API
  phrasing_intents:
  - id: BatchIsAuthorized
    intent: Batch-check authorization for several requests
    question: Can I check whether a user is allowed to perform many actions in one call?
  - id: BatchIsAuthorizedWithToken
    intent: Batch-check token-based authorization
    question: Can I authorize several requests from a single identity token?
  - id: IsAuthorized
    intent: Check one authorization request
    question: Is this user allowed to perform an action on a resource?
  phrasing_ops: 3
  slug: amazon-verified-permissions-isauthorized-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The IsAuthorizedWithToken API from Amazon Verified Permissions — 1 operation(s) for isauthorizedwithtoken.
  name: Amazon Verified Permissions IsAuthorizedWithToken API
  phrasing_intents:
  - id: IsAuthorizedWithToken
    intent: Check whether a principal is allowed to act
    question: Can I check whether a user is allowed to perform an action on a resource?
  phrasing_ops: 1
  slug: amazon-verified-permissions-isauthorizedwithtoken-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The ListIdentitySources API from Amazon Verified Permissions — 1 operation(s) for listidentitysources.
  name: Amazon Verified Permissions ListIdentitySources API
  phrasing_intents:
  - id: ListIdentitySources
    intent: List identity sources in a policy store
    question: Which identity sources are defined in my Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-listidentitysources-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The ListPolicies API from Amazon Verified Permissions — 1 operation(s) for listpolicies.
  name: Amazon Verified Permissions ListPolicies API
  phrasing_intents:
  - id: ListPolicies
    intent: List policies in a policy store
    question: Which policies are stored in my Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-listpolicies-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The ListPolicyStoreAliases API from Amazon Verified Permissions — 1 operation(s) for listpolicystorealiases.
  name: Amazon Verified Permissions ListPolicyStoreAliases API
  phrasing_intents:
  - id: ListPolicyStoreAliases
    intent: List policy store aliases
    question: Which policy store aliases exist in my account?
  phrasing_ops: 1
  slug: amazon-verified-permissions-listpolicystorealiases-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The ListPolicyStores API from Amazon Verified Permissions — 1 operation(s) for listpolicystores.
  name: Amazon Verified Permissions ListPolicyStores API
  phrasing_intents:
  - id: ListPolicyStores
    intent: List policy stores in my account
    question: Which policy stores exist in my Verified Permissions account?
  phrasing_ops: 1
  slug: amazon-verified-permissions-listpolicystores-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The ListPolicyTemplates API from Amazon Verified Permissions — 1 operation(s) for listpolicytemplates.
  name: Amazon Verified Permissions ListPolicyTemplates API
  phrasing_intents:
  - id: ListPolicyTemplates
    intent: List policy templates in a policy store
    question: Which policy templates are defined in my Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-listpolicytemplates-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The PutSchema API from Amazon Verified Permissions — 1 operation(s) for putschema.
  name: Amazon Verified Permissions PutSchema API
  phrasing_intents:
  - id: PutSchema
    intent: Create or update a policy schema
    question: How do I define the policy schema a policy store uses for validation?
  phrasing_ops: 1
  slug: amazon-verified-permissions-putschema-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The UpdateIdentitySource API from Amazon Verified Permissions — 1 operation(s) for updateidentitysource.
  name: Amazon Verified Permissions UpdateIdentitySource API
  phrasing_intents:
  - id: UpdateIdentitySource
    intent: Update an identity source's provider or principal type
    question: How do I point an identity source at a different identity provider?
  phrasing_ops: 1
  slug: amazon-verified-permissions-updateidentitysource-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The UpdatePolicy API from Amazon Verified Permissions — 1 operation(s) for updatepolicy.
  name: Amazon Verified Permissions UpdatePolicy API
  phrasing_intents:
  - id: UpdatePolicy
    intent: Update a static policy
    question: How do I change the definition of a static policy in a policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-updatepolicy-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The UpdatePolicyStore API from Amazon Verified Permissions — 1 operation(s) for updatepolicystore.
  name: Amazon Verified Permissions UpdatePolicyStore API
  phrasing_intents:
  - id: UpdatePolicyStore
    intent: Change a policy store's validation settings
    question: How do I turn on or off validation for a policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-updatepolicystore-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The UpdatePolicyTemplate API from Amazon Verified Permissions — 1 operation(s) for updatepolicytemplate.
  name: Amazon Verified Permissions UpdatePolicyTemplate API
  phrasing_intents:
  - id: UpdatePolicyTemplate
    intent: Update a policy template
    question: Can I change the description or statements of a policy template?
  phrasing_ops: 1
  slug: amazon-verified-permissions-updatepolicytemplate-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The List Tags For Resource API from Amazon Verified Permissions — 1 operation(s) for list tags for resource.
  name: Amazon Verified Permissions List Tags For Resource API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Verified Permissions resource
    question: Which tags are attached to a Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-list-tags-for-resource-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The Tag Resource API from Amazon Verified Permissions — 1 operation(s) for tag resource.
  name: Amazon Verified Permissions Tag Resource API
  phrasing_intents:
  - id: TagResource
    intent: Tag a Verified Permissions resource
    question: How do I tag a Verified Permissions policy store with a department?
  phrasing_ops: 1
  slug: amazon-verified-permissions-tag-resource-api
- baseURL: https://verifiedpermissions.amazonaws.com
  baseurl_source: declared
  description: The Untag Resource API from Amazon Verified Permissions — 1 operation(s) for untag resource.
  name: Amazon Verified Permissions Untag Resource API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a Verified Permissions resource
    question: How do I remove tags from a Verified Permissions policy store?
  phrasing_ops: 1
  slug: amazon-verified-permissions-untag-resource-api
artifact_total: 154
collections:
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy API
  slug: open-amazon-verified-permissions-batchgetpolicy-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy BatchIsAuthorized API
  slug: open-amazon-verified-permissions-batchisauthorized-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy BatchIsAuthorizedWithToken API
  slug: open-amazon-verified-permissions-batchisauthorizedwithtoken-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy CreateIdentitySource API
  slug: open-amazon-verified-permissions-createidentitysource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy CreatePolicy API
  slug: open-amazon-verified-permissions-createpolicy-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy CreatePolicyStore API
  slug: open-amazon-verified-permissions-createpolicystore-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy CreatePolicyStoreAlias API
  slug: open-amazon-verified-permissions-createpolicystorealias-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy CreatePolicyTemplate API
  slug: open-amazon-verified-permissions-createpolicytemplate-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy DeleteIdentitySource API
  slug: open-amazon-verified-permissions-deleteidentitysource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy DeletePolicy API
  slug: open-amazon-verified-permissions-deletepolicy-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy DeletePolicyStore API
  slug: open-amazon-verified-permissions-deletepolicystore-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy DeletePolicyStoreAlias API
  slug: open-amazon-verified-permissions-deletepolicystorealias-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy DeletePolicyTemplate API
  slug: open-amazon-verified-permissions-deletepolicytemplate-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy GetIdentitySource API
  slug: open-amazon-verified-permissions-getidentitysource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy GetPolicy API
  slug: open-amazon-verified-permissions-getpolicy-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy GetPolicyStore API
  slug: open-amazon-verified-permissions-getpolicystore-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy GetPolicyStoreAlias API
  slug: open-amazon-verified-permissions-getpolicystorealias-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy GetPolicyTemplate API
  slug: open-amazon-verified-permissions-getpolicytemplate-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy GetSchema API
  slug: open-amazon-verified-permissions-getschema-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy IsAuthorized API
  slug: open-amazon-verified-permissions-isauthorized-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy IsAuthorizedWithToken API
  slug: open-amazon-verified-permissions-isauthorizedwithtoken-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy ListIdentitySources API
  slug: open-amazon-verified-permissions-listidentitysources-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy ListPolicies API
  slug: open-amazon-verified-permissions-listpolicies-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy ListPolicyStoreAliases API
  slug: open-amazon-verified-permissions-listpolicystorealiases-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy ListPolicyStores API
  slug: open-amazon-verified-permissions-listpolicystores-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy ListPolicyTemplates API
  slug: open-amazon-verified-permissions-listpolicytemplates-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy ListTagsForResource API
  slug: open-amazon-verified-permissions-listtagsforresource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy PutSchema API
  slug: open-amazon-verified-permissions-putschema-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy TagResource API
  slug: open-amazon-verified-permissions-tagresource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy UntagResource API
  slug: open-amazon-verified-permissions-untagresource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy UpdateIdentitySource API
  slug: open-amazon-verified-permissions-updateidentitysource-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy UpdatePolicy API
  slug: open-amazon-verified-permissions-updatepolicy-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy UpdatePolicyStore API
  slug: open-amazon-verified-permissions-updatepolicystore-api
- collection_type: open
  name: Amazon Verified Permissions BatchGetPolicy UpdatePolicyTemplate API
  slug: open-amazon-verified-permissions-updatepolicytemplate-api
- collection_type: open
  name: Amazon Verified Permissions
  slug: open-amazon-verified-permissions
common:
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/rules/amazon-verified-permissions-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-verified-permissions-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/rules/amazon-verified-permissions-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-verified-permissions-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/json-ld/amazon-verified-permissions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-verified-permissions-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/vocabulary/amazon-verified-permissions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-verified-permissions-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-verified-permissions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/data-model/amazon-verified-permissions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-verified-permissions-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-verified-permissions/cli/amazon-verified-permissions-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-verified-permissions-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-verified-permissions/changelog/amazon-verified-permissions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-verified-permissions-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/conventions/amazon-verified-permissions-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-verified-permissions-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/conventions/amazon-verified-permissions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-verified-permissions-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/lifecycle/amazon-verified-permissions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-verified-permissions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/errors/amazon-verified-permissions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-verified-permissions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/conformance/amazon-verified-permissions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-verified-permissions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-verified-permissions/llms/amazon-verified-permissions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-verified-permissions-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-verified-permissions/well-known/amazon-verified-permissions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-verified-permissions-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-verified-permissions/well-known/amazon-verified-permissions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-verified-permissions-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-permissions/hosts/amazon-verified-permissions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-verified-permissions-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-permissions/vendors/amazon-verified-permissions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-verified-permissions-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-verified-permissions/packages/amazon-verified-permissions-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-verified-permissions-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-verified-permissions/packages/amazon-verified-permissions-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-verified-permissions-packages.yml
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
  url: https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/getting-started-first-policy-store.html
- group: auth
  href: https://artifacts.apis.io/amazon-verified-permissions/authentication/amazon-verified-permissions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-verified-permissions-authentication.yml
- group: operate
  href: https://artifacts.apis.io/amazon-verified-permissions/rate-limits/amazon-verified-permissions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-verified-permissions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-verified-permissions/finops/amazon-verified-permissions-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-verified-permissions-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/verified-permissions/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-verified-permissions/plans/amazon-verified-permissions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-verified-permissions-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-permissions/capabilities/amazon-verified-permissions-capability-edges.yml
  title: Amazon Verified Permissions Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-verified-permissions-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-verified-permissions/agentic-access/amazon-verified-permissions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-verified-permissions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-verified-permissions/security/amazon-verified-permissions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-verified-permissions-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-verified-permissions/security/amazon-verified-permissions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-verified-permissions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-verified-permissions/security/amazon-verified-permissions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-verified-permissions-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/verified-permissions/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/verifiedpermissions/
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
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/
- group: design
  href: https://artifacts.apis.io/amazon-verified-permissions/vocabulary/amazon-verified-permissions-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-verified-permissions-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-verified-permissions/terms/amazon-verified-permissions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-verified-permissions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-verified-permissions/privacy/amazon-verified-permissions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-verified-permissions-privacy-policy.yml
created: '2026-03-16'
description: Amazon Verified Permissions is a scalable, fine-grained permissions management and authorization service for the applications you build. Using Cedar, an expressive and analyzable open-source policy language, it helps developers build secure applications faster by externalizing authorization and centralizing policy management.
examples:
- key_count: 2
  name: Amazon Verified Permissions Example
  slug: amazon-verified-permissions-example
features:
- description: Automate operational tasks with Amazon Verified Permissions.
  name: Automation
- description: Programmatic access to Amazon Verified Permissions resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Verified Permissions Finops
  primary_unit: api request
  service_category: ''
  slug: amazon-verified-permissions-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-verified-permissions.png
json_schemas:
- name: BatchGetPolicyInput
  property_count: 1
  slug: amazon-verified-permissions-batch-get-policy-input
- name: BatchGetPolicyOutput
  property_count: 2
  slug: amazon-verified-permissions-batch-get-policy-output
- name: BatchIsAuthorizedInput
  property_count: 3
  slug: amazon-verified-permissions-batch-is-authorized-input
- name: BatchIsAuthorizedOutput
  property_count: 1
  slug: amazon-verified-permissions-batch-is-authorized-output
- name: BatchIsAuthorizedWithTokenInput
  property_count: 5
  slug: amazon-verified-permissions-batch-is-authorized-with-token-input
- name: BatchIsAuthorizedWithTokenOutput
  property_count: 2
  slug: amazon-verified-permissions-batch-is-authorized-with-token-output
- name: CreateIdentitySourceInput
  property_count: 4
  slug: amazon-verified-permissions-create-identity-source-input
- name: CreateIdentitySourceOutput
  property_count: 4
  slug: amazon-verified-permissions-create-identity-source-output
- name: CreatePolicyInput
  property_count: 4
  slug: amazon-verified-permissions-create-policy-input
- name: CreatePolicyOutput
  property_count: 9
  slug: amazon-verified-permissions-create-policy-output
- name: CreatePolicyStoreAliasInput
  property_count: 2
  slug: amazon-verified-permissions-create-policy-store-alias-input
- name: CreatePolicyStoreAliasOutput
  property_count: 4
  slug: amazon-verified-permissions-create-policy-store-alias-output
- name: CreatePolicyStoreInput
  property_count: 6
  slug: amazon-verified-permissions-create-policy-store-input
- name: CreatePolicyStoreOutput
  property_count: 4
  slug: amazon-verified-permissions-create-policy-store-output
- name: CreatePolicyTemplateInput
  property_count: 5
  slug: amazon-verified-permissions-create-policy-template-input
- name: CreatePolicyTemplateOutput
  property_count: 4
  slug: amazon-verified-permissions-create-policy-template-output
- name: DeleteIdentitySourceInput
  property_count: 2
  slug: amazon-verified-permissions-delete-identity-source-input
- name: DeleteIdentitySourceOutput
  property_count: 0
  slug: amazon-verified-permissions-delete-identity-source-output
- name: DeletePolicyInput
  property_count: 2
  slug: amazon-verified-permissions-delete-policy-input
- name: DeletePolicyOutput
  property_count: 0
  slug: amazon-verified-permissions-delete-policy-output
- name: DeletePolicyStoreAliasInput
  property_count: 2
  slug: amazon-verified-permissions-delete-policy-store-alias-input
- name: DeletePolicyStoreAliasOutput
  property_count: 0
  slug: amazon-verified-permissions-delete-policy-store-alias-output
- name: DeletePolicyStoreInput
  property_count: 1
  slug: amazon-verified-permissions-delete-policy-store-input
- name: DeletePolicyStoreOutput
  property_count: 0
  slug: amazon-verified-permissions-delete-policy-store-output
- name: DeletePolicyTemplateInput
  property_count: 2
  slug: amazon-verified-permissions-delete-policy-template-input
- name: DeletePolicyTemplateOutput
  property_count: 0
  slug: amazon-verified-permissions-delete-policy-template-output
- name: GetIdentitySourceInput
  property_count: 2
  slug: amazon-verified-permissions-get-identity-source-input
- name: GetIdentitySourceOutput
  property_count: 7
  slug: amazon-verified-permissions-get-identity-source-output
- name: GetPolicyInput
  property_count: 2
  slug: amazon-verified-permissions-get-policy-input
- name: GetPolicyOutput
  property_count: 11
  slug: amazon-verified-permissions-get-policy-output
- name: GetPolicyStoreAliasInput
  property_count: 1
  slug: amazon-verified-permissions-get-policy-store-alias-input
- name: GetPolicyStoreAliasOutput
  property_count: 5
  slug: amazon-verified-permissions-get-policy-store-alias-output
- name: GetPolicyStoreInput
  property_count: 2
  slug: amazon-verified-permissions-get-policy-store-input
- name: GetPolicyStoreOutput
  property_count: 10
  slug: amazon-verified-permissions-get-policy-store-output
- name: GetPolicyTemplateInput
  property_count: 2
  slug: amazon-verified-permissions-get-policy-template-input
- name: GetPolicyTemplateOutput
  property_count: 7
  slug: amazon-verified-permissions-get-policy-template-output
- name: GetSchemaInput
  property_count: 1
  slug: amazon-verified-permissions-get-schema-input
- name: GetSchemaOutput
  property_count: 5
  slug: amazon-verified-permissions-get-schema-output
- name: IsAuthorizedInput
  property_count: 6
  slug: amazon-verified-permissions-is-authorized-input
- name: IsAuthorizedOutput
  property_count: 3
  slug: amazon-verified-permissions-is-authorized-output
- name: IsAuthorizedWithTokenInput
  property_count: 7
  slug: amazon-verified-permissions-is-authorized-with-token-input
- name: IsAuthorizedWithTokenOutput
  property_count: 4
  slug: amazon-verified-permissions-is-authorized-with-token-output
- name: ListIdentitySourcesInput
  property_count: 4
  slug: amazon-verified-permissions-list-identity-sources-input
- name: ListIdentitySourcesOutput
  property_count: 2
  slug: amazon-verified-permissions-list-identity-sources-output
- name: ListPoliciesInput
  property_count: 4
  slug: amazon-verified-permissions-list-policies-input
- name: ListPoliciesOutput
  property_count: 2
  slug: amazon-verified-permissions-list-policies-output
- name: ListPolicyStoreAliasesInput
  property_count: 3
  slug: amazon-verified-permissions-list-policy-store-aliases-input
- name: ListPolicyStoreAliasesOutput
  property_count: 2
  slug: amazon-verified-permissions-list-policy-store-aliases-output
- name: ListPolicyStoresInput
  property_count: 2
  slug: amazon-verified-permissions-list-policy-stores-input
- name: ListPolicyStoresOutput
  property_count: 2
  slug: amazon-verified-permissions-list-policy-stores-output
- name: ListPolicyTemplatesInput
  property_count: 3
  slug: amazon-verified-permissions-list-policy-templates-input
- name: ListPolicyTemplatesOutput
  property_count: 2
  slug: amazon-verified-permissions-list-policy-templates-output
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-verified-permissions-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-verified-permissions-list-tags-for-resource-output
- name: PutSchemaInput
  property_count: 2
  slug: amazon-verified-permissions-put-schema-input
- name: PutSchemaOutput
  property_count: 4
  slug: amazon-verified-permissions-put-schema-output
- name: TagResourceInput
  property_count: 2
  slug: amazon-verified-permissions-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-verified-permissions-tag-resource-output
- name: UntagResourceInput
  property_count: 2
  slug: amazon-verified-permissions-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-verified-permissions-untag-resource-output
- name: UpdateIdentitySourceInput
  property_count: 4
  slug: amazon-verified-permissions-update-identity-source-input
- name: UpdateIdentitySourceOutput
  property_count: 4
  slug: amazon-verified-permissions-update-identity-source-output
- name: UpdatePolicyInput
  property_count: 4
  slug: amazon-verified-permissions-update-policy-input
- name: UpdatePolicyOutput
  property_count: 9
  slug: amazon-verified-permissions-update-policy-output
- name: UpdatePolicyStoreInput
  property_count: 4
  slug: amazon-verified-permissions-update-policy-store-input
- name: UpdatePolicyStoreOutput
  property_count: 4
  slug: amazon-verified-permissions-update-policy-store-output
- name: UpdatePolicyTemplateInput
  property_count: 5
  slug: amazon-verified-permissions-update-policy-template-input
- name: UpdatePolicyTemplateOutput
  property_count: 4
  slug: amazon-verified-permissions-update-policy-template-output
jsonld:
- class_count: 0
  name: Amazon Verified Permissions Context
  property_count: 0
  slug: amazon-verified-permissions-context
layout: provider
modified: '2026-05-19'
name: Amazon Verified Permissions
nav: Providers
network: true
overview: 'Amazon Verified Permissions is listed with 34 APIs on the [APIs.io](https://apis.io/) network, including BatchGetPolicy API, BatchIsAuthorized API, BatchIsAuthorizedWithToken API, and 31 more. Tagged areas include Authorization, Amazon Web Services, Permissions, and Security.


  The Amazon Verified Permissions catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon Verified Permissions'' developer surface includes CLI, changelog, getting-started guide, authentication, pricing, developer portal, documentation, and 43 more developer resources.'
plans:
- name: Amazon Verified Permissions Plans Pricing
  plan_count: 5
  slug: amazon-verified-permissions-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 27
  name: Amazon Verified Permissions Rate Limits
  slug: amazon-verified-permissions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Amazon Verified Permissions API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: amazon-verified-permissions-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Verified Permissions API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-verified-permissions-spectral-rules
score:
  band: exemplar
  composite: 77.4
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
    base: 74.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.42
  coverage:
    artifact_dirs: 43
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 80.0
    developer_ergonomics: 78.5
    discoverability: 82.1
    operational_transparency: 71.4
  previous_composite: 77.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 34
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
screenshot: https://apis.io/screenshots/amazon-verified-permissions/amazon-verified-permissions-2026-06-20T171845.png
security:
- kind: authentication
  name: Amazon Verified Permissions Authentication
  slug: amazon-verified-permissions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Verified Permissions Domain Security
  slug: amazon-verified-permissions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Verified Permissions Vulnerability Disclosure
  slug: amazon-verified-permissions-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Verified Permissions Trust Center
  slug: amazon-verified-permissions-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: authorize-request
  slug: amazon-verified-permissions-authorize-request
  url: https://artifacts.apis.io/amazon-verified-permissions/skills/amazon-verified-permissions-authorize-request.md
- name: set-up-policy-store
  slug: amazon-verified-permissions-set-up-policy-store
  url: https://artifacts.apis.io/amazon-verified-permissions/skills/amazon-verified-permissions-set-up-policy-store.md
slug: amazon-verified-permissions
tags:
- Authorization
- Amazon Web Services
- Permissions
- Security
use_cases:
- description: Use Amazon Verified Permissions to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/verified-permissions/
---
