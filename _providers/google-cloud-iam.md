---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Google Cloud IAM Agentic Access
  operation_count: 49
  slug: google-cloud-iam-agentic-access
  summary_line: 49 operations · 13 acting
api_count: 14
apis:
- baseURL: https://policyanalyzer.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud IAM — 8 operation(s) for folders.
  name: Google Cloud IAM Folders API
  phrasing_intents:
  - id: policyanalyzer.folders.locations.activityTypes.activities.query
    intent: Query policy activities on a folder
    question: What policy changes happened on a folder in a given time window?
  - id: policysimulator.folders.locations.replays.create
    intent: Start a replay of folder policy activities
    question: How do I replay a folder's policy activities to test a change?
  - id: policysimulator.folders.locations.replays.get
    intent: Get a replay of folder policy activities
    question: Has my folder replay finished yet?
  - id: policysimulator.folders.locations.replays.operations.get
    intent: Get a long-running replay operation
    question: Is my folder replay still running?
  - id: policysimulator.folders.locations.replays.operations.list
    intent: List operations of a folder replay
    question: Which operations were run during a folder replay?
  - id: policysimulator.folders.locations.replays.results.list
    intent: List results of a folder replay
    question: What violations did my folder replay find?
  - id: policysimulator.folders.locations.orgPolicyViolationsPreviews.operations.get
    intent: Get a long-running org policy preview operation
    question: Is my folder org policy violations preview still running?
  - id: policysimulator.folders.locations.accessPolicySimulations.operations.get
    intent: Get a long-running access policy simulation operation
    question: Is my folder access policy simulation still running?
  phrasing_ops: 8
  slug: google-cloud-iam-folders-api
- baseURL: https://policytroubleshooter.googleapis.com
  baseurl_source: declared
  description: The Iam API from Google Cloud IAM — 1 operation(s) for iam.
  name: Google Cloud IAM Iam API
  phrasing_intents:
  - id: policytroubleshooter.iam.troubleshoot
    intent: Check a principal's permission on a resource
    question: Does this user have permission to read a specific Cloud Storage bucket?
  phrasing_ops: 1
  slug: google-cloud-iam-iam-api
- baseURL: https://iamcredentials.googleapis.com
  baseurl_source: declared
  description: The Locations API from Google Cloud IAM — 1 operation(s) for locations.
  name: Google Cloud IAM Locations API
  phrasing_intents:
  - id: iamcredentials.locations.workforcePools.getAllowedLocations
    intent: Get the trust boundary for a workforce pool
    question: Which locations can a workforce pool trust for work force identity federation?
  phrasing_ops: 1
  slug: google-cloud-iam-locations-api
- baseURL: https://policysimulator.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Cloud IAM — 2 operation(s) for operations.
  name: Google Cloud IAM Operations API
  phrasing_intents:
  - id: policysimulator.operations.list
    intent: List long-running Policy Simulator operations
    question: Which long-running Policy Simulator operations have I started?
  - id: policysimulator.operations.get
    intent: Get a Policy Simulator operation
    question: Has my Policy Simulator operation finished?
  phrasing_ops: 2
  slug: google-cloud-iam-operations-api
- baseURL: https://policyanalyzer.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud IAM — 13 operation(s) for organizations.
  name: Google Cloud IAM Organizations API
  phrasing_intents:
  - id: policyanalyzer.organizations.locations.activityTypes.activities.query
    intent: Query policy activities in a location
    question: Which policy activities happened in a location over a time period?
  - id: policysimulator.organizations.locations.replays.get
    intent: Get a policy replay
    question: How do I check whether a policy replay has finished?
  - id: policysimulator.organizations.locations.replays.create
    intent: Start a policy replay
    question: How do I replay a set of policy changes against my organization?
  - id: policysimulator.organizations.locations.replays.operations.list
    intent: List replay operations
    question: Which long-running operations belong to a policy replay?
  - id: policysimulator.organizations.locations.replays.operations.get
    intent: Get a replay operation
    question: Has a particular long-running operation on my replay completed?
  - id: policysimulator.organizations.locations.replays.results.list
    intent: List replay results
    question: What violations did my policy replay find?
  - id: policysimulator.organizations.locations.orgPolicyViolationsPreviews.get
    intent: Get an org policy violations preview
    question: How do I check whether an org policy violations preview is ready?
  - id: policysimulator.organizations.locations.orgPolicyViolationsPreviews.list
    intent: List org policy violations previews
    question: Which Organization Policy violations previews exist in my organization?
  phrasing_ops: 14
  slug: google-cloud-iam-organizations-api
