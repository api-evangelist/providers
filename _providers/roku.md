---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 2
  name: Roku Agentic Access
  operation_count: 101
  slug: roku-agentic-access
  summary_line: 101 operations · 39 acting · 2 human-in-the-loop
api_count: 27
apis:
- description: BrightScript is Roku's scripting language used to build apps for the Roku platform. The SDK provides a comprehensive component library with over 100 built-in objects covering UI, networking, media pla
  name: Roku BrightScript SDK
  slug: brightscript
- description: SceneGraph is Roku's XML-based declarative UI framework for building rich, performant channel applications. It provides node components, animations, and a scene-based architecture. SceneGraph is an on
  name: Roku SceneGraph
  slug: scenegraph
- description: Roku Search Feed is a JSON feed format that publishers ingest to expose their catalog to Roku Search. The feed provides movies, series, episodes, short-form videos, TV specials, and live feeds with lo
  name: Roku Search Feed
  slug: search-feed
- description: 'Roku Direct Publisher (RDP) feed is a JSON feed specification that allows non-technical publishers to populate channels by hosting a structured catalog of short-form videos, movies, series, episodes, '
  name: Roku Direct Publisher Feed
  slug: direct-publisher-feed
- description: Roku Analytics provides performance reporting, audience metrics, and engagement data for Roku channel publishers. Reports are accessed through the Roku Developer Dashboard rather than a public REST AP
  name: Roku Analytics
  slug: analytics
- description: APIs and patterns for implementing user sign-in and authentication within Roku channels, including device-linking ("on-device authentication") and OAuth-style flows. The framework is implemented in Br
  name: Roku Authentication Framework
  slug: authentication
- baseURL_template: http://{rokuDeviceIp}:8060
  baseurl_source: spec_template
  description: Application listing, launching, and termination
  name: Roku Apps API
  slug: roku-apps-api
- baseURL: https://apipub.roku.com/listen/transaction-service.svc
  baseurl_source: spec
  description: Billing cycle and credit management
  name: Roku Billing API
  slug: roku-billing-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The builds API from Roku — 2 operation(s) for builds.
  name: Roku Builds API
  slug: roku-builds-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The devices API from Roku — 6 operation(s) for devices.
  name: Roku Devices API
  slug: roku-devices-api
- baseURL_template: http://{rokuDeviceIp}:8060
  baseurl_source: spec_template
  description: Developer-mode diagnostics and performance counters
  name: Roku Diagnostics API
  slug: roku-diagnostics-api
- baseURL_template: http://{rokuDeviceIp}:8060
  baseurl_source: spec_template
  description: Device discovery and metadata
  name: Roku Discovery API
  slug: roku-discovery-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The groups API from Roku — 4 operation(s) for groups.
  name: Roku Groups API
  slug: roku-groups-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The healthz API from Roku — 2 operation(s) for healthz.
  name: Roku Healthz API
  slug: roku-healthz-api
- baseURL_template: http://{rokuDeviceIp}:8060
  baseurl_source: spec_template
  description: Custom input event injection
  name: Roku Input API
  slug: roku-input-api
- baseURL_template: http://{rokuDeviceIp}:8060
  baseurl_source: spec_template
  description: Simulated remote-control key injection
  name: Roku KeyPress API
  slug: roku-keypress-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The organisation-roles API from Roku — 2 operation(s) for organisation-roles.
  name: Roku Organisation Roles API
  slug: roku-organisation-roles-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The organisations API from Roku — 10 operation(s) for organisations.
  name: Roku Organisations API
  slug: roku-organisations-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The personal-access-tokens API from Roku — 4 operation(s) for personal-access-tokens.
  name: Roku Personal Access Tokens API
  slug: roku-personal-access-tokens-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The projects API from Roku — 6 operation(s) for projects.
  name: Roku Projects API
  slug: roku-projects-api
- baseURL_template: http://{rokuDeviceIp}:8060
  baseurl_source: spec_template
  description: Device, media, and TV state queries
  name: Roku Query API
  slug: roku-query-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The snapshots API from Roku — 2 operation(s) for snapshots.
  name: Roku Snapshots API
  slug: roku-snapshots-api
