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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: Nevercode Agentic Access
  operation_count: 85
  slug: nevercode-agentic-access
  summary_line: 85 operations · 33 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for app previews.
  name: Nevercode App Previews API
  phrasing_intents:
  - id: ApiV3BuildsBuildIdPreviewStartPreview
    intent: Start an app preview
    question: How do I get a live preview of an app build?
  - id: ApiV3TeamsTeamIdPreviewsListTeamPreviews
    intent: List app previews for a team
    question: Which app previews exist for my team?
  - id: ApiV3PreviewsPreviewIdGetPreviewInformation
    intent: Get app preview information
    question: What's the status of an app preview?
  - id: ApiV3PreviewsPreviewIdStopPreview
    intent: Stop an app preview
    question: How do I stop a live app preview?
  - id: ApiV3PreviewsPreviewIdShareSharePreview
    intent: Share an app preview
    question: How do I share an app preview with a public link?
  - id: ApiV3SharedPreviewsSharedPreviewIdGetSharedPreview
    intent: Get a public app preview
    question: Can I open a shared app preview without logging in?
  phrasing_ops: 6
  slug: nevercode-app-previews-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for applications.
  name: Nevercode Applications API
  phrasing_intents:
  - id: ApiV3UserAppsGetApps
    intent: List my apps
    question: Which apps do I have in Codemagic?
  - id: ApiV3TeamsTeamIdAppsListTeamApps
    intent: List a team's apps
    question: What apps belong to a team?
  phrasing_ops: 2
  slug: nevercode-applications-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for billing.
  name: Nevercode Billing API
  phrasing_intents:
  - id: ApiV3TeamsTeamIdSubscriptionsSubscriptionIdPromotionCodeApplySubscriptionPromotionCode
    intent: Apply a promotion code to a subscription
    question: How do I redeem a promotion code on a team subscription?
  - id: ApiV3TeamsTeamIdSubscriptionsSubscriptionIdGetSubscription
    intent: Get a team subscription's details
    question: What plan and status does a team subscription have?
  - id: ApiV3TeamsTeamIdSubscriptionsSubscriptionIdCancelSubscription
    intent: Cancel a team subscription
    question: How do I cancel a team subscription?
  - id: ApiV3TeamsTeamIdSubscriptionsListTeamSubscriptions
    intent: List a team's subscriptions
    question: Which subscriptions does a team have?
  - id: ApiV3TeamsTeamIdSubscriptionsCreateTeamSubscription
    intent: Create a team subscription
    question: How do I subscribe a team to a plan?
  - id: ApiV3TeamsTeamIdSubscriptionsSubscriptionIdInvoicePreviewGetSubscriptionInvoicePreview
    intent: Preview a subscription's next invoice
    question: What will my next subscription invoice look like?
  - id: ApiV3TeamsTeamIdSubscriptionsSubscriptionIdInvoicesListSubscriptionInvoices
    intent: List a subscription's invoices
    question: Which invoices have been issued for a subscription?
  - id: ApiV3TeamsTeamIdSubscriptionsSubscriptionIdDefaultPaymentMethodSetSubscriptionDefaultPaymentMethod
    intent: Set a subscription's default payment method
    question: How do I make a card the default payment method for a subscription?
  phrasing_ops: 11
  slug: nevercode-billing-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for build dashboards.
  name: Nevercode Build Dashboards API
  phrasing_intents:
  - id: ApiV3DashboardsUuidGetDashboard
    intent: Get a build dashboard
    question: What does a particular build dashboard show?
  - id: ApiV3DashboardsUuidBuildsGetBuilds
    intent: List builds on a dashboard
    question: Which builds appear on a dashboard?
  phrasing_ops: 2
  slug: nevercode-build-dashboards-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for builds.
  name: Nevercode Builds API
  phrasing_intents:
  - id: ApiV3BuildsBuildIdGetBuild
    intent: Get a build's info
    question: What are the details of a specific build?
  - id: ApiV3BuildsBuildIdRemoteAccessGetBuildRemoteAccess
    intent: Get a build's remote access info
    question: How do I get remote access details for a build?
  - id: ApiV3BuildsBuildIdActionsGetBuildActions
    intent: List the actions of a build
    question: What actions ran during a build?
  - id: ApiV3TeamsTeamIdBuildsListTeamBuilds
    intent: List a team's builds
    question: Which builds has my team run?
  phrasing_ops: 4
  slug: nevercode-builds-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  conformant_ops: 2
  description: REST API endpoints for meta data.
  name: Nevercode Meta API
  phrasing_intents:
  - id: ApiV3MetaGetMeta
    intent: Get Codemagic meta information
    question: Which public IP addresses does Codemagic use?
  - id: ApiV3MetaShorebirdGetShorebirdMeta
    intent: Get Shorebird integration information
    question: What does the Shorebird integration return?
  phrasing_ops: 2
  slug: nevercode-meta-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for over-the-air updates.
  name: Nevercode Over-the-air Updates API
  phrasing_intents:
  - id: ApiV3OverTheAirUpdatesGetAccountInfo
    intent: Get my OTA account info (v3)
    question: What account info is available for the authenticated user on the over-the-air updates v3 API?
  - id: ApiV3OtaGetAccountInfo
    intent: Get my OTA account info (legacy)
    question: What account details does the legacy OTA endpoint return?
  - id: ApiV3OverTheAirUpdatesDeploymentsDeploymentIdReleasesListDeploymentReleases
    intent: List releases for an OTA deployment (v3)
    question: What releases have been pushed to an over-the-air deployment?
  - id: ApiV3OtaDeploymentsDeploymentIdReleasesListDeploymentReleases
    intent: List releases for an OTA deployment (legacy)
    question: What releases exist for an OTA deployment on the legacy path?
  - id: ApiV3OverTheAirUpdatesProjectsProjectIdDeploymentKeysListDeploymentKeys
    intent: List deployment keys for a project (v3)
    question: Which deployment keys exist for a project on the v3 API?
  - id: ApiV3OtaProjectsProjectIdDeploymentKeysListDeploymentKeys
    intent: List OTA deployment keys
    question: Which keys are set up for over-the-air updates on my project?
  - id: ApiV3OtaDeploymentsDeploymentIdUsageMetricGetDeploymentUsage
    intent: Get OTA usage stats for a deployment channel
    question: How many over-the-air updates were delivered to a deployment channel?
  - id: ApiV3OverTheAirUpdatesDeploymentsDeploymentIdUsageMetricGetDeploymentUsage
    intent: Get OTA usage stats for a deployment (v3)
    question: How many over-the-air updates were delivered to a deployment on the v3 API?
  phrasing_ops: 15
  slug: nevercode-over-the-air-updates-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for environment variables.
  name: Nevercode Secrets and Environment Vars API
  phrasing_intents:
  - id: ApiV3AppsAppIdVariableGroupsGetVariableGroups
    intent: List an app's variable groups
    question: Which variable groups are defined for my app?
  - id: ApiV3AppsAppIdVariableGroupsCreateVariableGroup
    intent: Create a variable group for an app
    question: How do I group environment variables together for an app?
  - id: ApiV3VariableGroupsVariableGroupIdVariablesGetVariables
    intent: List variables in a variable group
    question: What variables are stored in a given variable group?
  - id: ApiV3VariableGroupsVariableGroupIdVariablesBulkImport
    intent: Bulk import variables into a group
    question: How do I load many variables into a variable group at once?
  - id: ApiV3VariableGroupsVariableGroupIdGetGroup
    intent: Get a variable group's settings
    question: What are the settings of a particular variable group?
  - id: ApiV3VariableGroupsVariableGroupIdDeleteGroup
    intent: Delete a variable group and its variables
    question: How do I remove a variable group and all its variables?
  - id: ApiV3VariableGroupsVariableGroupIdUpdateGroup
    intent: Rename or change a variable group's settings
    question: Can I rename a variable group?
  - id: ApiV3VariableGroupsVariableGroupIdVariablesVariableIdGetVariable
    intent: Get one variable from a group
    question: What is the value of a single variable in a variable group?
  phrasing_ops: 12
  slug: nevercode-secrets-and-environment-vars-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for team invitations.
  name: Nevercode Team Invitations API
  phrasing_intents:
  - id: ApiV3InvitationsCodeAcceptAcceptTeamInvitation
    intent: Accept a team invitation
    question: How do I accept a team invitation I was sent?
  - id: ApiV3TeamsTeamIdInvitationsListPendingTeamInvitations
    intent: List pending team invitations
    question: Which team invitations are still open for me to accept?
  - id: ApiV3TeamsTeamIdInvitationsCreateTeamInvitation
    intent: Invite a user to a team
    question: How do I invite a teammate to my Codemagic team?
  - id: ApiV3InvitationsPublicCodeGetInvitationByCode
    intent: Look up a team invitation by code
    question: Can I check whether a team invitation code is still valid?
  - id: ApiV3TeamsTeamIdInvitationsInvitationIdRevokeTeamInvitation
    intent: Revoke a team invitation
    question: How do I withdraw a team invitation I sent?
  phrasing_ops: 5
  slug: nevercode-team-invitations-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for team members.
  name: Nevercode Team Members API
  phrasing_intents:
  - id: ApiV3UserMembershipsTeamIdLeaveTeam
    intent: Leave a team
    question: How do I leave a team I'm a member of?
  - id: ApiV3TeamsTeamIdMembersListTeamMembers
    intent: List a team's members
    question: Who are the members of a team?
  - id: ApiV3TeamsTeamIdMembershipsUserIdUpdateTeamMembership
    intent: Change a member's role
    question: How do I change a team member's role?
  - id: ApiV3TeamsTeamIdMembershipsUserIdDeleteTeamMembership
    intent: Remove a member from a team
    question: How do I remove a member from a team?
  phrasing_ops: 4
  slug: nevercode-team-members-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for teams.
  name: Nevercode Teams API
  phrasing_intents:
  - id: ApiV3SubscriptionsTeamIdFeaturesUpdateFeatures
    intent: Update a team's subscription features
    question: How do I turn on a new feature for my team's subscription?
  - id: ApiV3UserTeamsGetTeams
    intent: List teams a user belongs to
    question: Which teams is the signed-in user a member of?
  - id: ApiV3TeamsTeamIdGetTeam
    intent: Get a team's information
    question: What details are stored for a team?
  - id: ApiV3TeamsTeamIdAuditLogDownloadAuditLog
    intent: Download a team's audit log as CSV
    question: Where can I download the full audit log for a team?
  - id: ApiV3TeamsTeamIdAuditLogConnectorGetAuditLogConnector
    intent: Get a team's audit log connector settings
    question: Which AWS bucket is a team's audit log connector writing to?
  - id: ApiV3TeamsTeamIdAuditLogConnectorUpdateAuditLogConnector
    intent: Set a team's audit log connector
    question: How do I send a team's audit log events to an AWS bucket?
  - id: ApiV3TeamsTeamIdAuditLogConnectorDeleteAuditLogConnector
    intent: Remove a team's audit log connector
    question: How do I stop a team from sending audit log events to a bucket?
  phrasing_ops: 7
  slug: nevercode-teams-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for tester groups.
  name: Nevercode Tester Groups API
  phrasing_intents:
  - id: ApiV3AppsAppIdTesterGroupsGetTesterGroups
    intent: List tester groups for an app
    question: Which tester groups exist for my app?
  - id: ApiV3AppsAppIdTesterGroupsCreateTesterGroup
    intent: Create a tester group for an app
    question: How do I create a tester group for my app?
  - id: ApiV3TesterGroupsTesterGroupIdContactsListContacts
    intent: List contacts in a tester group
    question: Who are the contacts in a tester group?
  - id: ApiV3TesterGroupsTesterGroupIdContactsBulkImport
    intent: Bulk import contacts into a tester group
    question: How do I add many testers to a tester group at once?
  - id: ApiV3TesterGroupsTesterGroupIdContactsContactIdDeleteContact
    intent: Remove a contact from a tester group
    question: How do I remove one tester from a tester group?
  - id: ApiV3TesterGroupsTesterGroupIdGetGroup
    intent: Get a tester group
    question: What are the details of one tester group?
  - id: ApiV3TesterGroupsTesterGroupIdDeleteGroup
    intent: Delete a tester group
    question: How do I delete a tester group?
  - id: ApiV3TesterGroupsTesterGroupIdUpdateTesterGroup
    intent: Rename a tester group
    question: How do I rename an existing tester group?
  phrasing_ops: 8
  slug: nevercode-tester-groups-api
