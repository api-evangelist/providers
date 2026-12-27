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
  band: agent-aware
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Azure SignalR Service Agentic Access
  operation_count: 42
  slug: microsoft-azure-signalr-agentic-access
  summary_line: 42 operations · 20 acting
api_count: 3
apis:
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: The General API from Azure SignalR Service, for general.
  name: Azure SignalR Service General API
  slug: microsoft-azure-signalr-general-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations operations
  name: Azure SignalR Service Operations API
  slug: microsoft-azure-signalr-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SignalR API from Azure SignalR Service, for signalr.
  name: Azure SignalR Service Signal R API
  slug: microsoft-azure-signalr-signalr-api
artifact_total: 26
collections:
- collection_type: open
  name: Azure SignalR Service REST Operations API
  slug: open-microsoft-azure-signalr-operations-api
- collection_type: open
  name: Azure Service REST Operations SignalR API
  slug: open-microsoft-azure-signalr-signalr-api
- collection_type: open
  name: Azure SignalR Service REST API
  slug: open-microsoft-azure-signalr
common:
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/windows/blog/windows-itpro-blog
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/rules/microsoft-azure-signalr-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-signalr-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/json-ld/microsoft-azure-signalr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-signalr-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/vocabulary/microsoft-azure-signalr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-signalr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-signalr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/data-model/microsoft-azure-signalr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-signalr-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-signalr/cli/microsoft-azure-signalr-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-signalr-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-signalr/changelog/microsoft-azure-signalr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-signalr-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/conventions/microsoft-azure-signalr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-signalr-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/conventions/microsoft-azure-signalr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-signalr-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/azure-signalr/signalr-reference-data-plane-rest-api
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/lifecycle/microsoft-azure-signalr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-signalr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/errors/microsoft-azure-signalr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-signalr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-signalr/conformance/microsoft-azure-signalr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-signalr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-signalr/llms/microsoft-azure-signalr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-signalr-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-signalr/well-known/microsoft-azure-signalr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-signalr-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-signalr/well-known/microsoft-azure-signalr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-signalr-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-signalr/hosts/microsoft-azure-signalr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-signalr-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-signalr/vendors/microsoft-azure-signalr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-signalr-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-signalr/packages/microsoft-azure-signalr-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-signalr-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-signalr/packages/microsoft-azure-signalr-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-signalr-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://techcommunity.microsoft.com/tag/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-signalr/security/microsoft-azure-signalr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-signalr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-signalr/security/microsoft-azure-signalr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-signalr-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-signalr/rate-limits/microsoft-azure-signalr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-signalr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-signalr/finops/microsoft-azure-signalr-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-signalr-finops.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-signalr/plans/microsoft-azure-signalr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-signalr-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://microsoft.com
- group: other
  href: https://artifacts.apis.io/microsoft-azure-signalr/capabilities/microsoft-azure-signalr-capability-edges.yml
  title: Azure SignalR Service Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-signalr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-signalr/agentic-access/microsoft-azure-signalr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-signalr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-signalr/security/microsoft-azure-signalr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-signalr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-signalr/authentication/microsoft-azure-signalr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-signalr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-signalr/scopes/microsoft-azure-signalr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-signalr-scopes.yml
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
  url: https://azure.microsoft.com/en-us/pricing/details/signalr-service/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-signalr/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-signalr/signalr-quickstart-azure-signalr-service-arm-template
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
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
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-signalr
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-signalr/terms/microsoft-azure-signalr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-signalr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-signalr/compliance/microsoft-azure-signalr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-azure-signalr-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-signalr/eligibility/microsoft-azure-signalr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-signalr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-signalr/ai-preferences/microsoft-azure-signalr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-signalr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-signalr/data-license/microsoft-azure-signalr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-signalr-data-license.yml
created: '2026-03-13'
description: Azure SignalR Service REST API enables management of real-time web communication services. It supports creating SignalR instances, managing connections, sending messages to clients and groups, and configuring upstream endpoints for serverless real-time messaging.
finops:
- has_sources: true
  method: derived
  name: Azure SignalR Service Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-signalr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-signalr.png
json_schemas:
- name: NameAvailabilityParameters
  property_count: 2
  slug: microsoft-azure-signalr-name-availability-parameters
- name: OperationList
  property_count: 2
  slug: microsoft-azure-signalr-operation-list
- name: PrivateEndpointConnectionList
  property_count: 2
  slug: microsoft-azure-signalr-private-endpoint-connection-list
- name: SharedPrivateLinkResourceList
  property_count: 2
  slug: microsoft-azure-signalr-shared-private-link-resource-list
- name: SignalRKeys
  property_count: 4
  slug: microsoft-azure-signalr-signal-rkeys
- name: SkuList
  property_count: 2
  slug: microsoft-azure-signalr-sku-list
jsonld:
- class_count: 3
  name: Microsoft Azure Signalr Context
  property_count: 6
  slug: microsoft-azure-signalr-context
layout: provider
modified: '2026-09-16'
name: Azure SignalR Service
nav: Providers
network: true
overview: 'Azure SignalR Service publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: General API, Operations API, and Signal R API. Tagged areas include Real-Time, WebSocket, SignalR, Messaging, and Push.


  The Azure SignalR Service catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure SignalR Service''s developer surface includes engineering blog, CLI, changelog, authentication, developer portal, pricing, documentation, and 44 more developer resources.'
plans:
- name: Azure SignalR Service Plans Pricing
  plan_count: 3
  slug: microsoft-azure-signalr-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 8
  name: Azure SignalR Service Rate Limits
  slug: microsoft-azure-signalr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Azure SignalR Service API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 6
  slug: microsoft-azure-signalr-rules
scopes:
- name: Azure SignalR Service Scopes
  scope_count: 1
  slug: microsoft-azure-signalr-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 69.9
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
    base: 63.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.95
  coverage:
    artifact_dirs: 43
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 50.9
    developer_ergonomics: 66.9
    discoverability: 91.1
    operational_transparency: 78.6
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
screenshot: https://apis.io/screenshots/microsoft-azure-signalr/microsoft-azure-signalr-2026-06-20T185437.png
security:
- kind: authentication
  name: Azure SignalR Service Authentication
  slug: microsoft-azure-signalr-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure SignalR Service Domain Security
  slug: microsoft-azure-signalr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure SignalR Service Vulnerability Disclosure
  slug: microsoft-azure-signalr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure SignalR Service Trust Center
  slug: microsoft-azure-signalr-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: provision-signalr-instance
  slug: microsoft-azure-signalr-provision-instance
  url: https://artifacts.apis.io/microsoft-azure-signalr/skills/microsoft-azure-signalr-provision-instance.md
- name: rotate-signalr-access-keys
  slug: microsoft-azure-signalr-rotate-access-keys
  url: https://artifacts.apis.io/microsoft-azure-signalr/skills/microsoft-azure-signalr-rotate-access-keys.md
- name: send-signalr-messages
  slug: microsoft-azure-signalr-send-messages
  url: https://artifacts.apis.io/microsoft-azure-signalr/skills/microsoft-azure-signalr-send-messages.md
slug: microsoft-azure-signalr
tags:
- Real-Time
- WebSocket
- SignalR
- Messaging
- Push
website: https://microsoft.com
---
