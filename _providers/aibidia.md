---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 27.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://tpai-api.aibidia.com
  baseurl_source: contract
  conformant_ops: 0
  description: The Aibidia TP AI API API from Aibidia — 1 operation(s) for aibidia tp ai api.
  name: Aibidia Aibidia TP AI API
  slug: aibidia-aibidia-tp-ai-api-api
- baseURL: https://tpai-api.aibidia.com
  baseurl_source: contract
  description: The Authorize API from Aibidia — 1 operation(s) for authorize.
  name: Aibidia Authorize API
  slug: aibidia-authorize-api
- baseURL: https://tpai-api.aibidia.com
  baseurl_source: contract
  description: The Create Session API from Aibidia — 1 operation(s) for create session.
  name: Aibidia Create Session API
  slug: aibidia-create-session-api
- baseURL: https://otpm-api.aibidia.com
  baseurl_source: declared
  description: The DataInjections API from Aibidia — 1 operation(s) for datainjections.
  name: Aibidia Data Injections API
  slug: aibidia-datainjections-api
- baseURL: https://otpm-api.aibidia.com
  baseurl_source: declared
  description: The ExtractTypes API from Aibidia — 1 operation(s) for extracttypes.
  name: Aibidia Extract Types API
  slug: aibidia-extracttypes-api
- baseURL: https://tpai-api.aibidia.com
  baseurl_source: contract
  conformant_ops: 0
  description: The Health API from Aibidia — 1 operation(s) for health.
  name: Aibidia Health API
  slug: aibidia-health-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/aibidia/capabilities/aibidia-capability-edges.yml
  title: Aibidia Business Capability Map
  type: CapabilityMap
  url: capabilities/aibidia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aibidia/overlays/aibidia-otp-management-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aibidia-otp-management-public-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aibidia/overlays/aibidia-tp-ai-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aibidia-tp-ai-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.aibidia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aibidia.my.site.com/help/support
- group: operate
  title: ''
  type: Support
  url: https://aibidia.my.site.com/help/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://aibidia.my.site.com/help/support
- group: docs
  title: ''
  type: APIReference
  url: https://otpm-api.aibidia.com/swagger/index.html
- group: start
  title: ''
  type: Login
  url: https://platform.aibidia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aibidia.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aibidia
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aibidia.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aibidia.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/aibidia/llms/aibidia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aibidia-llms.txt
- group: agent
  href: https://artifacts.apis.io/aibidia/well-known/aibidia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aibidia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aibidia/authentication/aibidia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aibidia-authentication.yml
- group: design
  href: https://artifacts.apis.io/aibidia/conventions/aibidia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aibidia-conventions.yml
- group: design
  href: https://artifacts.apis.io/aibidia/lifecycle/aibidia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aibidia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aibidia/conformance/aibidia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aibidia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aibidia/conformance/aibidia-conformance.yml
  title: ''
  type: Compliance
  url: conformance/aibidia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aibidia/security/aibidia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aibidia-domain-security.yml
- group: design
  href: https://artifacts.apis.io/aibidia/errors/aibidia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aibidia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aibidia/data-model/aibidia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aibidia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/aibidia/rate-limits/aibidia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aibidia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aibidia/plans/aibidia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aibidia-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/aibidia/packages/aibidia-packages.yml
  title: ''
  type: Packages
  url: packages/aibidia-packages.yml
- group: operate
  href: https://artifacts.apis.io/aibidia/changelog/aibidia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aibidia-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.aibidia.com/product-news
- group: agent
  href: https://artifacts.apis.io/aibidia/mcp/aibidia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aibidia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aibidia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/aibidia/terms/aibidia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aibidia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aibidia/privacy/aibidia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aibidia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aibidia/eligibility/aibidia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aibidia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aibidia/ai-preferences/aibidia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aibidia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aibidia/data-license/aibidia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aibidia-data-license.yml
created: '2026-09-13'
description: 'Aibidia is a Helsinki-based transfer pricing technology company whose cloud platform lets multinational enterprises manage transfer pricing policy, intercompany transaction data, documentation and country-by-country reporting in one place. The platform is delivered as a set of solution modules — TPDoc (documentation), CbCR, OTP Management, Strategic TP Management, Value Chain Analysis, Data Studio, Horizon and TP AI — behind a single Azure AD B2C sign-in at platform.aibidia.com, each backed by its own first-party API service on an aibidia.com subdomain. Aibidia publishes a small deliberately-public integration surface: the Public OTP Management API, which accepts automated multi-level segmentation data injections from a customer''s ERP or finance stack using an X-DATAINGESTION-API-KEY header. There is no open developer portal, no public API reference and no self-serve signup; the platform is sold to enterprise tax teams and the help centre and release notes sit behind client-rendered
  portals.'
finops:
- has_sources: true
  method: derived
  name: Aibidia Finops
  primary_unit: ''
  service_category: ''
  slug: aibidia-finops
  template: true
image: https://cdn.prod.website-files.com/652d101c1d03208622e683de/65686f3212a45fa956dd35a9_Social%20Share%20Aibidia.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 2 tools listed. A candidate, not confirmed as published by the provider.
  name: Aibidia MCP Server
  slug: aibidia-mcp-yml
modified: '2026-09-13'
name: Aibidia
nav: Providers
network: true
overview: 'Aibidia publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Aibidia TP AI API, Authorize API, Create Session API, and 3 more. Tagged areas include Company, Transfer Pricing, Tax Technology, Tax Compliance, and Regulatory Reporting.


  The Aibidia catalog on APIs.io includes 1 Spectral governance ruleset.


  Aibidia''s developer surface includes documentation, support, API reference, engineering blog, authentication, changelog, and 29 more developer resources.'
plans:
- name: Aibidia Plans Pricing
  plan_count: 0
  slug: aibidia-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Aibidia Rate Limits
  slug: aibidia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Aibidia API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: aibidia-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.1
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 51.4
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aibidia/aibidia-2026-10-11T093232.png
security:
- kind: authentication
  name: Aibidia Authentication
  slug: aibidia-authentication
  summary_line: apiKey/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Aibidia Domain Security
  slug: aibidia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: aibidia-load-segmentation-period
  slug: aibidia-load-segmentation-period
  url: https://artifacts.apis.io/aibidia/skills/aibidia-load-segmentation-period.md
slug: aibidia
tags:
- Company
- Transfer Pricing
- Tax Technology
- Tax Compliance
- Regulatory Reporting
- Country-by-Country Reporting
- Financial Data
- Enterprise Software
- Data Ingestion
- Finland
website: https://www.aibidia.com/
---