- baseURL: https://codemagic.io/
  baseurl_source: spec
  description: REST API endpoints for users.
  name: Nevercode Users API
  phrasing_intents:
  - id: ApiV3UserGetUser
    intent: Get my own user profile
    question: What user info is returned for the API token I'm using?
  - id: ApiV3UserPreferencesGetPreferences
    intent: Get my user preferences
    question: What preferences are saved for my user account?
  - id: ApiV3UserApiKeyGetApiKey
    intent: Get my API key
    question: Where can I see the API key I already have?
  - id: ApiV3UserApiKeyRevokeApiKey
    intent: Revoke my API key
    question: How do I revoke the API key I no longer use?
  - id: ApiV3UserTrackTrack
    intent: Track a user event
    question: Can I send a custom event from my own app?
  - id: ApiV3UserNotificationsGetNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: ApiV3UserTeamsTeamIdPermissionsGetTeamPermissions
    intent: Check my permissions in a team
    question: What can I do in a team I belong to?
  phrasing_ops: 7
  slug: nevercode-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Codemagic App Previews Applications API
  slug: open-nevercode-applications-api
- collection_type: open
  name: Codemagic App Previews Billing API
  slug: open-nevercode-billing-api
- collection_type: open
  name: Codemagic App Previews Build Dashboards API
  slug: open-nevercode-build-dashboards-api
