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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 181
  human_in_the_loop: 2
  name: Bitrise Agentic Access
  operation_count: 338
  slug: bitrise-io-agentic-access
  summary_line: 338 operations · 181 acting · 2 human-in-the-loop
api_count: 6
apis:
- description: 'Experimental REST API for Remote Dev Environments: manage sessions, templates, saved inputs, warm pools, device sessions and preview links, and report workspace session usage. Bitrise warns that endpo'
  name: Bitrise Remote Dev Environments API
  slug: bitrise-remote-dev-environments-api
- description: 'Hosted Model Context Protocol server that lets AI agents manage Bitrise apps, builds, artifacts, pipelines, workspaces, release management, CodePush and store releases. Authenticates via MCP OAuth or '
  name: Bitrise MCP Server
  slug: bitrise-mcp-server
- description: 'Hosted MCP server for creating and driving Bitrise Remote Dev Environments from AI agents: sessions, shell commands, file transfer, device sessions and GUI automation. Sign-in is by browser OAuth on t'
  name: Bitrise Dev Environments MCP Server
  slug: bitrise-dev-environments-mcp-server
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The activity API from Bitrise, for activity.
  name: Bitrise Activity API
  slug: bitrise-io-activity-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The android-keystore-file API from Bitrise, for android-keystore-file.
  name: Bitrise Android Keystore File API
  slug: bitrise-io-android-keystore-file-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The app-setup API from Bitrise, for app-setup.
  name: Bitrise App Setup API
  slug: bitrise-io-app-setup-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions API
  slug: bitrise-io-app-versions-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Apple App Store Release API
  slug: bitrise-io-app-versions-apple-app-store-release-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Apple App Store review API
  slug: bitrise-io-app-versions-apple-app-store-review-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Approvals API
  slug: bitrise-io-app-versions-approvals-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Event History API
  slug: bitrise-io-app-versions-event-history-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Google Play Store Release API
  slug: bitrise-io-app-versions-google-play-store-release-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Release Candidate API
  slug: bitrise-io-app-versions-release-candidate-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise App Versions - Store Beta Distribution API
  slug: bitrise-io-app-versions-store-beta-distribution-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The apple-api-credentials API from Bitrise, for apple-api-credentials.
  name: Bitrise Apple API Credentials API
  slug: bitrise-io-apple-api-credentials-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Apple App Store API
  slug: bitrise-io-apple-app-store-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The application API from Bitrise, for application.
  name: Bitrise Application API
  slug: bitrise-io-application-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Apps API
  slug: bitrise-io-apps-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The build-artifact API from Bitrise, for build-artifact.
  name: Bitrise Build Artifact API
  slug: bitrise-io-build-artifact-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The build-certificate API from Bitrise, for build-certificate.
  name: Bitrise Build Certificate API
  slug: bitrise-io-build-certificate-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Build Distributions - Tester Groups API
  slug: bitrise-io-build-distributions-tester-groups-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Build Distributions - Testers API
  slug: bitrise-io-build-distributions-testers-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The build-request API from Bitrise, for build-request.
  name: Bitrise Build Request API
  slug: bitrise-io-build-request-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The builds API from Bitrise, for builds.
  name: Bitrise Builds API
  slug: bitrise-io-builds-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise CodePush - Deployments API
  slug: bitrise-io-codepush-deployments-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise CodePush - Management API
  slug: bitrise-io-codepush-management-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise CodePush - Metrics API
  slug: bitrise-io-codepush-metrics-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: DEPRECATED
  name: Bitrise CodePush - Packages API
  slug: bitrise-io-codepush-packages-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise CodePush - Signing Keys API
  slug: bitrise-io-codepush-signing-keys-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise CodePush - Updates API
  slug: bitrise-io-codepush-updates-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The configuration API from Bitrise, for configuration.
  name: Bitrise Configuration API
  slug: bitrise-io-configuration-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Connected Apps API
  slug: bitrise-io-connected-apps-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Connected Apps - Public Assets API
  slug: bitrise-io-connected-apps-public-assets-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Deployments API
  slug: bitrise-io-deployments-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The generic-project-file API from Bitrise, for generic-project-file.
  name: Bitrise Generic Project File API
  slug: bitrise-io-generic-project-file-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The google-service-credentials API from Bitrise, for google-service-credentials.
  name: Bitrise Google Service Credentials API
  slug: bitrise-io-google-service-credentials-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The groups API from Bitrise, for groups.
  name: Bitrise Groups API
  slug: bitrise-io-groups-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Installable Artifacts API
  slug: bitrise-io-installable-artifacts-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Installable Artifacts - What To Test API
  slug: bitrise-io-installable-artifacts-what-to-test-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The key-value-cache API from Bitrise, for key-value-cache.
  name: Bitrise Key Value Cache API
  slug: bitrise-io-key-value-cache-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Metrics API
  slug: bitrise-io-metrics-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The organizations API from Bitrise, for organizations.
  name: Bitrise Organizations API
  slug: bitrise-io-organizations-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The outgoing-webhook API from Bitrise, for outgoing-webhook.
  name: Bitrise Outgoing Webhook API
  slug: bitrise-io-outgoing-webhook-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Outgoing Webhooks API
  slug: bitrise-io-outgoing-webhooks-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The pipelines API from Bitrise, for pipelines.
  name: Bitrise Pipelines API
  slug: bitrise-io-pipelines-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Presets API
  slug: bitrise-io-presets-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The provisioning-profile API from Bitrise, for provisioning-profile.
  name: Bitrise Provisioning Profile API
  slug: bitrise-io-provisioning-profile-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Public Assets API
  slug: bitrise-io-public-assets-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases API
  slug: bitrise-io-releases-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases - Apple App Store Release API
  slug: bitrise-io-releases-apple-app-store-release-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases - Apple App Store review API
  slug: bitrise-io-releases-apple-app-store-review-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases - Approvals API
  slug: bitrise-io-releases-approvals-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases - Google Play Store Release API
  slug: bitrise-io-releases-google-play-store-release-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases - Release Candidate API
  slug: bitrise-io-releases-release-candidate-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Only available in the Standard plan.
  name: Bitrise Releases - Store Beta Distribution API
  slug: bitrise-io-releases-store-beta-distribution-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The secrets API from Bitrise, for secrets.
  name: Bitrise Secrets API
  slug: bitrise-io-secrets-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The test-devices API from Bitrise, for test-devices.
  name: Bitrise Test Devices API
  slug: bitrise-io-test-devices-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The test-quarantine API from Bitrise, for test-quarantine.
  name: Bitrise Test Quarantine API
  slug: bitrise-io-test-quarantine-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Tester Groups API
  slug: bitrise-io-tester-groups-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Testers API
  slug: bitrise-io-testers-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Updates API
  slug: bitrise-io-updates-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The user API from Bitrise, for user.
  name: Bitrise User API
  slug: bitrise-io-user-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The webhook-delivery-item API from Bitrise, for webhook-delivery-item.
  name: Bitrise Webhook Delivery Item API
  slug: bitrise-io-webhook-delivery-item-api