- baseURL: https://apipub.roku.com/listen/transaction-service.svc
  baseurl_source: spec
  description: Subscription lifecycle management
  name: Roku Subscription API
  slug: roku-subscription-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: spec
  description: The users API from Roku — 4 operation(s) for users.
  name: Roku Users API
  slug: roku-users-api
- baseURL: https://apipub.roku.com/listen/transaction-service.svc
  baseurl_source: spec
  description: Transaction and refund validation
  name: Roku Validation API
  slug: roku-validation-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: declared
  description: The Async API API from Roku, for async api.
  name: Roku Async API
  slug: roku-async-api-api
- baseURL: https://api.cloud.roku.dev
  baseurl_source: declared
  description: The Service Accounts API from Roku, for service accounts.
  name: Roku Service Accounts API
  slug: roku-service-accounts-api
artifact_total: 245
collections:
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps API
  slug: open-roku-apps-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps asyncapi API
  slug: open-roku-asyncapi-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Billing API
  slug: open-roku-billing-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps builds API
  slug: open-roku-builds-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps devices API
  slug: open-roku-devices-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Diagnostics API
  slug: open-roku-diagnostics-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Discovery API
  slug: open-roku-discovery-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps groups API
  slug: open-roku-groups-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps healthz API
  slug: open-roku-healthz-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Input API
  slug: open-roku-input-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps KeyPress API
  slug: open-roku-keypress-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps organisation-roles API
  slug: open-roku-organisation-roles-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps organisations API
  slug: open-roku-organisations-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps personal-access-tokens API
  slug: open-roku-personal-access-tokens-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps projects API
  slug: open-roku-projects-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Query API
  slug: open-roku-query-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps serviceaccounts API
  slug: open-roku-serviceaccounts-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps snapshots API
  slug: open-roku-snapshots-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Subscription API
  slug: open-roku-subscription-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps users API
  slug: open-roku-users-api
- collection_type: open
  name: Roku External Control Protocol (ECP) Apps Validation API
  slug: open-roku-validation-api
common:
- group: operate
  title: ''
  type: Support
  url: https://support.roku.com
- group: design
  href: https://artifacts.apis.io/roku/rules/roku-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/roku-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/roku/rules/roku-rules.yml
  title: ''
  type: Spectral
  url: rules/roku-rules.yml
- group: design
  href: https://artifacts.apis.io/roku/rules/roku-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/roku-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/roku/json-ld/roku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roku-context.jsonld
- group: design
  href: https://artifacts.apis.io/roku/vocabulary/roku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roku-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/roku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/roku/data-model/roku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roku-data-model.yml
- group: design
  href: https://artifacts.apis.io/roku/errors/roku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roku-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roku/conformance/roku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roku-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roku/llms/roku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roku-llms.txt
- group: auth
  href: https://artifacts.apis.io/roku/well-known/roku-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roku-security.txt
- group: agent
  href: https://artifacts.apis.io/roku/well-known/roku-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roku-well-known.yml
- group: other
  href: https://artifacts.apis.io/roku/hosts/roku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roku-hosts.yml
- group: build
  href: https://artifacts.apis.io/roku/integrations/roku-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/roku-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/roku/vendors/roku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roku-vendors.yml
- group: build
  href: https://artifacts.apis.io/roku/packages/roku-packages.yml
  title: ''
  type: SDKs
  url: packages/roku-packages.yml
- group: build
  href: https://artifacts.apis.io/roku/packages/roku-packages.yml
  title: ''
  type: Packages
  url: packages/roku-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://my.roku.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.roku.com/about/security
- group: commercial
  href: https://artifacts.apis.io/roku/plans/roku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roku/rate-limits/roku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roku/finops/roku-finops.yml
  title: ''
  type: FinOps
  url: finops/roku-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.roku.com/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rokudev/dev-doc/issues
- group: agent
  href: https://artifacts.apis.io/roku/agentic-access/roku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roku-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/roku/security/roku-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roku-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roku/security/roku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roku-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/roku/authentication/roku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roku-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roku
