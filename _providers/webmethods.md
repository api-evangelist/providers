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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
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
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 203
  human_in_the_loop: 12
  name: webMethods Agentic Access
  operation_count: 354
  slug: webmethods-agentic-access
  summary_line: 354 operations · 203 acting · 12 human-in-the-loop
api_count: 20
apis:
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The AccessProfiles API from webMethods, for accessprofiles.
  name: webMethods Access Profiles API
  slug: webmethods-accessprofiles-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Admin API from webMethods, for admin.
  name: webMethods Admin API
  slug: webmethods-admin-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Alias API from webMethods, for alias.
  name: webMethods Alias API
  slug: webmethods-alias-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The All API from webMethods, for all.
  name: webMethods All API
  slug: webmethods-all-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Apis API from webMethods, for apis.
  name: webMethods APIs API
  slug: webmethods-apis-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Apitransactions API from webMethods, for apitransactions.
  name: webMethods Apitransactions API
  slug: webmethods-apitransactions-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Applications API from webMethods, for applications.
  name: webMethods Applications API
  slug: webmethods-applications-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The ApprovalConfigurations API from webMethods, for approvalconfigurations.
  name: webMethods Approval Configurations API
  slug: webmethods-approvalconfigurations-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Approvals API from webMethods, for approvals.
  name: webMethods Approvals API
  slug: webmethods-approvals-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Archive API from webMethods, for archive.
  name: webMethods Archive API
  slug: webmethods-archive-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Assertions API from webMethods, for assertions.
  name: webMethods Assertions API
  slug: webmethods-assertions-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Assets API from webMethods, for assets.
  name: webMethods Assets API
  slug: webmethods-assets-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Authenticate API from webMethods, for authenticate.
  name: webMethods Authenticate API
  slug: webmethods-authenticate-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Dataspace API from webMethods, for dataspace.
  name: webMethods Dataspace API
  slug: webmethods-dataspace-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Denialofservice API from webMethods, for denialofservice.
  name: webMethods Denialofservice API
  slug: webmethods-denialofservice-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Documents API from webMethods, for documents.
  name: webMethods Documents API
  slug: webmethods-documents-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Engine API from webMethods, for engine.
  name: webMethods Engine API
  slug: webmethods-engine-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The ExternalServices API from webMethods, for externalservices.
  name: webMethods External Services API
  slug: webmethods-externalservices-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Groups API from webMethods, for groups.
  name: webMethods Groups API
  slug: webmethods-groups-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The InstalledLanguages API from webMethods, for installedlanguages.
  name: webMethods Installed Languages API
  slug: webmethods-installedlanguages-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The IntegrationServer API from webMethods, for integrationserver.
  name: webMethods Integration Server API
  slug: webmethods-integrationserver-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Jwt API from webMethods, for jwt.
  name: webMethods JWT API
  slug: webmethods-jwt-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The LogAggregation API from webMethods, for logaggregation.
  name: webMethods Log Aggregation API
  slug: webmethods-logaggregation-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The MasterPassword API from webMethods, for masterpassword.
  name: webMethods Master Password API
  slug: webmethods-masterpassword-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Migration API from webMethods, for migration.
  name: webMethods Migration API
  slug: webmethods-migration-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Packages API from webMethods, for packages.
  name: webMethods Packages API
  slug: webmethods-packages-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Plans API from webMethods, for plans.
  name: webMethods Plans API
  slug: webmethods-plans-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Policies API from webMethods, for policies.
  name: webMethods Policies API
  slug: webmethods-policies-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The PolicyActions API from webMethods, for policyactions.
  name: webMethods Policy Actions API
  slug: webmethods-policyactions-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The PolicyActionTemplates API from webMethods, for policyactiontemplates.
  name: webMethods Policy Action Templates API
  slug: webmethods-policyactiontemplates-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The PolicyStages API from webMethods, for policystages.
  name: webMethods Policy Stages API
  slug: webmethods-policystages-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The PortalGateways API from webMethods, for portalgateways.
  name: webMethods Portal Gateways API
  slug: webmethods-portalgateways-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Ports API from webMethods, for ports.
  name: webMethods Ports API
  slug: webmethods-ports-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Promotion API from webMethods, for promotion.
  name: webMethods Promotion API
  slug: webmethods-promotion-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Quiescemode API from webMethods, for quiescemode.
  name: webMethods Quiescemode API
  slug: webmethods-quiescemode-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Rollback API from webMethods, for rollback.
  name: webMethods Rollback API
  slug: webmethods-rollback-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Rule API from webMethods, for rule.
  name: webMethods Rule API
  slug: webmethods-rule-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Scopes API from webMethods, for scopes.
  name: webMethods Scopes API
  slug: webmethods-scopes-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Search API from webMethods, for search.
  name: webMethods Search API
  slug: webmethods-search-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Security API from webMethods, for security.
  name: webMethods Security API
  slug: webmethods-security-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The ServiceRegistry API from webMethods, for serviceregistry.
  name: webMethods Service Registry API
  slug: webmethods-serviceregistry-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The ServiceResultCache API from webMethods, for serviceresultcache.
  name: webMethods Service Result Cache API
  slug: webmethods-serviceresultcache-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Shutdown API from webMethods, for shutdown.
  name: webMethods Shutdown API
  slug: webmethods-shutdown-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Stages API from webMethods, for stages.
  name: webMethods Stages API
  slug: webmethods-stages-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Strategies API from webMethods, for strategies.
  name: webMethods Strategies API
  slug: webmethods-strategies-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Subscriptions API from webMethods, for subscriptions.
  name: webMethods Subscriptions API
  slug: webmethods-subscriptions-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Tracer API from webMethods, for tracer.
  name: webMethods Tracer API
  slug: webmethods-tracer-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The TransactionalEvents API from webMethods, for transactionalevents.
  name: webMethods Transactional Events API
  slug: webmethods-transactionalevents-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Urlaliases API from webMethods, for urlaliases.
  name: webMethods Urlaliases API
  slug: webmethods-urlaliases-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Users API from webMethods, for users.
  name: webMethods Users API
  slug: webmethods-users-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Webhooks API from webMethods, for webhooks.
  name: webMethods Webhooks API
  slug: webmethods-webhooks-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Configurations API from webMethods, for configurations.
  name: webMethods Configurations API
  slug: webmethods-configurations-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Control Plane API from webMethods, for control plane.
  name: webMethods Control Plane API
  slug: webmethods-control-plane-api
