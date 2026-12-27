---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 6
  name: Net2grid Agentic Access
  operation_count: 141
  slug: net2grid-agentic-access
  summary_line: 141 operations · 61 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: http://account-management-api.net2grid.docker/v1
  baseurl_source: declared
  description: The account API from Net2grid, for account.
  name: Net2grid Account API
  slug: net2grid-account-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Account Status API from Net2grid, for account status.
  name: Net2grid Account Status API
  slug: net2grid-account-status-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Authentication API from Net2grid, for authentication.
  name: Net2grid Authentication API
  slug: net2grid-authentication-api
- baseURL: http://account-management-api.net2grid.docker/v1
  baseurl_source: declared
  description: The billing API from Net2grid, for billing.
  name: Net2grid Billing API
  slug: net2grid-billing-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Deprecated API from Net2grid, for deprecated.
  name: Net2grid Deprecated API
  slug: net2grid-deprecated-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: Device Management
  name: Net2grid Device Management API
  slug: net2grid-device-management-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Edge Analytics and Alerts API from Net2grid, for edge analytics and alerts.
  name: Net2grid Edge Analytics and Alerts API
  slug: net2grid-edge-analytics-and-alerts-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Energy Insights API from Net2grid, for energy insights.
  name: Net2grid Energy Insights API
  slug: net2grid-energy-insights-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Energy Measurements API from Net2grid, for energy measurements.
  name: Net2grid Energy Measurements API
  slug: net2grid-energy-measurements-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Installation Profile API from Net2grid, for installation profile.
  name: Net2grid Installation Profile API
  slug: net2grid-installation-profile-api
- baseURL: http://account-management-api.net2grid.docker/v1
  baseurl_source: declared
  description: The installations API from Net2grid, for installations.
  name: Net2grid Installations API
  slug: net2grid-installations-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The NILM - Disaggregation API from Net2grid, for nilm - disaggregation.
  name: Net2grid NILM - Disaggregation API
  slug: net2grid-nilm-disaggregation-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Notifications API from Net2grid, for notifications.
  name: Net2grid Notifications API
  slug: net2grid-notifications-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Recommendations API from Net2grid, for recommendations.
  name: Net2grid Recommendations API
  slug: net2grid-recommendations-api
- baseURL: http://api.net2grid.docker
  baseurl_source: declared
  description: The Registration API from Net2grid, for registration.
  name: Net2grid Registration API
  slug: net2grid-registration-api
- baseURL: http://account-management-api.net2grid.docker/v1
  baseurl_source: declared
  description: The token API from Net2grid, for token.
  name: Net2grid Token API
  slug: net2grid-token-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/net2grid/agentic-access/net2grid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/net2grid-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/net2grid/rules/net2grid-rules.yml
  title: ''
  type: Spectral
  url: rules/net2grid-rules.yml
- group: design
  href: https://artifacts.apis.io/net2grid/json-ld/net2grid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/net2grid-context.jsonld
- group: design
  href: https://artifacts.apis.io/net2grid/vocabulary/net2grid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/net2grid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/net2grid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/net2grid/data-model/net2grid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/net2grid-data-model.yml
- group: operate
  href: https://artifacts.apis.io/net2grid/changelog/net2grid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/net2grid-changelog.yml
- group: design
  href: https://artifacts.apis.io/net2grid/conventions/net2grid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/net2grid-conventions.yml
- group: design
  href: https://artifacts.apis.io/net2grid/errors/net2grid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/net2grid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/net2grid/conformance/net2grid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/net2grid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/net2grid/llms/net2grid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/net2grid-llms.txt
- group: agent
  href: https://artifacts.apis.io/net2grid/well-known/net2grid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/net2grid-well-known.yml
- group: other
  href: https://artifacts.apis.io/net2grid/hosts/net2grid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/net2grid-hosts.yml
- group: other
  href: https://artifacts.apis.io/net2grid/vendors/net2grid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/net2grid-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.net2grid.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.net2grid.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/net2grid
