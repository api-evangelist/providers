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
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 1
  name: Synack Agentic Access
  operation_count: 144
  slug: synack-agentic-access
  summary_line: 144 operations · 76 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://client.synack.com/api/assessment
  baseurl_source: contract
  description: Users assigned to an Assessment Group, with their roles.
  name: Synack Assessment Groups API
  phrasing_intents:
  - id: listAssessmentGroupMembers
    intent: List members of an assessment group
    question: Who is assigned to an assessment group and when did they join?
  - id: batchAddAssessmentGroupMembers
    intent: Add users to an assessment group
    question: How do I add several researchers to an assessment group at once?
  - id: batchRemoveAssessmentGroupMembers
    intent: Remove users from an assessment group
    question: Can I remove several researchers from an assessment group in one request?
  - id: getAssessmentGroups
    intent: List assessment groups
    question: Which assessment groups exist in Synack?
  - id: getAssessmentGroup
    intent: Get an assessment group
    question: What are the details of one assessment group?
  phrasing_ops: 5
  slug: synack-assessment-groups-api
- baseURL: https://client.synack.com/api/assessment
  baseurl_source: contract
  description: Lifecycle state transitions for an individual assessment.
  name: Synack Assessment Lifecycle API
  phrasing_intents:
  - id: pauseAssessment
    intent: Pause an assessment
    question: How do I pause a vulnerability assessment that is in progress?
  - id: resumeAssessment
    intent: Resume a paused assessment
    question: How do I restart a paused assessment?
  phrasing_ops: 2
  slug: synack-assessment-lifecycle-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Assets are associated with listings.
  name: Synack Assessments API
  phrasing_intents:
  - id: putListingAsset
    intent: Add or replace an asset on a listing
    question: How do I put an asset on a listing so it is in scope?
  - id: deleteListingAsset
    intent: Remove an asset from a listing
    question: How do I take one asset off a listing?
  - id: patchListingAssets
    intent: Add or remove several assets on a listing at once
    question: Can I add and remove multiple assets on a listing in a single patch request?
  - id: deleteListingAssets
    intent: Remove all assets from a listing
    question: How do I clear every asset off a listing?
  - id: patchListingGateways
    intent: Add or remove a gateway from a listing
    question: How do I attach a Launchpoint gateway to a listing?
  - id: putListingAssetsResetScopeRules
    intent: Reset all asset scope rules to default
    question: How do I reset every asset on a listing back to default scope rules?
  - id: getAssessments
    intent: List assessments for my organization
    question: Which assessments exist for my organization?
  - id: getAssessment
    intent: Get one assessment
    question: What are the details of a specific assessment?
  phrasing_ops: 13
  slug: synack-assessments-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Relationships between assets.
  name: Synack Asset Relationships API
  phrasing_intents:
  - id: postAssetRelationship
    intent: Link two assets together
    question: How do I record that two assets are related?
  - id: patchAssetRelationship
    intent: Update an asset relationship
    question: How do I change when an asset relationship started or ended?
  - id: deleteAssetRelationship
    intent: Delete an asset relationship
    question: How do I unlink two assets?
  phrasing_ops: 3
  slug: synack-asset-relationships-api