- baseURL: https://iam.googleapis.com
  baseurl_source: declared
  description: The Policies API from Google Cloud IAM — 3 operation(s) for policies.
  name: Google Cloud IAM Policies API
  phrasing_intents:
  - id: iam.policies.listPolicies
    intent: List deny policies on a resource
    question: Which deny policies are attached to a folder or project?
  - id: iam.policies.createPolicy
    intent: Create a deny policy
    question: How do I block certain actions on a folder with a deny policy?
  - id: iam.policies.delete
    intent: Delete a deny policy
    question: Can I permanently remove a deny policy?
  - id: iam.policies.update
    intent: Update a deny policy's rules
    question: How do I change the rules of an existing deny policy?
  - id: iam.policies.get
    intent: Get a deny policy
    question: What rules does one deny policy contain?
  - id: iam.policies.operations.get
    intent: Check a long-running policy operation
    question: Has the long-running operation to create or delete a deny policy finished?
  phrasing_ops: 6
  slug: google-cloud-iam-policies-api
- baseURL: https://iamcredentials.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud IAM — 16 operation(s) for projects.
  name: Google Cloud IAM Projects API
  phrasing_intents:
  - id: iamcredentials.projects.serviceAccounts.signJwt
    intent: Sign a JWT with a service account key
    question: How do I sign a JWT payload with a service account's private key?
  - id: iamcredentials.projects.serviceAccounts.generateIdToken
    intent: Generate an ID token for a service account
    question: How do I get an OpenID Connect ID token for a service account?
  - id: iamcredentials.projects.serviceAccounts.generateAccessToken
    intent: Generate an OAuth access token for a service account
    question: How do I get an OAuth 2.0 access token for a service account?
  - id: iamcredentials.projects.serviceAccounts.getAllowedLocations
    intent: Get a service account's trust boundary
    question: Which locations can a service account be used from?
  - id: iamcredentials.projects.serviceAccounts.signBlob
    intent: Sign a blob with a service account key
    question: How do I sign a binary blob with a service account's private key?
  - id: iamcredentials.projects.locations.workloadIdentityPools.getAllowedLocations
    intent: Get a workload identity pool's trust boundary
    question: Which locations can a workload identity pool be used from?
  - id: policyanalyzer.projects.locations.activityTypes.activities.query
    intent: Query policy activities
    question: How do I see who changed a policy in my project?
  - id: policysimulator.projects.locations.replays.get
    intent: Get a policy replay
    question: How do I check the state of a policy replay I started?
  phrasing_ops: 16
  slug: google-cloud-iam-projects-api
- baseURL: https://sts.googleapis.com
  baseurl_source: declared
  description: The Token API from Google Cloud IAM — 1 operation(s) for token.
  name: Google Cloud IAM Token API
  phrasing_intents:
  - id: sts.token
    intent: Exchange a credential for an access token
    question: How do I get an OAuth 2.0 access token from an external credential?
  phrasing_ops: 1
  slug: google-cloud-iam-token-api
artifact_total: 56
collections:
- collection_type: postman
  name: Google Cloud IAM Permissions API
  slug: postman-google-cloud-iam-permissions-api
- collection_type: postman
  name: Google Cloud IAM Permissions Roles API
  slug: postman-google-cloud-iam-roles-api
- collection_type: postman
  name: Google Cloud IAM Permissions Service Account Keys API
  slug: postman-google-cloud-iam-service-account-keys-api
- collection_type: postman
  name: Google Cloud IAM Permissions Service Accounts API
  slug: postman-google-cloud-iam-service-accounts-api
- collection_type: open
  name: Google Cloud IAM Permissions API
  slug: open-google-cloud-iam-permissions-api
