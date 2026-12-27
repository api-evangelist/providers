---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Microsoft Stream (on SharePoint) provides video management capabilities through Microsoft Graph and SharePoint APIs. Videos are stored in OneDrive and SharePoint, enabling developers to upload, manage
  name: Microsoft Graph Stream Video API
  slug: graph-video-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azurenetworkingblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: agent
  href: https://artifacts.apis.io/microsoft-stream/llms/microsoft-stream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-stream-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-stream/well-known/microsoft-stream-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-stream-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-stream/well-known/microsoft-stream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-stream-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-stream/hosts/microsoft-stream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-stream-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-stream/vendors/microsoft-stream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-stream-vendors.yml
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
- group: auth
  href: https://artifacts.apis.io/microsoft-stream/security/microsoft-stream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-stream-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-stream/rate-limits/microsoft-stream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-stream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-stream/finops/microsoft-stream-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-stream-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-stream/security/microsoft-stream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-stream-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: start
  title: ''
  type: Portal
  url: https://www.microsoft365.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-365/microsoft-stream
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/stream/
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
  href: https://artifacts.apis.io/microsoft-stream/terms/microsoft-stream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-stream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-stream/eligibility/microsoft-stream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-stream-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-stream/ai-preferences/microsoft-stream-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-stream-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-stream/data-license/microsoft-stream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-stream-data-license.yml
coverage:
  checked: '2026-11-12'
  detail: Microsoft Stream has no API or contract of its own since Stream (Classic) was retired; its docs at learn.microsoft.com/en-us/stream/ now redirect to Clipchamp, and video files are reached only through the generic Microsoft Graph driveItem and SharePoint APIs profiled under microsoft-graph.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/stream/
  - status: 404
    url: https://learn.microsoft.com/en-us/stream/streamnew/stream-api
  - status: 401
    url: https://graph.microsoft.com/mcp/v1
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Microsoft Stream is Microsoft 365's enterprise video service. Since the retirement of Stream (Classic), videos are ordinary files stored in OneDrive and SharePoint, and its documentation at learn.microsoft.com/en-us/stream/ now redirects to Microsoft Clipchamp. Stream publishes no API or contract of its own; programmatic access is through the Microsoft Graph drive/driveItem and SharePoint APIs, which are profiled under the microsoft-graph provider.
finops:
- has_sources: false
  method: generated
  name: Microsoft Stream Finops
  primary_unit: request
  service_category: API
  slug: microsoft-stream-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-stream.png
layout: provider
modified: '2026-04-28'
name: Microsoft Stream
nav: Providers
network: true
overview: 'Microsoft Stream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Microsoft, Microsoft 365, Streaming, Video, and Enterprise Video.


  Microsoft Stream''s developer surface includes engineering blog, getting-started guide, changelog, developer portal, documentation, authentication, support, and 20 more developer resources.'
plans:
- name: Microsoft Stream Plans Pricing
  plan_count: 0
  slug: microsoft-stream-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Microsoft Stream Rate Limits
  slug: microsoft-stream-rate-limits
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 85.7
    operational_transparency: 47.6
  previous_composite: 31.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microsoft-stream/microsoft-stream-2026-06-20T185535.png
security:
- kind: domain-security
  name: Microsoft Stream Domain Security
  slug: microsoft-stream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Stream Vulnerability Disclosure
  slug: microsoft-stream-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: microsoft-stream
tags:
- Microsoft
- Microsoft 365
- Streaming
- Video
- Enterprise Video
- SharePoint
website: https://www.microsoft.com/en-us/microsoft-365/microsoft-stream
---