- group: company
  title: ''
  type: Website
  url: https://www.roku.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.roku.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.roku.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.roku.com/en-gb/docs/get-started/getting-started.md
- group: learn
  title: ''
  type: Courses
  url: https://developer.roku.com/en-gb/videos/courses
- group: company
  title: ''
  type: Blog
  url: https://blog.roku.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rokudev
- group: build
  title: Roku Developer Documentation
  type: GitHubRepository
  url: https://github.com/rokudev/dev-doc
- group: build
  title: Roku Channel Samples
  type: GitHubRepository
  url: https://github.com/rokudev/samples
- group: build
  title: roku-deploy npm Package
  type: GitHubRepository
  url: https://github.com/rokudev/roku-deploy
- group: build
  title: BrightScript Debug Protocol Wrapper
  type: GitHubRepository
  url: https://github.com/rokudev/roku-debug
- group: build
  title: VSCode BrightScript Extension
  type: GitHubRepository
  url: https://github.com/rokudev/vscode-brightscript-language
- group: build
  title: BrightScript VSCode Extension
  type: Tools
  url: https://github.com/rokudev/vscode-brightscript-language
- group: build
  title: roku-deploy CLI (npm)
  type: Tools
  url: https://github.com/rokudev/roku-deploy
- group: build
  title: Roku Automated Channel Testing (Selenium WebDriver)
  type: Tools
  url: https://github.com/rokudev/automated-channel-testing
- group: build
  title: Roku Unit Testing Framework
  type: Tools
  url: https://github.com/rokudev/unit-testing-framework
- group: build
  title: Python BrightScript Remote Debugger
  type: Tools
  url: https://github.com/rokudev/remote-debugger
- group: build
  title: Roku Sample Channels
  type: CodeExamples
  url: https://github.com/rokudev/samples
- group: build
  title: Hello World Channel
  type: CodeExamples
  url: https://github.com/rokudev/hello-world
- group: build
  title: SceneGraph Master Sample
  type: CodeExamples
  url: https://github.com/rokudev/scenegraph-master-sample
- group: build
  title: Hero Grid Channel Sample
  type: CodeExamples
  url: https://github.com/rokudev/hero-grid-channel
- group: build
  title: Standard Dialog Framework Sample
  type: CodeExamples
  url: https://github.com/rokudev/standard-dialog-framework
- group: design
  href: https://artifacts.apis.io/roku/rules/roku-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/roku-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/roku/vocabulary/roku-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/roku-vocabulary.yaml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.roku.com/published/userprivacypolicy/en/us
- group: other
  href: https://artifacts.apis.io/roku/privacy/roku-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roku-privacy-policy.yml
created: '2026-05-04'
description: Roku is the leading TV streaming platform in the U.S., Canada, and Mexico, offering a comprehensive operating system that powers smart TVs, streaming players, and audio devices. Roku provides a robust developer program for building channel apps, monetizing through Roku Pay, integrating analytics, and controlling devices via the External Control Protocol. The platform supports both BrightScript and SceneGraph frameworks for app development, and the Nabu Cloud developer cloud for managing remote test devices and channel builds.
examples:
- key_count: 2
  name: External Control Protocol Launch App Example
  slug: external-control-protocol-launch-app-example
- key_count: 1
  name: External Control Protocol Query Apps Example
  slug: external-control-protocol-query-apps-example
- key_count: 20
  name: External Control Protocol Query Device Info Example
  slug: external-control-protocol-query-device-info-example
- key_count: 2
  name: Nabu Cloud Create Device Example
  slug: nabu-cloud-create-device-example
- key_count: 1
  name: Nabu Cloud List Devices Example
  slug: nabu-cloud-list-devices-example
- key_count: 2
  name: Pay Web Services Cancel Subscription Example
  slug: pay-web-services-cancel-subscription-example
- key_count: 16
  name: Pay Web Services Validate Transaction Example
  slug: pay-web-services-validate-transaction-example
- key_count: 6
  name: Roku Direct Publisher Feed Example
  slug: roku-direct-publisher-feed-example
