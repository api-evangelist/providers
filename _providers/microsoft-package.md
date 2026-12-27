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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Microsoft Package Agentic Access
  operation_count: 5
  slug: microsoft-package-agentic-access
  summary_line: 5 operations
api_count: 8
apis:
- description: API for managing .NET packages through NuGet Gallery.
  name: NuGet Package API
  slug: nuget-package-api
- description: API for the Windows Package Manager client for discovering and installing applications.
  name: Windows Package Manager (WinGet) API
  slug: winget-api
- description: API for managing app submissions and accessing Microsoft Store catalog.
  name: Microsoft Store API
  slug: microsoft-store-api
- description: API for managing packages in Azure Artifacts including NuGet, npm, Maven, and Python packages.
  name: Azure Artifacts Package API
  slug: azure-artifacts-api
- baseURL: https://api.nuget.org/v3/index.json
  baseurl_source: declared
  description: The PackageContent API from Microsoft Package — 2 operation(s) for packagecontent.
  name: Microsoft Package PackageContent API
  slug: microsoft-package-packagecontent-api
- baseURL: https://api.nuget.org/v3/index.json
  baseurl_source: declared
  description: The Registration API from Microsoft Package — 1 operation(s) for registration.
  name: Microsoft Package Registration API
  slug: microsoft-package-registration-api
- baseURL: https://api.nuget.org/v3/index.json
  baseurl_source: declared
  description: The Search API from Microsoft Package — 1 operation(s) for search.
  name: Microsoft Package Search API
  slug: microsoft-package-search-api
- baseURL: https://api.nuget.org/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Service Index API from Microsoft Package — 1 operation(s) for service index.
  name: Microsoft Package Service Index API
  slug: microsoft-package-service-index-api
artifact_total: 25
collections:
- collection_type: open
  name: NuGet Server API (V3) PackageContent API
  slug: open-microsoft-package-packagecontent-api
- collection_type: open
  name: NuGet Server API (V3) PackageContent Registration API
  slug: open-microsoft-package-registration-api
- collection_type: open
  name: NuGet Server API (V3) PackageContent Search API
  slug: open-microsoft-package-search-api
- collection_type: open
  name: NuGet Server API (V3) PackageContent ServiceIndex API
  slug: open-microsoft-package-serviceindex-api
- collection_type: open
  name: NuGet Server API (V3)
  slug: open-microsoft-package
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-package/well-known/microsoft-package-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-package-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-package/rules/microsoft-package-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-package-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-package/json-ld/microsoft-package-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-package-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-package/vocabulary/microsoft-package-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-package-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-package/data-model/microsoft-package-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-package-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-package/errors/microsoft-package-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-package-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-package/conformance/microsoft-package-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-package-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-package/llms/microsoft-package-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-package-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-package/well-known/microsoft-package-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-package-security.txt
- group: other
  href: https://artifacts.apis.io/microsoft-package/hosts/microsoft-package-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-package-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-package/vendors/microsoft-package-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-package-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-package/packages/microsoft-package-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-package-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-package/packages/microsoft-package-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-package-packages.yml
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
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nuget.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: auth
  href: https://artifacts.apis.io/microsoft-package/security/microsoft-package-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-package-trust-center.yml
- group: other
  href: https://artifacts.apis.io/microsoft-package/capabilities/microsoft-package-capability-edges.yml
  title: Microsoft Package Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-package-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-package/plans/microsoft-package-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-package-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-package/rate-limits/microsoft-package-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-package-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-package/finops/microsoft-package-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-package-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-package/agentic-access/microsoft-package-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-package-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-package/security/microsoft-package-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-package-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-package/security/microsoft-package-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-package-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-package/authentication/microsoft-package-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-package-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/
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
- group: commercial
  href: https://artifacts.apis.io/microsoft-package/terms/microsoft-package-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-package-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-package/privacy/microsoft-package-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-package-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-package/compliance/microsoft-package-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-package-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-package/eligibility/microsoft-package-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-package-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-package/ai-preferences/microsoft-package-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-package-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-package/data-license/microsoft-package-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-package-data-license.yml
coverage:
  checked: '2026-11-12'
  detail: NuGet's V3 protocol is documented in prose on learn.microsoft.com and served from the api.nuget.org service index, but Microsoft publishes no OpenAPI for it, so the repo's contracts are docs-generated and this pass found nothing new since the 2026-11-04 profile.
  evidence:
  - status: 200
    url: https://api.nuget.org/v3/index.json
  - status: 200
    url: https://learn.microsoft.com/en-us/nuget/api/rate-limits
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-15'
description: A collection of Microsoft package management APIs covering NuGet, Windows Package Manager (WinGet), Microsoft Store, and Azure Artifacts for managing and distributing software packages across Microsoft platforms.
finops:
- has_sources: false
  method: generated
  name: Microsoft Package Finops
  primary_unit: request
  service_category: API
  slug: microsoft-package-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-package.png
json_schemas:
- name: SearchResponse
  property_count: 2
  slug: microsoft-package-search-response
- name: ServiceIndex
  property_count: 2
  slug: microsoft-package-service-index
jsonld:
- class_count: 2
  name: Microsoft Package Context
  property_count: 4
  slug: microsoft-package-context
layout: provider
modified: '2026-04-28'
name: Microsoft Package
nav: Providers
network: true
overview: 'Microsoft Package is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including PackageContent API, Registration API, Search API, and 5 more. Tagged areas include Azure Artifacts, Developer Tools, Microsoft, NuGet, and Package Management.


  The Microsoft Package catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Package''s developer surface includes changelog, engineering blog, getting-started guide, documentation, authentication, developer portal, support, and 34 more developer resources.'
plans:
- name: Microsoft Package Plans Pricing
  plan_count: 3
  slug: microsoft-package-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 7
  name: Microsoft Package Rate Limits
  slug: microsoft-package-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Microsoft Package API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: microsoft-package-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 53.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.06
  coverage:
    artifact_dirs: 34
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 44.2
    discoverability: 91.1
    operational_transparency: 57.1
  previous_composite: 57.1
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/microsoft-package/microsoft-package-2026-06-20T185523.png
security:
- kind: authentication
  name: Microsoft Package Authentication
  slug: microsoft-package-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Microsoft Package Domain Security
  slug: microsoft-package-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Package Vulnerability Disclosure
  slug: microsoft-package-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Package Trust Center
  slug: microsoft-package-trust-center
  summary_line: GDPR
slug: microsoft-package
tags:
- Azure Artifacts
- Developer Tools
- Microsoft
- NuGet
- Package Management
- Win Get
website: https://www.microsoft.com/
---
