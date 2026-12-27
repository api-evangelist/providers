---
access_model:
  confidence: high
  label: Contact sales for API credentials
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://ofp.adx.opera.com/openapi/inventory/v1
  baseurl_source: declared
  description: Publisher app and placement (inventory) management.
  name: Opera Inventory API
  slug: opera-inventory-api
- baseURL: https://cb.adx.opera.com
  baseurl_source: declared
  description: Server-to-server conversion event reporting.
  name: Opera Marketing API
  slug: opera-marketing-api
- baseURL: https://ofa.adx.opera.com/oapi/v1
  baseurl_source: declared
  description: Advertiser reporting on campaign performance.
  name: Opera Report API
  slug: opera-report-api
- baseURL: https://ofp.adx.opera.com/openapi/inventory/v1
  baseurl_source: declared
  description: DSP-side exchange performance reporting.
  name: Opera DSP Report API
  slug: opera-dspreport-api
- baseURL: https://ofp.adx.opera.com/openapi/inventory/v1
  baseurl_source: declared
  description: Publisher revenue and delivery reporting.
  name: Opera Publisher Report API
  slug: opera-publisherreport-api
- baseURL: https://ofp.adx.opera.com/openapi/inventory/v1
  baseurl_source: declared
  description: TUS resumable upload session lifecycle.
  name: Opera Upload API
  slug: opera-upload-api
- baseURL: https://ofp.adx.opera.com/openapi/inventory/v1
  baseurl_source: declared
  description: Listing and inspecting uploads.
  name: Opera File Management API
  slug: opera-file-management-api
artifact_total: 22
collections:
- collection_type: open
  name: Opera Ads Open Inventory API
  slug: open-opera-inventory-api
- collection_type: open
  name: Opera Ads Open Inventory Marketing API
  slug: open-opera-marketing-api
- collection_type: open
  name: Opera Ads Open Inventory Report API
  slug: open-opera-report-api
common:
- group: other
  href: https://artifacts.apis.io/opera/overlays/opera-ads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opera-ads-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/opera/authentication/opera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opera/security/opera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opera/security/opera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opera-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.opera.com/policy/
- group: build
  href: https://artifacts.apis.io/opera/packages/opera-packages.yml
  title: ''
  type: Packages
  url: packages/opera-packages.yml
- group: build
  href: https://artifacts.apis.io/opera/packages/opera-packages.yml
  title: ''
  type: SDKs
  url: packages/opera-packages.yml
- group: agent
  href: https://artifacts.apis.io/opera/mcp/opera-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/opera-mcp.yml
- group: build
  href: https://artifacts.apis.io/opera/mcp/opera-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opera-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opera/llms/opera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opera-llms.txt
- group: agent
  href: https://artifacts.apis.io/opera/well-known/opera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opera-well-known.yml
- group: auth
  href: https://artifacts.apis.io/opera/well-known/opera-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opera-security.txt
- group: design
  href: https://artifacts.apis.io/opera/conformance/opera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opera-conformance.yml
- group: design
  href: https://artifacts.apis.io/opera/errors/opera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opera/errors/opera-sdk-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/opera-sdk-error-codes.yml
- group: design
  href: https://artifacts.apis.io/opera/lifecycle/opera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opera/conventions/opera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opera-conventions.yml
- group: design
  href: https://artifacts.apis.io/opera/data-model/opera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opera-data-model.yml
- group: agent
  href: https://artifacts.apis.io/opera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/opera/rate-limits/opera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opera/plans/opera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opera/changelog/opera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opera-changelog.yml
- group: start
  href: https://artifacts.apis.io/opera/sandbox/opera-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opera-sandbox.yml
- group: design
  href: https://artifacts.apis.io/opera/components/opera-components.yml
  title: ''
  type: Components
  url: components/opera-components.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.adx.opera.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.adx.opera.com/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.adx.opera.com/advertiser/report-api
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.adx.opera.com/publisher/onboarding/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/operaads
- group: company
  title: ''
  type: Blog
  url: https://blogs.opera.com/ads/
- group: operate
  title: ''
  type: Support
  url: https://help.opera.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://admanager.opera.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opera.com/ads
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opera.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opera.com/privacy
- group: company
  title: ''
  type: Website
  url: https://opera.com/
- group: commercial
  href: https://artifacts.apis.io/opera/terms/opera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opera/privacy/opera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opera/eligibility/opera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/opera/data-license/opera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opera-data-license.yml
created: '2026-07-17'
description: 'Opera is the Norway-based, Nasdaq-listed (OPRA) maker of the Opera, Opera GX, Opera Air, Opera Mini and Opera Neon web browsers, and the operator of the Opera Ads advertising and monetization platform. Opera Ads exposes six documented HTTP APIs: an advertiser Report API for daily campaign performance, a publisher Inventory Management API for apps and placements, a publisher OFP Report API for revenue and delivery, an ADX DSP Report API for exchange performance, a server-to-server Marketing API for conversion postbacks, and a TUS 1.0.0 resumable File Upload API. Around them sit Android and iOS ad SDKs with mediation adapters for AdMob, AppLovin MAX, TopOn, TradPlus and LevelPlay, an OpenRTB/ADX exchange with Prebid.js and Prebid Server adapters, a web JS ad tag, first-party Go OpenRTB and VAST libraries, and the self-serve Opera Ad Manager console. Authentication differs per API — bearer token, token query parameter, X-API-Key or HMAC signature — and every credential is issued
  by contacting Opera Ads.'
finops:
- has_sources: true
  method: derived
  name: Opera Finops
  primary_unit: ''
  service_category: ''
  slug: opera-finops
  template: true
image: https://github.com/operaads.png
layout: provider
modified: '2026-08-13'
name: Opera
nav: Providers
network: true
overview: 'Opera publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Inventory API, Marketing API, Report API, and 4 more. Tagged areas include Company, Consumer Technology, Advertising, AdTech, and Browser.


  The Opera catalog on APIs.io includes 1 Spectral governance ruleset.


  Opera''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Opera Plans Pricing
  plan_count: 0
  slug: opera-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Opera Rate Limits
  slug: opera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Opera API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 4
  slug: opera-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.66
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 19.1
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 49.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/opera/opera-2026-08-17T083429.png
security:
- kind: authentication
  name: Opera Authentication
  slug: opera-authentication
  summary_line: http/apiKey/custom-hmac/unauthenticated · 5 schemes
- kind: domain-security
  name: Opera Domain Security
  slug: opera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opera Vulnerability Disclosure
  slug: opera-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 5
skills:
- name: Pull an Opera Ads daily campaign report
  slug: opera-daily-campaign-report
  url: https://artifacts.apis.io/opera/skills/opera-daily-campaign-report.md
- name: Register an Opera Ads app and placement
  slug: opera-manage-inventory
  url: https://artifacts.apis.io/opera/skills/opera-manage-inventory.md
- name: Pull an Opera Ads publisher revenue report
  slug: opera-publisher-revenue-report
  url: https://artifacts.apis.io/opera/skills/opera-publisher-revenue-report.md
- name: Report a conversion event to Opera Ads
  slug: opera-report-conversion
  url: https://artifacts.apis.io/opera/skills/opera-report-conversion.md
- name: Upload a large file to Opera Ads with resume
  slug: opera-resumable-file-upload
  url: https://artifacts.apis.io/opera/skills/opera-resumable-file-upload.md
slug: opera
tags:
- Company
- Consumer Technology
- Advertising
- AdTech
- Browser
- Monetization
- OpenRTB
- Marketing
- Mobile SDK
- Header Bidding
- Publisher Monetization
- Reporting
website: https://opera.com/
---