- key_count: 4
  name: Roku Search Feed Advanced Example
  slug: roku-search-feed-advanced-example
- key_count: 4
  name: Roku Search Feed Simple Example
  slug: roku-search-feed-simple-example
features:
- description: BrightScript and SceneGraph frameworks for building Roku TV streaming channel applications.
  name: Channel Development
- description: Local-network HTTP API (ECP) for discovery, key injection, app launching, and diagnostics.
  name: Device Control
- description: Server-to-server billing APIs for transaction validation, refunds, and subscription management.
  name: Roku Pay
- description: JSON feed ingestion path for non-technical publishers to populate Roku channels.
  name: Direct Publisher
- description: Catalog feed ingestion that surfaces publisher content in Roku Search.
  name: Search Feed
- description: Roku's developer cloud for managing remote test devices, snapshots, and builds.
  name: Nabu Cloud
- description: Transactional and subscription monetization through ChannelStore and roChannelStore components.
  name: Channel Store Monetization
- description: Roku Advertising Framework (RAF) for monetizing video content with ads.
  name: Advertising Framework
finops:
- has_sources: false
  method: generated
  name: Roku Finops
  primary_unit: ''
  service_category: API
  slug: roku-finops
  template: true
image: https://image.roku.com/ImageServer/global/favicons/favicon-32x32.png
integrations:
- description: BrightScript language extension for VSCode with debugging and side-loading.
  name: Visual Studio Code
- description: WebDriver-based automated channel testing.
  name: Selenium WebDriver
- description: roku-deploy and roku-debug published as npm packages.
  name: npm
- description: BrightScript syntax-highlighting package.
  name: Sublime Text
- description: Source-of-truth for Roku-published samples, tooling, and the dev-doc OpenAPI spec.
  name: GitHub
json_schemas:
- name: ActiveApp
  property_count: 2
  slug: external-control-protocol-active-app
- name: AppList
  property_count: 1
  slug: external-control-protocol-app-list
- name: App
  property_count: 5
  slug: external-control-protocol-app
- name: DeviceInfo
  property_count: 20
  slug: external-control-protocol-device-info
- name: MediaPlayer
  property_count: 11
  slug: external-control-protocol-media-player
- name: AgentStreamOption
  property_count: 2
  slug: nabu-cloud-agent-stream-option
- name: AWSRegion
  property_count: 0
  slug: nabu-cloud-awsregion
- name: Body_serviceaccounts-login_token
  property_count: 3
  slug: nabu-cloud-body-serviceaccounts-login-token
- name: BuildOut
  property_count: 8
  slug: nabu-cloud-build-out
- name: BuildSource
  property_count: 0
  slug: nabu-cloud-build-source
- name: DeviceCreate
  property_count: 6
  slug: nabu-cloud-device-create
- name: DeviceHistoryOut
  property_count: 17
  slug: nabu-cloud-device-history-out
- name: DeviceInstanceInfo
  property_count: 21
  slug: nabu-cloud-device-instance-info
- name: DeviceOut
  property_count: 14
  slug: nabu-cloud-device-out
- name: DeviceStart
  property_count: 7
  slug: nabu-cloud-device-start
- name: DeviceStatus
  property_count: 0
  slug: nabu-cloud-device-status
- name: DeviceType
  property_count: 0
  slug: nabu-cloud-device-type
- name: DeviceUpdate
  property_count: 5
  slug: nabu-cloud-device-update
- name: GroupAddMember
  property_count: 2
  slug: nabu-cloud-group-add-member
- name: GroupCreate
  property_count: 1
  slug: nabu-cloud-group-create
- name: GroupMemberOut
  property_count: 6
  slug: nabu-cloud-group-member-out
- name: GroupOut
  property_count: 2
  slug: nabu-cloud-group-out
- name: GroupRoleOut
  property_count: 3
  slug: nabu-cloud-group-role-out
- name: GroupUpdate
  property_count: 1
  slug: nabu-cloud-group-update
- name: IceServer
  property_count: 3
  slug: nabu-cloud-ice-server
- name: KubernetesStatus
  property_count: 0
  slug: nabu-cloud-kubernetes-status
