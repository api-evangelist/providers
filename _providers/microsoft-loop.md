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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 2
  name: Microsoft Loop Agentic Access
  operation_count: 162
  slug: microsoft-loop-agentic-access
  summary_line: 162 operations · 76 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Microsoft Graph Loop API enables developers to interact with Microsoft Loop workspaces and components. Loop components are portable, collaborative content blocks that sync across Microsoft 365 app
  name: Microsoft Graph Loop API
  slug: graph-loop-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The storage.fileStorage API from Microsoft Loop — 102 operation(s) for storage.filestorage.
  name: Microsoft Loop Storage.file Storage API
  slug: microsoft-loop-storage-filestorage-api
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/microsoft-loop/authentication/microsoft-loop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-loop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-loop/scopes/microsoft-loop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-loop-scopes.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-loop/agentic-access/microsoft-loop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-loop-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/microsoft-loop/rules/microsoft-loop-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-loop-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-loop/json-ld/microsoft-loop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-loop-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-loop/vocabulary/microsoft-loop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-loop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-loop/data-model/microsoft-loop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-loop-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-loop/errors/microsoft-loop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-loop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-loop/conformance/microsoft-loop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-loop-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-loop/overlays/microsoft-loop-storage-filestorage-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-loop-storage-filestorage-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-loop/llms/microsoft-loop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-loop-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-loop/well-known/microsoft-loop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-loop-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-loop/well-known/microsoft-loop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-loop-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-loop/hosts/microsoft-loop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-loop-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-loop/vendors/microsoft-loop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-loop-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-loop/packages/microsoft-loop-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-loop-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-loop/packages/microsoft-loop-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-loop-packages.yml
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
  url: https://techcommunity.microsoft.com/category/azure/blog/azurenetworkingblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/microsoft-loop/plans/microsoft-loop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-loop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-loop/rate-limits/microsoft-loop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-loop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-loop/finops/microsoft-loop-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-loop-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-loop/security/microsoft-loop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-loop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-loop/security/microsoft-loop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-loop-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MicrosoftDocs
- group: start
  title: ''
  type: Portal
  url: https://loop.microsoft.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-loop
- group: docs
  title: ''
  type: Documentation
  url: https://support.microsoft.com/en-us/topic/get-started-with-microsoft-loop-9f4d8d4f-dfc6-4518-9ef6-069408c21f0c
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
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
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-loop/terms/microsoft-loop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-loop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-loop/privacy/microsoft-loop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-loop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-loop/eligibility/microsoft-loop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-loop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-loop/ai-preferences/microsoft-loop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-loop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-loop/data-license/microsoft-loop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-loop-data-license.yml
created: '2024-01-01'
description: Microsoft Loop is a collaborative productivity app that brings together teams, content, and tasks across Microsoft 365 tools. It provides API access through Microsoft Graph for managing Loop workspaces and components.
finops:
- has_sources: false
  method: generated
  name: Microsoft Loop Finops
  primary_unit: request
  service_category: API
  slug: microsoft-loop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-loop.png
json_schemas:
- name: microsoft.graph.columnDefinition
  property_count: 34
  slug: microsoft-loop-microsoft-graph-column-definition
- name: microsoft.graph.drive
  property_count: 24
  slug: microsoft-loop-microsoft-graph-drive
- name: microsoft.graph.fileStorageContainer
  property_count: 18
  slug: microsoft-loop-microsoft-graph-file-storage-container
- name: mailboxSettings
  property_count: 10
  slug: microsoft-loop-microsoft-graph-mailbox-settings
- name: microsoft.graph.permission
  property_count: 13
  slug: microsoft-loop-microsoft-graph-permission
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-loop-microsoft-graph-user
jsonld:
- class_count: 120
  name: Microsoft Loop Context
  property_count: 226
  slug: microsoft-loop-context
layout: provider
modified: '2026-04-28'
name: Microsoft Loop
nav: Providers
network: true
overview: 'Microsoft Loop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Storage.file Storage API, and 1 more. Tagged areas include Collaboration, Microsoft, Microsoft 365, Productivity, and Workspace.


  The Microsoft Loop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Loop''s developer surface includes authentication, changelog, engineering blog, getting-started guide, developer portal, documentation, support, and 34 more developer resources.'
plans:
- name: Microsoft Loop Plans Pricing
  plan_count: 3
  slug: microsoft-loop-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Microsoft Loop Rate Limits
  slug: microsoft-loop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Microsoft Loop API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-loop-rules
scopes:
- name: Microsoft Loop Scopes
  scope_count: 5
  slug: microsoft-loop-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.96
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 55.8
    discoverability: 85.7
    operational_transparency: 47.6
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-loop/microsoft-loop-2026-06-20T185507.png
security:
- kind: authentication
  name: Microsoft Loop Authentication
  slug: microsoft-loop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Microsoft Loop Domain Security
  slug: microsoft-loop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Loop Vulnerability Disclosure
  slug: microsoft-loop-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: microsoft-loop
tags:
- Collaboration
- Microsoft
- Microsoft 365
- Productivity
- Workspace
website: https://www.microsoft.com/en-us/microsoft-loop
---
