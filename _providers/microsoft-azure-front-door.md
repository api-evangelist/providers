---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Azure Front Door Agentic Access
  operation_count: 45
  slug: microsoft-azure-front-door-agentic-access
  summary_line: 45 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CheckFrontDoorNameAvailability API from Azure Front Door — 1 operation(s) for checkfrontdoornameavailability.
  name: Azure Front Door Check Front Door Name Availability API
  slug: microsoft-azure-front-door-checkfrontdoornameavailability-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CheckFrontDoorNameAvailabilityWithSubscription API from Azure Front Door — 1 operation(s) for checkfrontdoornameavailabilitywithsubscription.
  name: Azure Front Door Check Front Door Name Availability With Subscription API
  slug: microsoft-azure-front-door-checkfrontdoornameavailabilitywithsubscription-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Experiments API from Azure Front Door — 2 operation(s) for experiments.
  name: Azure Front Door Experiments API
  slug: microsoft-azure-front-door-experiments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FrontDoors API from Azure Front Door — 11 operation(s) for frontdoors.
  name: Azure Front Door Front Doors API
  slug: microsoft-azure-front-door-frontdoors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkExperimentProfiles API from Azure Front Door — 3 operation(s) for networkexperimentprofiles.
  name: Azure Front Door Network Experiment Profiles API
  slug: microsoft-azure-front-door-networkexperimentprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PreconfiguredEndpoints API from Azure Front Door — 1 operation(s) for preconfiguredendpoints.
  name: Azure Front Door Preconfigured Endpoints API
  slug: microsoft-azure-front-door-preconfiguredendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Reports API from Azure Front Door — 2 operation(s) for reports.
  name: Azure Front Door Reports API
  slug: microsoft-azure-front-door-reports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationFirewallManagedRuleSets API from Azure Front Door — 1 operation(s) for webapplicationfirewallmanagedrulesets.
  name: Azure Front Door Web Application Firewall Managed Rule Sets API
  slug: microsoft-azure-front-door-webapplicationfirewallmanagedrulesets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationFirewallPolicies API from Azure Front Door — 3 operation(s) for webapplicationfirewallpolicies.
  name: Azure Front Door Web Application Firewall Policies API
  slug: microsoft-azure-front-door-webapplicationfirewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations operations
  name: Azure Front Door Operations API
  slug: microsoft-azure-front-door-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Profiles operations
  name: Azure Front Door Profiles API
  slug: microsoft-azure-front-door-profiles-api
artifact_total: 49
collections:
- collection_type: open
  name: Azure Front Door REST Operations API
  slug: open-microsoft-azure-front-door-operations-api
- collection_type: open
  name: Azure Front Door REST Operations Profiles API
  slug: open-microsoft-azure-front-door-profiles-api
- collection_type: open
  name: Azure Front Door REST API
  slug: open-microsoft-azure-front-door
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/rules/microsoft-azure-front-door-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-front-door-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/json-ld/microsoft-azure-front-door-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-front-door-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/vocabulary/microsoft-azure-front-door-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-front-door-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/data-model/microsoft-azure-front-door-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-front-door-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-front-door/cli/microsoft-azure-front-door-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-front-door-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/conventions/microsoft-azure-front-door-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-front-door-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/frontdoor/front-door-faq
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/lifecycle/microsoft-azure-front-door-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-front-door-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/errors/microsoft-azure-front-door-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-front-door-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-front-door/conformance/microsoft-azure-front-door-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-front-door-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-front-door/llms/microsoft-azure-front-door-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-front-door-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-front-door/well-known/microsoft-azure-front-door-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-front-door-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-front-door/well-known/microsoft-azure-front-door-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-front-door-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-front-door/hosts/microsoft-azure-front-door-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-front-door-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-front-door/vendors/microsoft-azure-front-door-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-front-door-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-front-door/packages/microsoft-azure-front-door-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-front-door-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-front-door/packages/microsoft-azure-front-door-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-front-door-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/iot/blog/iotblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-front-door/security/microsoft-azure-front-door-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-front-door-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-front-door/security/microsoft-azure-front-door-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-front-door-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-front-door/rate-limits/microsoft-azure-front-door-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-front-door-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-front-door/finops/microsoft-azure-front-door-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-front-door-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-front-door/vendor-facets/microsoft-azure-front-door-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/microsoft-azure-front-door-vendor-facets.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-front-door/plans/microsoft-azure-front-door-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-front-door-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft-azure-front-door/capabilities/microsoft-azure-front-door-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-front-door-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-front-door/agentic-access/microsoft-azure-front-door-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-front-door-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-front-door/security/microsoft-azure-front-door-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-front-door-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-front-door/authentication/microsoft-azure-front-door-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-front-door-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-front-door/scopes/microsoft-azure-front-door-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-front-door-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/frontdoor/
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
created: '2026-03-13'
description: Azure Front Door Service enables you to define, manage, and monitor the global routing for your web traffic. The REST API supports configuring routing rules, backend pools, health probes, caching policies, and WAF rules for secure and performant application delivery at the edge.
finops:
- has_sources: false
  method: generated
  name: Azure Front Door Finops
  primary_unit: request
  service_category: API
  slug: microsoft-azure-front-door-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-front-door.png