- name: OIDCTokenResponseModel
  property_count: 6
  slug: nabu-cloud-oidctoken-response-model
- name: OrganisationMemberOut
  property_count: 4
  slug: nabu-cloud-organisation-member-out
- name: OrganisationOut
  property_count: 11
  slug: nabu-cloud-organisation-out
- name: OrganisationRegionOut
  property_count: 5
  slug: nabu-cloud-organisation-region-out
- name: OrganisationRoleOut
  property_count: 3
  slug: nabu-cloud-organisation-role-out
- name: PersonalAccessTokenCreate
  property_count: 4
  slug: nabu-cloud-personal-access-token-create
- name: PersonalAccessTokenCreated
  property_count: 2
  slug: nabu-cloud-personal-access-token-created
- name: PersonalAccessTokenOut
  property_count: 10
  slug: nabu-cloud-personal-access-token-out
- name: PersonalAccessTokenRefresh
  property_count: 1
  slug: nabu-cloud-personal-access-token-refresh
- name: PersonalAccessTokenStatus
  property_count: 0
  slug: nabu-cloud-personal-access-token-status
- name: ProjectCreate
  property_count: 8
  slug: nabu-cloud-project-create
- name: ProjectGroupAdd
  property_count: 2
  slug: nabu-cloud-project-group-add
- name: ProjectGroupOut
  property_count: 4
  slug: nabu-cloud-project-group-out
- name: ProjectGroupUpdate
  property_count: 1
  slug: nabu-cloud-project-group-update
- name: ProjectMemberAdd
  property_count: 2
  slug: nabu-cloud-project-member-add
- name: ProjectMemberOut
  property_count: 4
  slug: nabu-cloud-project-member-out
- name: ProjectOut
  property_count: 13
  slug: nabu-cloud-project-out
- name: ProjectRoleOut
  property_count: 3
  slug: nabu-cloud-project-role-out
- name: ProjectUpdate
  property_count: 8
  slug: nabu-cloud-project-update
- name: ScopeOut
  property_count: 3
  slug: nabu-cloud-scope-out
- name: SnapshotCreate
  property_count: 6
  slug: nabu-cloud-snapshot-create
- name: SnapshotOut
  property_count: 10
  slug: nabu-cloud-snapshot-out
- name: SnapshotUpdate
  property_count: 3
  slug: nabu-cloud-snapshot-update
- name: UserOut
  property_count: 4
  slug: nabu-cloud-user-out
- name: CancelSubscriptionRequest
  property_count: 5
  slug: pay-web-services-cancel-subscription-request
- name: IssueCreditRequest
  property_count: 5
  slug: pay-web-services-issue-credit-request
- name: RefundSubscriptionRequest
  property_count: 6
  slug: pay-web-services-refund-subscription-request
- name: RefundValidation
  property_count: 9
  slug: pay-web-services-refund-validation
- name: SubscriptionResult
  property_count: 6
  slug: pay-web-services-subscription-result
- name: TransactionValidation
  property_count: 16
  slug: pay-web-services-transaction-validation
- name: UpdateBillCycleRequest
  property_count: 5
  slug: pay-web-services-update-bill-cycle-request
- name: Body_serviceaccounts-login_token
  property_count: 3
  slug: roku-body-serviceaccounts-login-token
- name: BuildOut
  property_count: 8
  slug: roku-build-out
- name: DeviceCreate
  property_count: 6
  slug: roku-device-create
- name: DeviceHistoryOut
  property_count: 17
  slug: roku-device-history-out
- name: DeviceOut
  property_count: 14
  slug: roku-device-out
- name: DeviceStart
  property_count: 7
  slug: roku-device-start
- name: DeviceUpdate
  property_count: 5
  slug: roku-device-update
- name: GroupAddMember
  property_count: 2
  slug: roku-group-add-member
- name: GroupCreate
  property_count: 1
  slug: roku-group-create
- name: GroupMemberOut
  property_count: 6
  slug: roku-group-member-out
- name: GroupOut
  property_count: 2
  slug: roku-group-out
- name: GroupRoleOut
  property_count: 3
  slug: roku-group-role-out
