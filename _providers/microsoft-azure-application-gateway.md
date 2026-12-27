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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Azure Application Gateway Agentic Access
  operation_count: 30
  slug: microsoft-azure-application-gateway-agentic-access
  summary_line: 30 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationGatewayPrivateEndpointConnections API from Azure Application Gateway — 2 operation(s) for applicationgatewayprivateendpointconnections.
  name: Azure Application Gateway Application Gateway Private Endpoint Connections API
  slug: microsoft-azure-application-gateway-applicationgatewayprivateendpointconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationGatewayPrivateLinkResources API from Azure Application Gateway — 1 operation(s) for applicationgatewayprivatelinkresources.
  name: Azure Application Gateway Application Gateway Private Link Resources API
  slug: microsoft-azure-application-gateway-applicationgatewayprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Application Gateway — 2 operation(s) for subscriptions.
  name: Azure Application Gateway Subscriptions API
  slug: microsoft-azure-application-gateway-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationFirewallPolicies API from Azure Application Gateway — 3 operation(s) for webapplicationfirewallpolicies.
  name: Azure Application Gateway Web Application Firewall Policies API
  slug: microsoft-azure-application-gateway-webapplicationfirewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Application Gateways API from Azure Application Gateway — 14 operation(s) for application gateways.
  name: Azure Application Gateway Application Gateways API
  slug: microsoft-azure-application-gateway-application-gateways-api
artifact_total: 36
collections:
- collection_type: open
  name: Azure Application Gateway REST Application Gateways API
  slug: open-microsoft-azure-application-gateway-application-gateways-api
- collection_type: open
  name: Azure Application Gateway REST Application Gateways Operations API
  slug: open-microsoft-azure-application-gateway-operations-api
- collection_type: open
  name: Azure Application Gateway REST API
  slug: open-microsoft-azure-application-gateway
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/rules/microsoft-azure-application-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-application-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/json-ld/microsoft-azure-application-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-application-gateway-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/vocabulary/microsoft-azure-application-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-application-gateway-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/data-model/microsoft-azure-application-gateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-application-gateway-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/cli/microsoft-azure-application-gateway-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-application-gateway-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/conventions/microsoft-azure-application-gateway-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-application-gateway-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/conventions/microsoft-azure-application-gateway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-application-gateway-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/lifecycle/microsoft-azure-application-gateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-application-gateway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/errors/microsoft-azure-application-gateway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-application-gateway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/conformance/microsoft-azure-application-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-application-gateway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/llms/microsoft-azure-application-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-application-gateway-llms.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/mcp/microsoft-azure-application-gateway-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-application-gateway-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/well-known/microsoft-azure-application-gateway-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-application-gateway-www-security.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/well-known/microsoft-azure-application-gateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-application-gateway-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/well-known/microsoft-azure-application-gateway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-application-gateway-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/hosts/microsoft-azure-application-gateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-application-gateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/vendors/microsoft-azure-application-gateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-application-gateway-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/packages/microsoft-azure-application-gateway-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-application-gateway-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/packages/microsoft-azure-application-gateway-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-application-gateway-packages.yml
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
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.azure.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/security/microsoft-azure-application-gateway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-application-gateway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/security/microsoft-azure-application-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-application-gateway-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/plans/microsoft-azure-application-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-application-gateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/rate-limits/microsoft-azure-application-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-application-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/finops/microsoft-azure-application-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-application-gateway-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/capabilities/microsoft-azure-application-gateway-capability-edges.yml
  title: Azure Application Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-application-gateway-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/agentic-access/microsoft-azure-application-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-application-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/security/microsoft-azure-application-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-application-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/authentication/microsoft-azure-application-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-application-gateway-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/scopes/microsoft-azure-application-gateway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-application-gateway-scopes.yml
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
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/terms/microsoft-azure-application-gateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-application-gateway-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/ai-preferences/microsoft-azure-application-gateway-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-application-gateway-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-application-gateway/data-license/microsoft-azure-application-gateway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-application-gateway-data-license.yml
created: '2026-03-13'
description: Azure Application Gateway is Microsoft's managed layer-7 (HTTP/HTTPS) load balancer and reverse proxy with an optional Web Application Firewall. It is provisioned and managed through the Azure Resource Manager REST API (management.azure.com, Microsoft.Network resource provider), the Azure CLI (az network application-gateway), and the Azure SDKs for Python, JavaScript, .NET, Java and Go.
finops:
- has_sources: false
  method: generated
  name: Azure Application Gateway Finops
  primary_unit: request
  service_category: API
  slug: microsoft-azure-application-gateway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-application-gateway.png