- group: auth
  href: https://artifacts.apis.io/net2grid/authentication/net2grid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/net2grid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/net2grid/security/net2grid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/net2grid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.net2grid.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.net2grid.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.net2grid.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.net2grid.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.net2grid.com/request-a-demo
- group: operate
  title: ''
  type: Support
  url: https://www.net2grid.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.net2grid.com/news/categories/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.net2grid.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.net2grid.com/privacy-policy
created: '2026-12-16'
description: Net2grid provides AI‑driven energy analytics solutions that transform raw smart‑meter data into actionable insights for utilities, retailers, distribution system operators and aggregators. Their EnergyAI platform offers personalized customer experience, engagement, marketing, grid planning and hardware integration, helping customers achieve cleaner, more affordable energy through data‑powered decision making. The company also offers a suite of APIs for customer engagement, account management, device management and release notes, supporting developers via a dedicated portal and extensive documentation.
image: https://static.wixstatic.com/media/43479f_775433c7f3c040d2832b1d987bd5b6aa%7Emv2.png/v1/fit/w_2500,h_1330,al_c/43479f_775433c7f3c040d2832b1d987bd5b6aa%7Emv2.png
json_schemas:
- name: AccountDTO
  property_count: 4
  slug: net2grid-account-dto
- name: AccountInformationDTO
  property_count: 3
  slug: net2grid-account-information-dto
- name: InstallationIdentifierDTO
  property_count: 4
  slug: net2grid-installation-identifier-dto
- name: InstallationInfoDTO
  property_count: 8
  slug: net2grid-installation-info-dto
- name: PostProfileBodyDTO
  property_count: 14
  slug: net2grid-post-profile-body-dto
- name: ProfileAttributesDataDTO
  property_count: 3
  slug: net2grid-profile-attributes-data-dto
- name: PutBillPredictionNotificationDTO
  property_count: 6
  slug: net2grid-put-bill-prediction-notification-dto
- name: PutChannelEnableDTO
  property_count: 5
  slug: net2grid-put-channel-enable-dto
- name: RegistrationDTO
  property_count: 5
  slug: net2grid-registration-dto
- name: SetPowerThresholdsConfigDTO
  property_count: 4
  slug: net2grid-set-power-thresholds-config-dto
- name: UpdateCustomerInfoDTO
  property_count: 6
  slug: net2grid-update-customer-info-dto
- name: UpdateInstallationInfoDTO
  property_count: 8
  slug: net2grid-update-installation-info-dto
jsonld:
- class_count: 120
  name: Net2Grid Context
  property_count: 253
  slug: net2grid-context
layout: provider
modified: '2026-12-16'
name: Net2grid
nav: Providers
network: true
overview: 'Net2grid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Account Status API, Authentication API, and 13 more. Tagged areas include Energy analytics, Software-as-a-Service, Grid Planning, and Customer Engagement.


  The Net2grid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Net2grid''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Net2grid API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 14
  slug: net2grid-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 13.2
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Net2grid Authentication
  slug: net2grid-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Net2grid Domain Security
  slug: net2grid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: net2grid-account-crud
  slug: net2grid-account-crud
  url: https://artifacts.apis.io/net2grid/skills/net2grid-account-crud.md
- name: net2grid-authentication-login-with-mfa
  slug: net2grid-authentication-login-with-mfa
  url: https://artifacts.apis.io/net2grid/skills/net2grid-authentication-login-with-mfa.md
- name: net2grid-create-installation
  slug: net2grid-create-installation
  url: https://artifacts.apis.io/net2grid/skills/net2grid-create-installation.md
- name: net2grid-manage-inbox-messages
  slug: net2grid-manage-inbox-messages
  url: https://artifacts.apis.io/net2grid/skills/net2grid-manage-inbox-messages.md
- name: net2grid-registration-onboard
  slug: net2grid-registration-onboard
  url: https://artifacts.apis.io/net2grid/skills/net2grid-registration-onboard.md
slug: net2grid
tags:
- Energy analytics
- Software-as-a-Service
- Grid Planning
- Customer Engagement
website: https://www.net2grid.com
---