- baseURL: https://client.synack.com/api/streaming
  baseurl_source: contract
  description: The assetproviders API from Synack — 1 operation(s) for assetproviders.
  name: Synack Assetproviders API
  phrasing_intents:
  - id: getAssetProviders
    intent: List asset providers for an organization
    question: Which asset providers are set up for my organization?
  phrasing_ops: 1
  slug: synack-assetproviders-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Assets managed by Synack.
  name: Synack Assets API
  phrasing_intents:
  - id: postAssetBulk
    intent: Bulk create assets in an organization
    question: How do I add many assets to my organization in one request?
  - id: bulkUpdateAssetLifecycleState
    intent: Bulk change the lifecycle state of assets
    question: Can I move many assets to a new lifecycle state at once?
  - id: bulkUpdateAssetCriticality
    intent: Bulk change the criticality of assets
    question: Can I raise the criticality of many assets in one call?
  - id: getAssets
    intent: List assets across organizations
    question: Which assets does my organization have in Synack?
  - id: postAsset
    intent: Create one asset
    question: How do I add a single host, cloud or web asset?
  - id: getWHOIS
    intent: Get WHOIS data for an asset
    question: What WHOIS data is recorded for a given asset?
  - id: putWHOIS
    intent: Add WHOIS data to an asset
    question: How do I add WHOIS results to an asset?
  - id: getAsset
    intent: Get one asset
    question: What are the details of a single asset?
  phrasing_ops: 28
  slug: synack-assets-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Operations related to comments
  name: Synack Comments API
  phrasing_intents:
  - id: getVulnerabilityComments
    intent: List comments on a vulnerability
    question: What comments have been left on a vulnerability?
  - id: createVulnerabilityComment
    intent: Comment on a vulnerability
    question: How do I add a comment to a vulnerability?
  phrasing_ops: 2
  slug: synack-comments-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Credentials are restricted to authorized users.
  name: Synack Credentials API
  phrasing_intents:
  - id: patchUserRoleCredential
    intent: Update a user-role credential
    question: How do I change the status or sharing setting of a user-role credential?
  - id: putUserRoleCredentialUser
    intent: Assign a user to a credential
    question: How do I give a user access to a user-role credential?
  - id: deleteUserRoleCredentialUser
    intent: Remove a user from a credential
    question: How do I revoke a user's access to a credential?
  phrasing_ops: 3
  slug: synack-credentials-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: The external-relationships API from Synack — 2 operation(s) for external-relationships.
  name: Synack External Relationships API
  phrasing_intents:
  - id: postExternalRelationship
    intent: Link an asset to an external service
    question: How do I record that my asset is connected to an external service?
  - id: patchExternalRelationship
    intent: Update an external relationship
    question: Can I extend or shorten an existing external relationship?
  - id: deleteExternalRelationship
    intent: Delete an external relationship
    question: How do I remove a relationship between an asset and an external service?
  phrasing_ops: 3
  slug: synack-external-relationships-api
- baseURL: https://client.synack.com/api/streaming
  baseurl_source: contract
  description: The health API from Synack — 1 operation(s) for health.
  name: Synack Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check service health
    question: Is the streaming service up and responding?
  phrasing_ops: 1
  slug: synack-health-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Host assets.
  name: Synack Hosts API
  phrasing_intents:
  - id: putHostPort
    intent: Add or update a port on a host asset
    question: How do I record a service running on a port of a host asset?
  - id: patchHostPort
    intent: Update a port on a host asset
    question: Can I change the observed state of a port on a host?
  - id: deleteHostPort
    intent: Remove a port from a host asset
    question: How do I remove a port from a host asset?
  - id: getScopeRules
    intent: List scope rules for an asset
    question: Which ports are in scope for a host asset?
  - id: postScopeRule
    intent: Add a scope rule to an asset
    question: How do I add a scope rule to a web application asset?
  - id: getScopeRule
    intent: Get a scope rule
    question: What does a particular scope rule say?
  - id: patchScopeRule
    intent: Update a scope rule
    question: Can I change the scope of an existing scope rule?
  - id: deleteScopeRule
    intent: Delete a scope rule
    question: How do I remove a scope rule from an asset?
  phrasing_ops: 8
  slug: synack-hosts-api
- baseURL: https://client.synack.com/api/tasks
  baseurl_source: contract
  description: Access mission information.
  name: Synack Missions API
  phrasing_intents:
  - id: GetCampaigns
    intent: Search campaigns (groups of missions)
    question: Which bug bounty campaigns are available to me?
  - id: GetCampaignByID
    intent: Get a campaign by ID
    question: What are the details of one campaign?
  - id: GetCampaignsStats
    intent: Get campaign stats by status
    question: How many campaigns are in each status across my organizations?
  - id: GetTasks
    intent: Search missions (tasks)
    question: Which missions are available to me right now?
  phrasing_ops: 4
  slug: synack-missions-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Operations related to patch verifications
  name: Synack Patch Verifications API
  phrasing_intents:
  - id: getVulnerabilityPatchVerifications
    intent: List patch verification requests for a vulnerability
    question: What patch verification requests exist for a vulnerability?
  - id: createVulnerabilityPatchVerification
    intent: Request patch verification for a vulnerability
    question: How do I ask the vendor to verify a patch for a vulnerability?
  phrasing_ops: 2
  slug: synack-patch-verifications-api