- baseURL: https://{gateway-host}:5555/rest/apigateway
  baseurl_source: declared
  description: The Is API from webMethods, for is.
  name: webMethods Is API
  slug: webmethods-is-api
artifact_total: 65
asyncapis:
- description: ''
  name: Webmethods Webhooks
  slug: webmethods-webhooks
common:
- group: other
  href: https://artifacts.apis.io/webmethods/overlays/webmethods-api-gateway-administration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webmethods-api-gateway-administration-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/webmethods/agentic-access/webmethods-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webmethods-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/webmethods/plans/webmethods-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webmethods-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webmethods/rules/webmethods-rules.yml
  title: ''
  type: Spectral
  url: rules/webmethods-rules.yml
- group: agent
  href: https://artifacts.apis.io/webmethods/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/webmethods/asyncapi/webmethods-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webmethods-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webmethods/data-model/webmethods-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webmethods-data-model.yml
- group: build
  href: https://artifacts.apis.io/webmethods/cli/webmethods-cli.yml
  title: ''
  type: CLI
  url: cli/webmethods-cli.yml
- group: design
  href: https://artifacts.apis.io/webmethods/conventions/webmethods-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webmethods-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ibm.com/trust/security-psirt
- group: auth
  href: https://artifacts.apis.io/webmethods/security/webmethods-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webmethods-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ai-apps-comms.ibm.com/webmethods
- group: design
  href: https://artifacts.apis.io/webmethods/lifecycle/webmethods-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webmethods-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webmethods/errors/webmethods-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webmethods-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webmethods/conformance/webmethods-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webmethods-conformance.yml
- group: auth
  href: https://artifacts.apis.io/webmethods/well-known/webmethods-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webmethods-security.txt