- name: GroupUpdate
  property_count: 1
  slug: roku-group-update
- name: OIDCTokenResponseModel
  property_count: 6
  slug: roku-oidctoken-response-model
- name: OrganisationMemberOut
  property_count: 4
  slug: roku-organisation-member-out
- name: OrganisationOut
  property_count: 11
  slug: roku-organisation-out
- name: OrganisationRegionOut
  property_count: 5
  slug: roku-organisation-region-out
- name: OrganisationRoleOut
  property_count: 3
  slug: roku-organisation-role-out
- name: PersonalAccessTokenCreate
  property_count: 4
  slug: roku-personal-access-token-create
- name: PersonalAccessTokenCreated
  property_count: 2
  slug: roku-personal-access-token-created
- name: PersonalAccessTokenOut
  property_count: 10
  slug: roku-personal-access-token-out
- name: PersonalAccessTokenRefresh
  property_count: 1
  slug: roku-personal-access-token-refresh
- name: ProjectCreate
  property_count: 8
  slug: roku-project-create
- name: ProjectGroupOut
  property_count: 4
  slug: roku-project-group-out
- name: ProjectMemberAdd
  property_count: 2
  slug: roku-project-member-add
- name: ProjectMemberOut
  property_count: 4
  slug: roku-project-member-out
- name: ProjectOut
  property_count: 13
  slug: roku-project-out
- name: ProjectRoleOut
  property_count: 3
  slug: roku-project-role-out
- name: ProjectUpdate
  property_count: 8
  slug: roku-project-update
- name: ScopeOut
  property_count: 3
  slug: roku-scope-out
- name: SnapshotCreate
  property_count: 6
  slug: roku-snapshot-create
- name: SnapshotOut
  property_count: 10
  slug: roku-snapshot-out
- name: SnapshotUpdate
  property_count: 3
  slug: roku-snapshot-update
- name: UserOut
  property_count: 4
  slug: roku-user-out
- name: Search Feed
  property_count: 5
  slug: search-feed
json_structures:
- name: External Control Protocol Active App Structure
  property_count: 2
  slug: external-control-protocol-active-app-structure
- name: External Control Protocol App List Structure
  property_count: 1
  slug: external-control-protocol-app-list-structure
- name: External Control Protocol App Structure
  property_count: 5
  slug: external-control-protocol-app-structure
- name: External Control Protocol Device Info Structure
  property_count: 20
  slug: external-control-protocol-device-info-structure
- name: External Control Protocol Media Player Structure
  property_count: 11
  slug: external-control-protocol-media-player-structure
- name: Nabu Cloud Agent Stream Option Structure
  property_count: 2
  slug: nabu-cloud-agent-stream-option-structure
- name: Nabu Cloud Awsregion Structure
  property_count: 0
  slug: nabu-cloud-awsregion-structure
- name: Nabu Cloud Body Serviceaccounts Login Token Structure
  property_count: 3
  slug: nabu-cloud-body-serviceaccounts-login-token-structure
- name: Nabu Cloud Build Out Structure
  property_count: 8
  slug: nabu-cloud-build-out-structure
- name: Nabu Cloud Build Source Structure
  property_count: 0
  slug: nabu-cloud-build-source-structure
- name: Nabu Cloud Device Create Structure
  property_count: 6
  slug: nabu-cloud-device-create-structure
- name: Nabu Cloud Device History Out Structure
  property_count: 17
  slug: nabu-cloud-device-history-out-structure
- name: Nabu Cloud Device Instance Info Structure
  property_count: 21
  slug: nabu-cloud-device-instance-info-structure
- name: Nabu Cloud Device Out Structure
  property_count: 14
  slug: nabu-cloud-device-out-structure
- name: Nabu Cloud Device Start Structure
  property_count: 7
  slug: nabu-cloud-device-start-structure
- name: Nabu Cloud Device Status Structure
  property_count: 0
  slug: nabu-cloud-device-status-structure
- name: Nabu Cloud Device Type Structure
  property_count: 0
  slug: nabu-cloud-device-type-structure