json_schemas:
- name: ApplicationGatewayAvailableSslOptions
  property_count: 6
  slug: microsoft-azure-application-gateway-application-gateway-available-ssl-options
- name: ApplicationGatewayAvailableSslPredefinedPolicies
  property_count: 2
  slug: microsoft-azure-application-gateway-application-gateway-available-ssl-predefined-policies
- name: ApplicationGatewayBackendHealthOnDemand
  property_count: 2
  slug: microsoft-azure-application-gateway-application-gateway-backend-health-on-demand
- name: ApplicationGatewayOnDemandProbe
  property_count: 9
  slug: microsoft-azure-application-gateway-application-gateway-on-demand-probe
- name: ApplicationGatewayPrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-application-gateway-application-gateway-private-endpoint-connection-list-result
- name: ApplicationGatewayPrivateEndpointConnection
  property_count: 5
  slug: microsoft-azure-application-gateway-application-gateway-private-endpoint-connection
- name: ApplicationGatewayPrivateLinkResourceListResult
  property_count: 2
  slug: microsoft-azure-application-gateway-application-gateway-private-link-resource-list-result
- name: ApplicationGateway
  property_count: 9
  slug: microsoft-azure-application-gateway-application-gateway
- name: ApplicationGatewaySslPredefinedPolicy
  property_count: 3
  slug: microsoft-azure-application-gateway-application-gateway-ssl-predefined-policy
- name: ApplicationGatewayWafDynamicManifestResultList
  property_count: 2
  slug: microsoft-azure-application-gateway-application-gateway-waf-dynamic-manifest-result-list
- name: ApplicationGatewayWafDynamicManifestResult
  property_count: 4
  slug: microsoft-azure-application-gateway-application-gateway-waf-dynamic-manifest-result
- name: WebApplicationFirewallPolicyListResult
  property_count: 2
  slug: microsoft-azure-application-gateway-web-application-firewall-policy-list-result
- name: WebApplicationFirewallPolicy
  property_count: 7
  slug: microsoft-azure-application-gateway-web-application-firewall-policy
jsonld:
- class_count: 120
  name: Microsoft Azure Application Gateway Context
  property_count: 212
  slug: microsoft-azure-application-gateway-context
layout: provider
mcp_servers:
- description: ''
  name: Azure MCP Server
  slug: azure-mcp-server
modified: '2026-11-12'
name: Azure Application Gateway
nav: Providers
network: true
overview: 'Azure Application Gateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Application Gateway Private Endpoint Connections API, Application Gateway Private Link Resources API, Subscriptions API, and 2 more. Tagged areas include Layer-7, Load Balancing, Reverse Proxy, WAF, and Microsoft Azure.


  The Azure Application Gateway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Application Gateway''s developer surface includes CLI, changelog, getting-started guide, documentation, authentication, developer portal, pricing, and 42 more developer resources.'
plans:
- name: Azure Application Gateway Plans Pricing
  plan_count: 3
  slug: microsoft-azure-application-gateway-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 8
  name: Azure Application Gateway Rate Limits
  slug: microsoft-azure-application-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Application Gateway API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: microsoft-azure-application-gateway-rules
scopes:
- name: Azure Application Gateway Scopes
  scope_count: 1
  slug: microsoft-azure-application-gateway-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.78
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 66.9
    discoverability: 83.3
    operational_transparency: 71.4
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-application-gateway/microsoft-azure-application-gateway-2026-06-20T185354.png
security:
- kind: authentication
  name: Azure Application Gateway Authentication
  slug: microsoft-azure-application-gateway-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Application Gateway Domain Security
  slug: microsoft-azure-application-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Application Gateway Vulnerability Disclosure
  slug: microsoft-azure-application-gateway-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Application Gateway Trust Center
  slug: microsoft-azure-application-gateway-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: check-backend-health
  slug: microsoft-azure-application-gateway-check-backend-health
  url: https://artifacts.apis.io/microsoft-azure-application-gateway/skills/microsoft-azure-application-gateway-check-backend-health.md
- name: manage-application-gateway
  slug: microsoft-azure-application-gateway-manage-application-gateway
  url: https://artifacts.apis.io/microsoft-azure-application-gateway/skills/microsoft-azure-application-gateway-manage-application-gateway.md
- name: manage-waf-policy
  slug: microsoft-azure-application-gateway-manage-waf-policy
  url: https://artifacts.apis.io/microsoft-azure-application-gateway/skills/microsoft-azure-application-gateway-manage-waf-policy.md
slug: microsoft-azure-application-gateway
tags:
- Layer-7
- Load Balancing
- Reverse Proxy
- WAF
- Microsoft Azure
- Web Application Firewall
website: https://www.microsoft.com/
---