- collection_type: open
  name: Google Cloud IAM Permissions Roles API
  slug: open-google-cloud-iam-roles-api
- collection_type: open
  name: Google Cloud IAM Permissions Service Account Keys API
  slug: open-google-cloud-iam-service-account-keys-api
- collection_type: open
  name: Google Cloud IAM Permissions Service Accounts API
  slug: open-google-cloud-iam-service-accounts-api
- collection_type: open
  name: Google Cloud IAM API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/rules/google-cloud-iam-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-iam-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/rules/google-cloud-iam-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-iam-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/json-ld/google-cloud-iam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-iam-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/vocabulary/google-cloud-iam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-iam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/data-model/google-cloud-iam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-iam-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-iam/cli/google-cloud-iam-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-iam-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-iam/changelog/google-cloud-iam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-iam-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/conventions/google-cloud-iam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-iam-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/lifecycle/google-cloud-iam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-iam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/errors/google-cloud-iam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-iam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/conformance/google-cloud-iam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-iam-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-iam/overlays/google-cloud-iam-roles-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-iam-roles-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-cloud-iam/llms/google-cloud-iam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-iam-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-iam/mcp/google-cloud-iam-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-iam-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-iam/well-known/google-cloud-iam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-iam-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-iam/hosts/google-cloud-iam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-iam-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-iam/packages/google-cloud-iam-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-iam-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-iam/packages/google-cloud-iam-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-iam-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-936399807:1794450185445451
- group: commercial
  href: https://artifacts.apis.io/google-cloud-iam/plans/google-cloud-iam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-iam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-iam/rate-limits/google-cloud-iam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-iam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-iam/finops/google-cloud-iam-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-iam-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-iam/capabilities/google-cloud-iam-capability-edges.yml
  title: Google Cloud IAM Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-iam-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-iam/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-iam/agentic-access/google-cloud-iam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-iam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-iam/security/google-cloud-iam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-iam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-iam/security/google-cloud-iam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-iam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-iam/authentication/google-cloud-iam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-iam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-iam/scopes/google-cloud-iam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-iam-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/iam
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/iam/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/iam/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/iam/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/iam/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/iam/docs/release-notes
- group: agent
  title: ''
  type: MCPServer
  url: https://iam.googleapis.com/mcp
- group: design
  href: https://artifacts.apis.io/google-cloud-iam/json-ld/context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-iam/terms/google-cloud-iam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-iam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-iam/eligibility/google-cloud-iam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-iam-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-iam/data-license/google-cloud-iam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-iam-data-license.yml
created: '2026-03-13'
description: Google Cloud Identity and Access Management (IAM) enables fine-grained access control and visibility for managing cloud resources. It provides the ability to create and manage service accounts, roles, and permissions to enforce least-privilege security policies across Google Cloud resources.
finops:
- has_sources: true
  method: derived
  name: Google Cloud IAM Finops
  primary_unit: ''
  service_category: ''
  slug: google-cloud-iam-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-iam.png
json_schemas:
- name: GenerateAccessTokenRequest
  property_count: 3
  slug: google-cloud-iam-generate-access-token-request
- name: GenerateIdTokenRequest
  property_count: 4
  slug: google-cloud-iam-generate-id-token-request
- name: GoogleCloudPolicyanalyzerV1QueryActivityResponse
  property_count: 2
  slug: google-cloud-iam-google-cloud-policyanalyzer-v1-query-activity-response
- name: GoogleCloudPolicysimulatorV1ListOrgPolicyViolationsPreviewsResponse
  property_count: 2
  slug: google-cloud-iam-google-cloud-policysimulator-v1-list-org-policy-violations-previews-response
- name: GoogleCloudPolicysimulatorV1ListOrgPolicyViolationsResponse
  property_count: 2
  slug: google-cloud-iam-google-cloud-policysimulator-v1-list-org-policy-violations-response
- name: GoogleCloudPolicysimulatorV1ListReplayResultsResponse
  property_count: 2
  slug: google-cloud-iam-google-cloud-policysimulator-v1-list-replay-results-response
- name: GoogleCloudPolicysimulatorV1OrgPolicyViolationsPreview
  property_count: 7
  slug: google-cloud-iam-google-cloud-policysimulator-v1-org-policy-violations-preview