- name: Nabu Cloud Device Update Structure
  property_count: 5
  slug: nabu-cloud-device-update-structure
- name: Nabu Cloud Group Add Member Structure
  property_count: 2
  slug: nabu-cloud-group-add-member-structure
- name: Nabu Cloud Group Create Structure
  property_count: 1
  slug: nabu-cloud-group-create-structure
- name: Nabu Cloud Group Member Out Structure
  property_count: 6
  slug: nabu-cloud-group-member-out-structure
- name: Nabu Cloud Group Out Structure
  property_count: 2
  slug: nabu-cloud-group-out-structure
- name: Nabu Cloud Group Role Out Structure
  property_count: 3
  slug: nabu-cloud-group-role-out-structure
- name: Nabu Cloud Group Update Structure
  property_count: 1
  slug: nabu-cloud-group-update-structure
- name: Nabu Cloud Ice Server Structure
  property_count: 3
  slug: nabu-cloud-ice-server-structure
- name: Nabu Cloud Kubernetes Status Structure
  property_count: 0
  slug: nabu-cloud-kubernetes-status-structure
- name: Nabu Cloud Oidctoken Response Model Structure
  property_count: 6
  slug: nabu-cloud-oidctoken-response-model-structure
- name: Nabu Cloud Organisation Member Out Structure
  property_count: 4
  slug: nabu-cloud-organisation-member-out-structure
- name: Nabu Cloud Organisation Out Structure
  property_count: 11
  slug: nabu-cloud-organisation-out-structure
- name: Nabu Cloud Organisation Region Out Structure
  property_count: 5
  slug: nabu-cloud-organisation-region-out-structure
- name: Nabu Cloud Organisation Role Out Structure
  property_count: 3
  slug: nabu-cloud-organisation-role-out-structure
- name: Nabu Cloud Personal Access Token Create Structure
  property_count: 4
  slug: nabu-cloud-personal-access-token-create-structure
- name: Nabu Cloud Personal Access Token Created Structure
  property_count: 2
  slug: nabu-cloud-personal-access-token-created-structure
- name: Nabu Cloud Personal Access Token Out Structure
  property_count: 10
  slug: nabu-cloud-personal-access-token-out-structure
- name: Nabu Cloud Personal Access Token Refresh Structure
  property_count: 1
  slug: nabu-cloud-personal-access-token-refresh-structure
- name: Nabu Cloud Personal Access Token Status Structure
  property_count: 0
  slug: nabu-cloud-personal-access-token-status-structure
- name: Nabu Cloud Project Create Structure
  property_count: 8
  slug: nabu-cloud-project-create-structure
- name: Nabu Cloud Project Group Add Structure
  property_count: 2
  slug: nabu-cloud-project-group-add-structure
- name: Nabu Cloud Project Group Out Structure
  property_count: 4
  slug: nabu-cloud-project-group-out-structure
- name: Nabu Cloud Project Group Update Structure
  property_count: 1
  slug: nabu-cloud-project-group-update-structure
- name: Nabu Cloud Project Member Add Structure
  property_count: 2
  slug: nabu-cloud-project-member-add-structure
- name: Nabu Cloud Project Member Out Structure
  property_count: 4
  slug: nabu-cloud-project-member-out-structure
- name: Nabu Cloud Project Out Structure
  property_count: 13
  slug: nabu-cloud-project-out-structure
- name: Nabu Cloud Project Role Out Structure
  property_count: 3
  slug: nabu-cloud-project-role-out-structure
- name: Nabu Cloud Project Update Structure
  property_count: 8
  slug: nabu-cloud-project-update-structure
- name: Nabu Cloud Scope Out Structure
  property_count: 3
  slug: nabu-cloud-scope-out-structure
- name: Nabu Cloud Snapshot Create Structure
  property_count: 6
  slug: nabu-cloud-snapshot-create-structure
- name: Nabu Cloud Snapshot Out Structure
  property_count: 10
  slug: nabu-cloud-snapshot-out-structure
- name: Nabu Cloud Snapshot Update Structure
  property_count: 3
  slug: nabu-cloud-snapshot-update-structure