- collection_type: open
  name: Codemagic App Previews Builds API
  slug: open-nevercode-builds-api
- collection_type: open
  name: Codemagic App Previews Meta API
  slug: open-nevercode-meta-api
- collection_type: open
  name: Codemagic App Previews Over-the-air Updates API
  slug: open-nevercode-over-the-air-updates-api
- collection_type: open
  name: Codemagic App Previews Secrets and Environment Vars API
  slug: open-nevercode-secrets-and-environment-vars-api
- collection_type: open
  name: Codemagic App Previews Team Invitations API
  slug: open-nevercode-team-invitations-api
- collection_type: open
  name: Codemagic App Previews Team Members API
  slug: open-nevercode-team-members-api
- collection_type: open
  name: Codemagic App Previews Teams API
  slug: open-nevercode-teams-api
- collection_type: open
  name: Codemagic App Previews Tester Groups API
  slug: open-nevercode-tester-groups-api
- collection_type: open
  name: Codemagic App Previews Users API
  slug: open-nevercode-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/nevercode/plans/nevercode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nevercode-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nevercode/capabilities/nevercode-capability-edges.yml
  title: Nevercode Business Capability Map
  type: CapabilityMap
  url: capabilities/nevercode-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nevercode/overlays/nevercode-codemagic-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nevercode-codemagic-rest-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nevercode/packages/nevercode-packages.yml
  title: ''
  type: Packages
  url: packages/nevercode-packages.yml