- baseURL: https://client.synack.com/api/asset-discovery
  baseurl_source: contract
  description: Collections of seeds associated with a listing.
  name: Synack Seeds API
  phrasing_intents:
  - id: getSeedGroups
    intent: List seed groups
    question: Which seed groups exist in my organization?
  - id: postSeedGroup
    intent: Create a seed group
    question: How do I start a new seed group?
  - id: getSeedGroup
    intent: Get a seed group
    question: What seeds are in a particular seed group?
  - id: patchSeedGroup
    intent: Update a seed group
    question: Can I change the name of a seed group?
  - id: deleteSeedGroup
    intent: Delete a seed group
    question: What happens to assets when I delete a seed group?
  - id: getSeeds
    intent: Search and filter seeds in a seed group
    question: Which seeds in a seed group match a name search?
  - id: postSeed
    intent: Add a seed to a seed group
    question: How do I add a new seed to a seed group?
  - id: getSeed
    intent: Get a seed
    question: What are the details of one seed?
  phrasing_ops: 10
  slug: synack-seeds-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Operations related to suspected vulnerabilities
  name: Synack Suspected Vulnerabilities API
  phrasing_intents:
  - id: updateSuspectedVulnerability
    intent: Change a suspected vulnerability's status
    question: How do I mark a suspected vulnerability as qualified or not vulnerable?
  - id: getAssetSuspectedVulnerabilities
    intent: List suspected vulnerabilities on an asset
    question: Which suspected vulnerabilities have been found on a particular asset?
  - id: getSuspectedVulnerabilities
    intent: List an organization's suspected vulnerabilities
    question: What suspected vulnerabilities has my organization found?
  - id: postSuspectedVulnerabilities
    intent: Add suspected vulnerabilities to an organization
    question: How do I add new suspected vulnerabilities to an organization?
  - id: getSuspectedVulnerability
    intent: Get one suspected vulnerability
    question: What details are stored for a single suspected vulnerability?
  phrasing_ops: 5
  slug: synack-suspected-vulnerabilities-api
- baseURL: https://client.synack.com/api/asset-discovery
  baseurl_source: contract
  description: Tags applied to seeds and seed groups.
  name: Synack Tags API
  phrasing_intents:
  - id: updateSeedGroupTags
    intent: Add or remove tags on a seed group
    question: How do I tag a whole seed group with new labels?
  - id: getVulnerabilityTags
    intent: List vulnerability tags
    question: What vulnerability tags are available for labeling findings?
  - id: createVulnerabilityTag
    intent: Create a vulnerability tag
    question: How do I create a new tag for categorizing vulnerabilities?
  - id: updateVulnerabilityTag
    intent: Rename a vulnerability tag
    question: Can I rename an existing vulnerability tag?
  - id: deleteVulnerabilityTag
    intent: Delete a vulnerability tag
    question: How do I delete a vulnerability tag?
  - id: getV1AssessmentTags
    intent: List assessment tags
    question: Which tags are used on assessments in my organization?
  - id: postV1AssessmentTags
    intent: Tag an assessment with a new tag
    question: How do I tag a specific assessment with a new tag?
  - id: putV1AssessmentTagsById
    intent: Rename an assessment tag
    question: Can I rename an assessment tag?
  phrasing_ops: 14
  slug: synack-tags-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Operations related to security tests
  name: Synack Tests API
  phrasing_intents:
  - id: getAssessmentTests
    intent: List the tests on an assessment
    question: What tests are attached to an assessment?
  - id: approveTest
    intent: Approve a test on an assessment
    question: How does a super admin move a test from Admin Review to Synack Review?
  - id: rejectTest
    intent: Reject a test on an assessment
    question: How does a super admin send a test back to draft?
  - id: createAssessmentTest
    intent: Create a test for an assessment
    question: How do I add a new test to an assessment?
  - id: getAssetListingsTestsLatest
    intent: Get the latest test statuses for an asset
    question: Which tests are the latest for an asset listing?
  phrasing_ops: 5
  slug: synack-tests-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Users of credentials.
  name: Synack Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user's profile
    question: Which user am I authenticated as?
  - id: getV1Users
    intent: List organization members and admins
    question: Who are the members and admins in my organization?
  - id: postV1Users
    intent: Add a new member or admin
    question: How do I add a new member to my organization?
  - id: getV1UsersById
    intent: Get a user's account details
    question: What are the details of a specific user account?
  - id: putV1UsersById
    intent: Reactivate a user or change admin status
    question: How do I unban a user who was removed?
  - id: deleteV1UsersById
    intent: Ban or delete a user account
    question: How do I remove a user from my organization?
  phrasing_ops: 6
  slug: synack-users-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Operations related to security vulnerabilities
  name: Synack Vulnerabilities API
  phrasing_intents:
  - id: getVulnerabilities
    intent: List vulnerabilities
    question: What vulnerabilities does Synack have across my organization?
  - id: getVulnerability
    intent: Get a vulnerability
    question: What are the details of one vulnerability?
  - id: updateVulnerability
    intent: Change a vulnerability's status or tags
    question: How do I close a vulnerability by changing its status?
  - id: getAssetVulnerabilities
    intent: List exploitable vulnerabilities on an asset
    question: Which exploitable vulnerabilities affect a specific asset?
  - id: getTopCISACVEs
    intent: List top CISA known-exploitable vulnerabilities
    question: What are the top CISA-known-exploitable vulnerabilities in my organization?
  phrasing_ops: 5
  slug: synack-vulnerabilities-api