- baseURL: https://api.bitrise.io/v0.1
  baseurl_source: declared
  description: The Add Ons API from Bitrise, for add ons.
  name: Bitrise Add Ons API
  slug: bitrise-io-add-ons-api
- baseURL: https://api.bitrise.io/rde
  baseurl_source: declared
  description: Available in the Basic plan.
  name: Bitrise Build Distributions API
  slug: bitrise-io-build-distributions-api
artifact_total: 76
common:
- group: agent
  href: https://artifacts.apis.io/bitrise-io/agentic-access/bitrise-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitrise-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bitrise-io/rate-limits/bitrise-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitrise-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitrise-io/plans/bitrise-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitrise-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bitrise-io/rules/bitrise-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bitrise-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bitrise-io/vocabulary/bitrise-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitrise-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitrise-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitrise-io/data-model/bitrise-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitrise-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/bitrise-io/cli/bitrise-io-cli.yml
  title: ''
  type: CLI
  url: cli/bitrise-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/bitrise-io/changelog/bitrise-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitrise-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/bitrise-io/conventions/bitrise-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitrise-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.bitrise.io/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.bitrise.io/en/release-management/release-management-api
- group: design
  href: https://artifacts.apis.io/bitrise-io/lifecycle/bitrise-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitrise-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitrise-io/errors/bitrise-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitrise-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitrise-io/conformance/bitrise-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitrise-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitrise-io/llms/bitrise-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitrise-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bitrise-io/mcp/bitrise-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bitrise-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bitrise-io/mcp/bitrise-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitrise-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitrise-io/well-known/bitrise-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitrise-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitrise-io/hosts/bitrise-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitrise-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bitrise-io/integrations/bitrise-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bitrise-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bitrise-io/vendors/bitrise-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitrise-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitrise-io/packages/bitrise-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bitrise-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bitrise-io/packages/bitrise-io-packages.yml
  title: ''
  type: Packages
  url: packages/bitrise-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitrise.io/