- group: build
  href: https://artifacts.apis.io/nevercode/cli/nevercode-cli.yml
  title: ''
  type: CLI
  url: cli/nevercode-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://codemagic.io/security-statement
- group: auth
  href: https://artifacts.apis.io/nevercode/security/nevercode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevercode-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nevercode/agentic-access/nevercode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nevercode-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/nevercode/llms/nevercode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevercode-llms.txt
- group: agent
  href: https://artifacts.apis.io/nevercode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nevercode/conformance/nevercode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevercode-conformance.yml
- group: design
  href: https://artifacts.apis.io/nevercode/lifecycle/nevercode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nevercode-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nevercode/mcp/nevercode-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nevercode-mcp.yml
- group: design
  href: https://artifacts.apis.io/nevercode/data-model/nevercode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nevercode-data-model.yml
- group: design
  href: https://artifacts.apis.io/nevercode/conventions/nevercode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nevercode-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nevercode/authentication/nevercode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nevercode-authentication.yml
- group: design
  href: https://artifacts.apis.io/nevercode/errors/nevercode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevercode-problem-types.yml
- group: company
  title: ''
  type: Website
  url: https://codemagic.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.codemagic.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codemagic.io
- group: docs
  title: ''
  type: APIReference
  url: https://codemagic.io/api/v3/schema
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codemagic.io/getting-started/about-codemagic/
- group: company
  title: ''
  type: Blog
  url: https://blog.codemagic.io