- baseURL: https://api.synack.com
  baseurl_source: declared
  description: Operations related to vulnerability statuses
  name: Synack Vulnerability Statuses API
  phrasing_intents:
  - id: getVulnerabilityStatuses
    intent: List vulnerability statuses
    question: What vulnerability statuses can I set on a finding?
  phrasing_ops: 1
  slug: synack-vulnerability-statuses-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Mobile application assets.
  name: Synack Mobile Apps API
  phrasing_intents:
  - id: getAssetScript
    intent: Get an asset script
    question: How do I fetch the script data for an asset script?
  - id: deleteAssetScript
    intent: Delete an asset script
    question: How do I remove a script from an asset?
  - id: patchAssetScript
    intent: Update an asset script's status
    question: How do I mark an asset script as invalid with an error message?
  - id: getAssetScriptData
    intent: Get the script data of an asset script
    question: Where do I download the actual script file for an asset script?
  - id: putApplicationBinary
    intent: Upload or replace an app binary
    question: How do I upload a new version of an application binary?
  - id: deleteApplicationBinary
    intent: Delete an app binary
    question: How do I remove an old version of an application binary?
  - id: getUserRoles
    intent: List user roles on an app
    question: Who has roles on a mobile or web application asset?
  - id: postUserRole
    intent: Add a user role to an app
    question: How do I add a new role to a mobile or web application?
  phrasing_ops: 18
  slug: synack-mobile-apps-api
- baseURL: https://client.synack.com/api/asset
  baseurl_source: contract
  description: Web application assets.
  name: Synack Web Apps API
  phrasing_intents:
  - id: getAssetScripts
    intent: List scripts on a mobile or web app asset
    question: Which scripts are attached to a mobile or web app asset?
  - id: postAssetScript
    intent: Add a script to a mobile or web app asset
    question: How do I add a new script to a mobile app asset?
  - id: getAssetCredentials
    intent: List credentials on a web app asset
    question: What credentials are stored on a web app asset?
  - id: getWebApps
    intent: List a listing's web apps
    question: Which web apps are configured for a TarantulaBurp scan listing?
  - id: getWebApp
    intent: Get a web app with its settings
    question: What HTTPing settings and scope rules does a web app have?
  phrasing_ops: 5
  slug: synack-web-apps-api
artifact_total: 62
collections:
- collection_type: open
  name: Assessment Service Assessment Groups API
  slug: open-synack-assessment-groups-api