- name: Nabu Cloud User Out Structure
  property_count: 4
  slug: nabu-cloud-user-out-structure
- name: Pay Web Services Cancel Subscription Request Structure
  property_count: 5
  slug: pay-web-services-cancel-subscription-request-structure
- name: Pay Web Services Issue Credit Request Structure
  property_count: 5
  slug: pay-web-services-issue-credit-request-structure
- name: Pay Web Services Refund Subscription Request Structure
  property_count: 6
  slug: pay-web-services-refund-subscription-request-structure
- name: Pay Web Services Refund Validation Structure
  property_count: 9
  slug: pay-web-services-refund-validation-structure
- name: Pay Web Services Subscription Result Structure
  property_count: 6
  slug: pay-web-services-subscription-result-structure
- name: Pay Web Services Transaction Validation Structure
  property_count: 16
  slug: pay-web-services-transaction-validation-structure
- name: Pay Web Services Update Bill Cycle Request Structure
  property_count: 5
  slug: pay-web-services-update-bill-cycle-request-structure
- name: Roku Search Feed Structure
  property_count: 5
  slug: roku-search-feed-structure
jsonld:
- class_count: 60
  name: Roku Context
  property_count: 160
  slug: roku-context
- class_count: 5
  name: Roku External Control Protocol Context
  property_count: 53
  slug: roku-external-control-protocol-context
- class_count: 39
  name: Roku Nabu Cloud Context
  property_count: 97
  slug: roku-nabu-cloud-context
- class_count: 7
  name: Roku Pay Web Services Context
  property_count: 26
  slug: roku-pay-web-services-context
- class_count: 0
  name: Roku Search Feed Context
  property_count: 36
  slug: roku-search-feed-context
layout: provider
modified: '2026-10-06'
name: Roku
nav: Providers
network: true
overview: 'Roku is listed with 27 APIs on the [APIs.io](https://apis.io/) network, including Apps API, Billing API, Builds API, and 24 more. Tagged areas include Streaming, Television, Media, Entertainment, and Connected TV.


  The Roku catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Roku''s developer surface includes support, signup flow, engineering blog, authentication, documentation, getting-started guide, tooling, and 49 more developer resources.'
plans:
- name: Roku Plans Pricing
  plan_count: 1
  slug: roku-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Roku Rate Limits
  slug: roku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Roku — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 3
  slug: roku-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Roku API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 11
  slug: roku-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Roku API Rules
  rule_count: 32
  severity_counts:
    error: 8
    hint: 0
    info: 7
    warn: 17
  slug: roku-spectral-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.46
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 55.5
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 45.8
      total: 24
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/roku/roku-2026-06-20T193206.png
security:
- kind: authentication
  name: Roku Authentication
  slug: roku-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Roku Domain Security
  slug: roku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Roku Vulnerability Disclosure
  slug: roku-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: roku-create-group-with-members
  slug: roku-create-group-with-members
  url: https://artifacts.apis.io/roku/skills/roku-create-group-with-members.md
- name: roku-create-project-with-members
  slug: roku-create-project-with-members
  url: https://artifacts.apis.io/roku/skills/roku-create-project-with-members.md
- name: roku-launch-app
  slug: roku-launch-app
  url: https://artifacts.apis.io/roku/skills/roku-launch-app.md
slug: roku
tags:
- Streaming
- Television
- Media
- Entertainment
- Connected TV
- Consumer Electronics
use_cases:
- description: Build full-screen TV streaming channels with BrightScript/SceneGraph and ship to the Roku Channel Store.
  name: Streaming Channel Development
- description: Monetize video content with recurring subscriptions managed by Roku Pay.
  name: Subscription Video On Demand
- description: Monetize individual movie/episode purchases via the Channel Store and Roku Pay.
  name: Transactional Video On Demand
- description: Free streaming with the Roku Advertising Framework.
  name: Free Ad-Supported Streaming TV
- description: Build mobile or hub-based remote-control apps that drive Roku devices via ECP.
  name: TV Remote and Home Automation
- description: Run channel certification tests on remote Roku test devices in Nabu Cloud.
  name: Automated Channel Testing
website: https://www.roku.com
---