- group: auth
  title: ''
  type: Security
  url: https://bitrise.io/security
- group: auth
  href: https://artifacts.apis.io/bitrise-io/authentication/bitrise-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitrise-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitrise-io/security/bitrise-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitrise-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bitrise-io/security/bitrise-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitrise-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitrise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitrise.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.bitrise.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitrise.io/en/bitrise-rde/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://bitrise.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitrise-io
- group: start
  title: ''
  type: Login
  url: https://app.bitrise.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.bitrise.io/users/sign_up
- group: commercial
  title: ''
  type: Pricing
  url: https://bitrise.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.bitrise.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitrise.io/legal/terms-of-service
- group: operate
  title: ''
  type: Roadmap
  url: https://bitrise.io/roadmap
- group: operate
  title: ''
  type: Support
  url: https://support.bitrise.io/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://bitrise.io/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://bitrise.io/press
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bitrise.io/legal/privacy-policy
created: '2026-12-24'
description: Bitrise is a mobile DevOps platform for building, testing and shipping iOS, Android, Flutter and React Native apps. Its products include Bitrise CI, Build Cache, Build Hub runners, Remote Dev Environments for humans and AI agents, Release Management with CodePush over-the-air updates, and Insights. Developers automate it through the Bitrise REST API at api.bitrise.io, the Release Management API, the experimental Remote Dev Environments API, the Bitrise CLI, and a hosted MCP server at mcp.bitrise.io.
image: https://bitrise.io/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bitrise.io requiring OAuth.
  name: Bitrise MCP Server
  slug: bitrise-mcp-server
modified: '2026-12-24'
name: Bitrise
nav: Providers
network: true
overview: 'Bitrise publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Activity API, Android Keystore File API, App Setup API, and 62 more. Tagged areas include Company, Mobile, CI/CD, DevOps, and Continuous Integration.


  The Bitrise catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitrise''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: Bitrise Plans Pricing
  plan_count: 7
  slug: bitrise-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Bitrise Rate Limits
  slug: bitrise-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Bitrise API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 13
  slug: bitrise-io-rules
score:
  band: exemplar
  composite: 70.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.48
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 61.1
    developer_ergonomics: 69.8
    discoverability: 81.7
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 38.7
      total: 62
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Bitrise Authentication
  slug: bitrise-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Bitrise Domain Security
  slug: bitrise-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bitrise Trust Center
  slug: bitrise-io-trust-center
  summary_line: SOC 2 Type II, PCI DSS 4.0.1, GDPR
skill_count: 3
skills:
- name: codepush-release
  slug: bitrise-io-codepush-release
  url: https://artifacts.apis.io/bitrise-io/skills/bitrise-io-codepush-release.md
- name: trigger-and-monitor-build
  slug: bitrise-io-trigger-and-monitor-build
  url: https://artifacts.apis.io/bitrise-io/skills/bitrise-io-trigger-and-monitor-build.md
- name: using-bitrise-ci
  slug: bitrise-io-using-bitrise-ci
  url: https://artifacts.apis.io/bitrise-io/skills/bitrise-io-using-bitrise-ci.md
slug: bitrise-io
tags:
- Company
- Mobile
- CI/CD
- DevOps
- Continuous Integration
- Release Management
- iOS
- Android
- MCP
website: https://bitrise.io/
---