- collection_type: open
  name: Assessment Service Assessment Groups Assessment Lifecycle API
  slug: open-synack-assessment-lifecycle-api
- collection_type: open
  name: Assessment Service Assessment Groups Assessments API
  slug: open-synack-assessments-api
- collection_type: open
  name: Assessment Service Assessment Groups asset-relationships API
  slug: open-synack-asset-relationships-api
- collection_type: open
  name: Assessment Service Assessment Groups assetproviders API
  slug: open-synack-assetproviders-api
- collection_type: open
  name: Assessment Service Assessment Groups Assets API
  slug: open-synack-assets-api
- collection_type: open
  name: Assessment Service Assessment Groups cloudaccounts API
  slug: open-synack-cloudaccounts-api
- collection_type: open
  name: Assessment Service Assessment Groups Comments API
  slug: open-synack-comments-api
- collection_type: open
  name: Assessment Service Assessment Groups credentials API
  slug: open-synack-credentials-api
- collection_type: open
  name: Assessment Service Assessment Groups external-relationships API
  slug: open-synack-external-relationships-api
- collection_type: open
  name: Assessment Service Assessment Groups health API
  slug: open-synack-health-api
- collection_type: open
  name: Assessment Service Assessment Groups Hosts API
  slug: open-synack-hosts-api
- collection_type: open
  name: Assessment Service Assessment Groups Missions API
  slug: open-synack-missions-api
- collection_type: open
  name: Assessment Service Assessment Groups mobileapps API
  slug: open-synack-mobileapps-api
- collection_type: open
  name: Assessment Service Assessment Groups networks API
  slug: open-synack-networks-api
- collection_type: open
  name: Assessment Service Assessment Groups Patch Verifications API
  slug: open-synack-patch-verifications-api
- collection_type: open
  name: Assessment Service Assessment Groups ports API
  slug: open-synack-ports-api
- collection_type: open
  name: Assessment Service Assessment Groups scoperules API
  slug: open-synack-scoperules-api
- collection_type: open
  name: Assessment Service Assessment Groups scripts API
  slug: open-synack-scripts-api
- collection_type: open
  name: Assessment Service Assessment Groups Seeds API
  slug: open-synack-seeds-api
- collection_type: open
  name: Assessment Service Assessment Groups Suspected Vulnerabilities API
  slug: open-synack-suspected-vulnerabilities-api
- collection_type: open
  name: Assessment Service Assessment Groups Tags API
  slug: open-synack-tags-api
- collection_type: open
  name: Assessment Service Assessment Groups Tests API
  slug: open-synack-tests-api
- collection_type: open
  name: Assessment Service Assessment Groups userroles API
  slug: open-synack-userroles-api
- collection_type: open
  name: Assessment Service Assessment Groups users API
  slug: open-synack-users-api
- collection_type: open
  name: Assessment Service Assessment Groups Vulnerabilities API
  slug: open-synack-vulnerabilities-api
- collection_type: open
  name: Assessment Service Assessment Groups Vulnerability Statuses API
  slug: open-synack-vulnerability-statuses-api
- collection_type: open
  name: Assessment Service Assessment Groups webapps API
  slug: open-synack-webapps-api
common:
- group: commercial
  href: https://artifacts.apis.io/synack/plans/synack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synack-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.synack.com/feed/
- group: other
  href: https://artifacts.apis.io/synack/capabilities/synack-capability-edges.yml
  title: Synack Business Capability Map
  type: CapabilityMap
  url: capabilities/synack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/synack/overlays/synack-assessment-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/synack-assessment-v1-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.synack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.synack.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synack.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.synack.com/
- group: auth
  href: https://artifacts.apis.io/synack/authentication/synack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synack/scopes/synack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/synack-scopes.yml
- group: design
  href: https://artifacts.apis.io/synack/errors/synack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synack/conventions/synack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synack-conventions.yml
- group: design
  href: https://artifacts.apis.io/synack/data-model/synack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synack-data-model.yml
- group: design
  href: https://artifacts.apis.io/synack/lifecycle/synack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/synack/conformance/synack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synack-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.synack.com/