json_schemas:
- name: CheckNameAvailabilityInput
  property_count: 2
  slug: microsoft-azure-front-door-check-name-availability-input
- name: CheckNameAvailabilityOutput
  property_count: 3
  slug: microsoft-azure-front-door-check-name-availability-output
- name: CustomHttpsConfiguration
  property_count: 5
  slug: microsoft-azure-front-door-custom-https-configuration
- name: ExperimentList
  property_count: 2
  slug: microsoft-azure-front-door-experiment-list
- name: Experiment
  property_count: 6
  slug: microsoft-azure-front-door-experiment
- name: ExperimentUpdateModel
  property_count: 2
  slug: microsoft-azure-front-door-experiment-update-model
- name: FrontDoor
  property_count: 6
  slug: microsoft-azure-front-door-front-door
- name: FrontendEndpointsListResult
  property_count: 2
  slug: microsoft-azure-front-door-frontend-endpoints-list-result
- name: LatencyScorecard
  property_count: 6
  slug: microsoft-azure-front-door-latency-scorecard
- name: ManagedRuleSetDefinitionList
  property_count: 2
  slug: microsoft-azure-front-door-managed-rule-set-definition-list
- name: OperationList
  property_count: 2
  slug: microsoft-azure-front-door-operation-list
- name: PreconfiguredEndpointList
  property_count: 2
  slug: microsoft-azure-front-door-preconfigured-endpoint-list
- name: ProfileList
  property_count: 2
  slug: microsoft-azure-front-door-profile-list
- name: Profile
  property_count: 7
  slug: microsoft-azure-front-door-profile
- name: ProfileUpdateModel
  property_count: 2
  slug: microsoft-azure-front-door-profile-update-model
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-front-door-resource-list
- name: Resource
  property_count: 6
  slug: microsoft-azure-front-door-resource
- name: RulesEngineListResult
  property_count: 2
  slug: microsoft-azure-front-door-rules-engine-list-result
- name: RulesEngine
  property_count: 4
  slug: microsoft-azure-front-door-rules-engine
- name: TagsObject
  property_count: 1
  slug: microsoft-azure-front-door-tags-object
- name: Timeseries
  property_count: 6
  slug: microsoft-azure-front-door-timeseries
- name: ValidateCustomDomainOutput
  property_count: 3
  slug: microsoft-azure-front-door-validate-custom-domain-output
- name: WebApplicationFirewallPolicyList
  property_count: 2
  slug: microsoft-azure-front-door-web-application-firewall-policy-list
- name: WebApplicationFirewallPolicy
  property_count: 8
  slug: microsoft-azure-front-door-web-application-firewall-policy
jsonld:
- class_count: 5
  name: Microsoft Azure Front Door Context
  property_count: 11
  slug: microsoft-azure-front-door-context
layout: provider
modified: '2026-11-04'
name: Azure Front Door
nav: Providers
network: true
overview: 'Azure Front Door publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Check Front Door Name Availability API, Check Front Door Name Availability With Subscription API, Experiments API, and 8 more. Tagged areas include CDN, Edge, Global Routing, Load Balancing, and WAF.


  The Azure Front Door catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Front Door''s developer surface includes CLI, changelog, engineering blog, getting-started guide, authentication, developer portal, pricing, and 37 more developer resources.'
plans:
- name: Azure Front Door Plans Pricing
  plan_count: 0
  slug: microsoft-azure-front-door-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: Azure Front Door Rate Limits
  slug: microsoft-azure-front-door-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Azure Front Door API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: microsoft-azure-front-door-rules
scopes:
- name: Azure Front Door Scopes
  scope_count: 1
  slug: microsoft-azure-front-door-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.05
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 65.1
    discoverability: 85.7
    operational_transparency: 78.6
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-front-door/microsoft-azure-front-door-2026-06-20T185415.png
security:
- kind: authentication
  name: Azure Front Door Authentication
  slug: microsoft-azure-front-door-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Front Door Domain Security
  slug: microsoft-azure-front-door-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Front Door Vulnerability Disclosure
  slug: microsoft-azure-front-door-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Front Door Trust Center
  slug: microsoft-azure-front-door-trust-center
  summary_line: GDPR
slug: microsoft-azure-front-door
tags:
- CDN
- Edge
- Global Routing
- Load Balancing
- WAF
website: https://www.microsoft.com/
---
