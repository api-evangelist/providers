---
access_model:
  confidence: high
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Microsoft Defender for Cloud Agentic Access
  operation_count: 15
  slug: microsoft-defender-for-cloud-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 2
apis:
- description: Azure Resource Manager REST API for managing Defender for Cloud assessments, alerts, recommendations, secure score, regulatory compliance, pricing/plans, security contacts, and connectors for multi-cl
  name: Microsoft Defender for Cloud REST API
  slug: rest-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataScanners API from Microsoft Defender for Cloud — 2 operation(s) for datascanners.
  name: Microsoft Defender for Cloud Data Scanners API
  slug: microsoft-defender-for-cloud-datascanners-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Security alert operations
  name: Microsoft Defender for Cloud Alerts API
  slug: microsoft-defender-for-cloud-alerts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Security assessment operations
  name: Microsoft Defender for Cloud Assessments API
  slug: microsoft-defender-for-cloud-assessments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Defender plan/pricing operations
  name: Microsoft Defender for Cloud Pricings API
  slug: microsoft-defender-for-cloud-pricings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Secure score operations
  name: Microsoft Defender for Cloud Secure Scores API
  slug: microsoft-defender-for-cloud-securescores-api
artifact_total: 24
collections:
- collection_type: open
  name: Microsoft Defender for Cloud REST Alerts API
  slug: open-microsoft-defender-for-cloud-alerts-api
- collection_type: open
  name: Microsoft Defender for Cloud REST Alerts Assessments API
  slug: open-microsoft-defender-for-cloud-assessments-api
- collection_type: open
  name: Microsoft Defender for Cloud REST Alerts Pricings API
  slug: open-microsoft-defender-for-cloud-pricings-api
- collection_type: open
  name: Microsoft Defender for Cloud REST Alerts SecureScores API
  slug: open-microsoft-defender-for-cloud-securescores-api
- collection_type: open
  name: Microsoft Defender for Cloud REST API
  slug: open-microsoft-defender-for-cloud
common:
- group: operate
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/rate-limits/microsoft-defender-for-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-defender-for-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/plans/microsoft-defender-for-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-defender-for-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/rules/microsoft-defender-for-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-defender-for-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/json-ld/microsoft-defender-for-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-defender-for-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/vocabulary/microsoft-defender-for-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-defender-for-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/data-model/microsoft-defender-for-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-defender-for-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/cli/microsoft-defender-for-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-defender-for-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/changelog/microsoft-defender-for-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-defender-for-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/conventions/microsoft-defender-for-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-defender-for-cloud-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/defender-for-cloud/upcoming-changes
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/lifecycle/microsoft-defender-for-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-defender-for-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/errors/microsoft-defender-for-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-defender-for-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/conformance/microsoft-defender-for-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-defender-for-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/llms/microsoft-defender-for-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-defender-for-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/well-known/microsoft-defender-for-cloud-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-defender-for-cloud-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/well-known/microsoft-defender-for-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-defender-for-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/hosts/microsoft-defender-for-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-defender-for-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/vendors/microsoft-defender-for-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-defender-for-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/packages/microsoft-defender-for-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-defender-for-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/packages/microsoft-defender-for-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-defender-for-cloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/en-us/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/community
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: other
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/capabilities/microsoft-defender-for-cloud-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-defender-for-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/agentic-access/microsoft-defender-for-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-defender-for-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/security/microsoft-defender-for-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-defender-for-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/security/microsoft-defender-for-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-defender-for-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/authentication/microsoft-defender-for-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-defender-for-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/scopes/microsoft-defender-for-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-defender-for-cloud-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/defender-for-cloud
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/defender-for-cloud/
- group: docs
  title: ''
  type: REST API Documentation
  url: https://learn.microsoft.com/en-us/rest/api/defenderforcloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/defender-for-cloud/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: docs
  title: ''
  type: GitHub OpenAPI Specs
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/security
- group: company
  title: ''
  type: Blog
  url: https://www.microsoft.com/en-us/security/blog/product/microsoft-defender-for-cloud/feed/
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/terms/microsoft-defender-for-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-defender-for-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/eligibility/microsoft-defender-for-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-defender-for-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/ai-preferences/microsoft-defender-for-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-defender-for-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-defender-for-cloud/data-license/microsoft-defender-for-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-defender-for-cloud-data-license.yml
created: '2026-05-11'
description: Microsoft Defender for Cloud is Microsoft's unified cloud-native application protection platform (CNAPP) that delivers cloud security posture management (CSPM) and cloud workload protection (CWPP) across Azure, AWS, GCP, and hybrid/on-premises workloads. It provides security recommendations, secure score, regulatory compliance assessments, vulnerability management, and advanced threat protection for servers, containers, databases, storage, and more. The Defender for Cloud REST APIs are part of the Azure Resource Manager surface and authenticate via Azure Active Directory OAuth 2.0 tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-defender-for-cloud.png
json_schemas:
- name: AlertList
  property_count: 2
  slug: microsoft-defender-for-cloud-alert-list
- name: Alert
  property_count: 4
  slug: microsoft-defender-for-cloud-alert
- name: DataScannerList
  property_count: 2
  slug: microsoft-defender-for-cloud-data-scanner-list
- name: DataScanner
  property_count: 2
  slug: microsoft-defender-for-cloud-data-scanner
jsonld:
- class_count: 2
  name: Microsoft Defender For Cloud Context
  property_count: 6
  slug: microsoft-defender-for-cloud-context
layout: provider
modified: '2026-05-11'
name: Microsoft Defender for Cloud
nav: Providers
network: true
overview: 'Microsoft Defender for Cloud publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Data Scanners API, Alerts API, Assessments API, and 3 more. Tagged areas include Cloud Security, CSPM, CWPP, CNAPP, and Threat Protection.


  The Microsoft Defender for Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Defender for Cloud''s developer surface includes CLI, changelog, support, getting-started guide, authentication, documentation, pricing, and 40 more developer resources.'
plans:
- name: Microsoft Defender for Cloud Plans Pricing
  plan_count: 6
  slug: microsoft-defender-for-cloud-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Microsoft Defender for Cloud Rate Limits
  slug: microsoft-defender-for-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Microsoft Defender for Cloud API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-defender-for-cloud-rules
scopes:
- name: Microsoft Defender for Cloud Scopes
  scope_count: 1
  slug: microsoft-defender-for-cloud-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.79
  coverage:
    artifact_dirs: 36
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 65.1
    discoverability: 85.7
    operational_transparency: 78.6
  previous_composite: 69.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-defender-for-cloud/microsoft-defender-for-cloud-2026-06-20T185451.png
security:
- kind: authentication
  name: Microsoft Defender for Cloud Authentication
  slug: microsoft-defender-for-cloud-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Defender for Cloud Domain Security
  slug: microsoft-defender-for-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Defender for Cloud Vulnerability Disclosure
  slug: microsoft-defender-for-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: microsoft-defender-for-cloud
tags:
- Cloud Security
- CSPM
- CWPP
- CNAPP
- Threat Protection
- Compliance
- Vulnerability Management
- Microsoft Azure
website: https://azure.microsoft.com/en-us/products/defender-for-cloud
---