- name: GoogleCloudPolicysimulatorV1Replay
  property_count: 4
  slug: google-cloud-iam-google-cloud-policysimulator-v1-replay
- name: GoogleCloudPolicytroubleshooterIamV3TroubleshootIamPolicyRequest
  property_count: 1
  slug: google-cloud-iam-google-cloud-policytroubleshooter-iam-v3-troubleshoot-iam-policy-request
- name: GoogleCloudPolicytroubleshooterIamV3TroubleshootIamPolicyResponse
  property_count: 4
  slug: google-cloud-iam-google-cloud-policytroubleshooter-iam-v3-troubleshoot-iam-policy-response
- name: GoogleIamV2ListPoliciesResponse
  property_count: 2
  slug: google-cloud-iam-google-iam-v2-list-policies-response
- name: GoogleIamV2Policy
  property_count: 10
  slug: google-cloud-iam-google-iam-v2-policy
- name: GoogleIdentityStsV1ExchangeTokenRequest
  property_count: 9
  slug: google-cloud-iam-google-identity-sts-v1-exchange-token-request
- name: GoogleIdentityStsV1ExchangeTokenResponse
  property_count: 5
  slug: google-cloud-iam-google-identity-sts-v1-exchange-token-response
- name: GoogleIdentityStsV1Jwks
  property_count: 1
  slug: google-cloud-iam-google-identity-sts-v1-jwks
- name: GoogleIdentityStsV1OpenIdProviderConfig
  property_count: 7
  slug: google-cloud-iam-google-identity-sts-v1-open-id-provider-config
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-cloud-iam-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-cloud-iam-google-longrunning-operation
- name: Role
  property_count: 7
  slug: google-cloud-iam-role
- name: ServiceAccountKey
  property_count: 8
  slug: google-cloud-iam-service-account-key
- name: SignBlobRequest
  property_count: 2
  slug: google-cloud-iam-sign-blob-request
- name: SignBlobResponse
  property_count: 2
  slug: google-cloud-iam-sign-blob-response
- name: SignJwtRequest
  property_count: 2
  slug: google-cloud-iam-sign-jwt-request
- name: SignJwtResponse
  property_count: 2
  slug: google-cloud-iam-sign-jwt-response
- name: WorkforcePoolAllowedLocations
  property_count: 2
  slug: google-cloud-iam-workforce-pool-allowed-locations
- name: ServiceAccount
  property_count: 9
  slug: service-account
jsonld:
- class_count: 3
  name: context Context
  property_count: 0
  slug: context
- class_count: 80
  name: Google Cloud Iam Context
  property_count: 191
  slug: google-cloud-iam-context
layout: provider
mcp_servers:
- description: ''
  name: Google Cloud IAM MCP Server
  slug: mcp
modified: '2026-05-19'
name: Google Cloud IAM
nav: Providers
network: true
overview: 'Google Cloud IAM publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Folders API, Iam API, Locations API, and 5 more. Tagged areas include Identity and Access Management, Google Cloud, Identity, Permissions, and Security.


  The Google Cloud IAM catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud IAM''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud IAM Plans Pricing
  plan_count: 1
  slug: google-cloud-iam-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 7
  name: Google Cloud IAM Rate Limits
  slug: google-cloud-iam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud IAM — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-iam-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Google Cloud IAM API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 9
  slug: google-cloud-iam-rules
scopes:
- name: Google Cloud IAM Scopes
  scope_count: 2
  slug: google-cloud-iam-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.88
  coverage:
    artifact_dirs: 43
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 69.3
    discoverability: 80.0
    operational_transparency: 78.6
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-iam/google-cloud-iam-2026-06-20T182117.png
security:
- kind: authentication
  name: Google Cloud IAM Authentication
  slug: google-cloud-iam-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud IAM Domain Security
  slug: google-cloud-iam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud IAM Vulnerability Disclosure
  slug: google-cloud-iam-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-iam
tags:
- Identity and Access Management
- Google Cloud
- Identity
- Permissions
- Security
website: https://www.google.com/
---