- group: operate
  title: ''
  type: Support
  url: https://github.com/orgs/codemagic-ci-cd/discussions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codemagic-ci-cd
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codemagic.io
- group: commercial
  title: ''
  type: Pricing
  url: https://codemagic.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://codemagic.io/signup
- group: start
  title: ''
  type: Login
  url: https://codemagic.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codemagic.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codemagic.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://codemagic.io/security-statement
- group: commercial
  href: https://artifacts.apis.io/nevercode/terms/nevercode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nevercode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nevercode/privacy/nevercode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nevercode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nevercode/compliance/nevercode-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nevercode-compliance.yml
- group: other
  href: https://artifacts.apis.io/nevercode/eligibility/nevercode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nevercode-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nevercode/data-license/nevercode-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nevercode-data-license.yml
created: '2026-07-17'
description: Codemagic (built by Nevercode, founded in Estonia) is a continuous integration and delivery (CI/CD) platform purpose-built for mobile app teams. It automates building, testing, code signing, and releasing apps across Flutter, React Native, native iOS and Android, Unity, Ionic, and .NET MAUI, and integrates with GitHub, GitLab, Bitbucket, and Azure DevOps. Its REST API (v3) exposes applications, builds, artifacts, teams, tester groups, secrets and environment variables, over-the-air updates, app previews, and billing so teams can trigger builds and manage their CI/CD pipelines programmatically.
finops:
- has_sources: true
  method: derived
  name: Nevercode Finops
  primary_unit: account
  service_category: ''
  slug: nevercode-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nevercode.png
layout: provider
modified: '2026-07-20'
name: Nevercode
nav: Providers
network: true
overview: 'Nevercode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including App Previews API, Applications API, Billing API, and 10 more. Tagged areas include Company, Continuous Integration, Continuous Delivery, CI/CD, and DevOps.


  The Nevercode catalog on APIs.io includes 1 Spectral governance ruleset.


  Nevercode''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 30 more developer resources.'
plans:
- name: Nevercode Plans Pricing
  plan_count: 8
  slug: nevercode-plans-pricing
- name: Nevercode Price Estimates
  plan_count: 0
  slug: nevercode-price-estimates
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nevercode API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 5
  slug: nevercode-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.61
  coverage:
    artifact_dirs: 38
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 55.1
    developer_ergonomics: 66.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nevercode/nevercode-2026-08-07T185044.png
security:
- kind: authentication
  name: Nevercode Authentication
  slug: nevercode-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nevercode Domain Security
  slug: nevercode-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Inspect Codemagic applications and builds
  slug: nevercode-inspect-apps-and-builds
  url: https://artifacts.apis.io/nevercode/skills/nevercode-inspect-apps-and-builds.md
- name: Manage Codemagic secrets and environment variables
  slug: nevercode-manage-secrets
  url: https://artifacts.apis.io/nevercode/skills/nevercode-manage-secrets.md
- name: Inspect Codemagic over-the-air updates
  slug: nevercode-ota-updates
  url: https://artifacts.apis.io/nevercode/skills/nevercode-ota-updates.md
slug: nevercode
tags:
- Company
- Continuous Integration
- Continuous Delivery
- CI/CD
- DevOps
- Mobile
- Flutter
- Builds
- App Distribution
- Code Signing
- Developer Tools
website: https://codemagic.io
---