- group: auth
  href: https://artifacts.apis.io/synack/security/synack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/synack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/synack/security/synack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/synack-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.synack.com/vdp/synack/
- group: auth
  href: https://artifacts.apis.io/synack/security/synack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synack-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/synack/mcp/synack-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/synack-mcp.yml
- group: agent
  href: https://artifacts.apis.io/synack/agentic-access/synack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synack-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/synack/llms/synack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synack-llms.txt
- group: build
  href: https://artifacts.apis.io/synack/packages/synack-packages.yml
  title: ''
  type: Packages
  url: packages/synack-packages.yml
- group: agent
  href: https://artifacts.apis.io/synack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synack
- group: company
  title: ''
  type: Blog
  url: https://www.synack.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.synack.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://login.synack.com/
- group: start
  title: ''
  type: Login
  url: https://login.synack.com/
- group: operate
  title: ''
  type: Support
  url: https://www.synack.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synack.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synack.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.synack.com/
- group: commercial
  href: https://artifacts.apis.io/synack/terms/synack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synack/privacy/synack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synack/compliance/synack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/synack-compliance.yml
- group: other
  href: https://artifacts.apis.io/synack/eligibility/synack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/synack/ai-preferences/synack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/synack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/synack/data-license/synack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synack-data-license.yml
created: '2026-07-17'
description: Synack is a crowdsourced security testing platform that pairs the Synack Red Team — a global community of vetted security researchers — with AI-enabled attack-surface discovery to deliver continuous penetration testing, vulnerability management, and compliance-grade assessments. The Synack Enterprise API exposes assessments, assets, asset discovery (seed groups and seeds), vulnerabilities and suspected vulnerabilities, missions and campaigns, tagging, tests, users, and streaming analytics across nine REST services, secured with OAuth2 scopes and JWT bearer tokens.
finops:
- has_sources: true
  method: derived
  name: Synack Finops
  primary_unit: pentest
  service_category: ''
  slug: synack-finops
  template: false
image: https://www.synack.com/wp-content/uploads/2024/08/synack-meta-card-home-page-PTaaS-1.jpg
layout: provider
modified: '2026-10-06'
name: Synack
nav: Providers
network: true
overview: 'Synack publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Assessment Groups API, Assessment Lifecycle API, Assessments API, and 19 more. Tagged areas include Company, Security, Penetration Testing, Vulnerability Management, and Attack Surface Management.


  The Synack catalog on APIs.io includes 1 Spectral governance ruleset.


  Synack''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Synack Plans Pricing
  plan_count: 4
  slug: synack-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Synack API Rules
  rule_count: 67
  severity_counts:
    error: 38
    hint: 0
    info: 8
    warn: 21
  slug: synack-rules
scopes:
- name: Synack Scopes
  scope_count: 21
  slug: synack-scopes
  summary_line: 21 scopes · implicit
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.07
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 65.7
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 68.2
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/synack/synack-2026-08-17T082224.png
security:
- kind: authentication
  name: Synack Authentication
  slug: synack-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Synack Domain Security
  slug: synack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Synack Vulnerability Disclosure
  slug: synack-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Synack Trust Center
  slug: synack-trust-center
  summary_line: ISO 27001:2022, FedRAMP Moderate, TX-RAMP Level 2, IASME Cyber Essentials, CREST, Privacy Shield
skill_count: 3
skills:
- name: Discover and inventory Synack assets
  slug: synack-discover-and-inventory-assets
  url: https://artifacts.apis.io/synack/skills/synack-discover-and-inventory-assets.md
- name: Manage Synack assessment lifecycle
  slug: synack-manage-assessment-lifecycle
  url: https://artifacts.apis.io/synack/skills/synack-manage-assessment-lifecycle.md
- name: Triage Synack vulnerabilities
  slug: synack-triage-vulnerabilities
  url: https://artifacts.apis.io/synack/skills/synack-triage-vulnerabilities.md
slug: synack
tags:
- Company
- Security
- Penetration Testing
- Vulnerability Management
- Attack Surface Management
- Crowdsourced Security
- Compliance
website: https://www.synack.com/
---