- group: agent
  href: https://artifacts.apis.io/webmethods/well-known/webmethods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webmethods-well-known.yml
- group: other
  href: https://artifacts.apis.io/webmethods/hosts/webmethods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/webmethods-hosts.yml
- group: build
  href: https://artifacts.apis.io/webmethods/integrations/webmethods-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/webmethods-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/webmethods/vendors/webmethods-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/webmethods-vendors.yml
- group: build
  href: https://artifacts.apis.io/webmethods/packages/webmethods-packages.yml
  title: ''
  type: SDKs
  url: packages/webmethods-packages.yml
- group: build
  href: https://artifacts.apis.io/webmethods/packages/webmethods-packages.yml
  title: ''
  type: Packages
  url: packages/webmethods-packages.yml
- group: auth
  href: https://artifacts.apis.io/webmethods/authentication/webmethods-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webmethods-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/webmethods-integration
- group: auth
  href: https://artifacts.apis.io/webmethods/security/webmethods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webmethods-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/integration/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/wm-integration-ipaas?topic=overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ibm-wm-transition
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ibm-wm-transition/webmethods-api-gateway
- group: build
  title: ''
  type: Postman
  url: https://github.com/ibm-wm-transition/webmethods-api-gateway/tree/master/apigatewayservices/postmancollections
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport/s/topic/0TOKe000000kF8EOAU/webmethods-integration?language=en_US&productId=01tKe000000tnGcIAI
- group: operate
  title: ''
  type: Community
  url: https://community.ibm.com/community/user/groups/community-home?CommunityKey=82b75916-ed06-4a13-8eb6-0190da9f1bfa
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/signup?formid=urx-53958
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/privacy
created: '2026-12-24'
description: webMethods is the enterprise integration and API management product family founded in 1996, acquired by Software AG in 2007 and by IBM in 2024, and now sold as IBM webMethods Hybrid Integration (webMethods Integration, API Gateway, Developer Portal, API Control Plane, B2B, Managed File Transfer and the webMethods iPaaS). Its self-hosted API Gateway exposes REST administration services for APIs, policies, applications, aliases, promotion, monetization, users and transaction data, published as Swagger definitions in the official webMethods API Gateway repository now maintained in IBM's ibm-wm-transition GitHub organization.
image: https://www.ibm.com/content/dam/worldwide-content/creative-assets/s-migr/ul/image/ibm-produced/2026-aug/FlowPilotLeadpace.png/_jcr_content/renditions/cq5dam.web.1280.1280.jpeg
layout: provider
modified: '2026-12-24'
name: webMethods
nav: Providers
network: true
overview: 'webMethods publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Access Profiles API, Admin API, Alias API, and 51 more. Tagged areas include Company, Integration, iPaaS, API Management, and API Gateway.


  The webMethods catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  webMethods'' developer surface includes CLI, authentication, pricing, documentation, support, signup flow, and 29 more developer resources.'
plans:
- name: webMethods Plans Pricing
  plan_count: 2
  slug: webmethods-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: webMethods Rate Limits
  slug: webmethods-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: webMethods API Rules
  rule_count: 32
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 15
  slug: webmethods-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.21
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 48.3
    discoverability: 82.1
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 54
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: webMethods Authentication
  slug: webmethods-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: webMethods Domain Security
  slug: webmethods-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: webMethods Vulnerability Disclosure
  slug: webmethods-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: webmethods-promote-assets-between-stages
  slug: webmethods-promote-assets-between-stages
  url: https://artifacts.apis.io/webmethods/skills/webmethods-promote-assets-between-stages.md
- name: webmethods-publish-api-to-gateway
  slug: webmethods-publish-api-to-gateway
  url: https://artifacts.apis.io/webmethods/skills/webmethods-publish-api-to-gateway.md
- name: webmethods-register-application-for-api
  slug: webmethods-register-application-for-api
  url: https://artifacts.apis.io/webmethods/skills/webmethods-register-application-for-api.md
slug: webmethods
tags:
- Company
- Integration
- iPaaS
- API Management
- API Gateway
- B2B
- Managed File Transfer
- Enterprise Software
- IBM
website: https://www.ibm.com/products/webmethods-integration
---
