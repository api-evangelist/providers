---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  - '{''url'': ''https://www.adcolony.com/'', ''status'': 308, ''note'': ''declared website redirects to https://www.digitalturbine.com/ — a different registrable domain (adcolony.com -> digitalturbine.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Adcolony V4Vc Webhooks
  slug: adcolony-v4vc-webhooks
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AdColony/AdColony-iOS-SDK/releases
- group: company
  title: ''
  type: Website
  url: https://www.adcolony.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdColony
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AdColony/AdColony-iOS-SDK
- group: build
  href: https://artifacts.apis.io/adcolony/packages/adcolony-packages.yml
  title: ''
  type: Packages
  url: packages/adcolony-packages.yml
- group: build
  href: https://artifacts.apis.io/adcolony/packages/adcolony-packages.yml
  title: ''
  type: SDKs
  url: packages/adcolony-packages.yml
- group: design
  href: https://artifacts.apis.io/adcolony/lifecycle/adcolony-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adcolony-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adcolony/lifecycle/adcolony-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adcolony-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/adcolony/security/adcolony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adcolony-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/adcolony/changelog/adcolony-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adcolony-changelog.yml
- group: design
  href: https://artifacts.apis.io/adcolony/asyncapi/adcolony-v4vc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adcolony-v4vc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/adcolony/conformance/adcolony-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adcolony-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adcolony/conformance/adcolony-conformance.yml
  title: ''
  type: Compliance
  url: conformance/adcolony-conformance.yml
- group: design
  href: https://artifacts.apis.io/adcolony/conventions/adcolony-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adcolony-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/adcolony/plans/adcolony-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adcolony-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adcolony/rate-limits/adcolony-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adcolony-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/adcolony/llms/adcolony-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adcolony-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/AdColony/AdColony-Android-SDK/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/AdColony/AdColony-Android-SDK/wiki/Project-Setup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalturbine.com/legal/privacy-policy
coverage:
  checked: '2026-08-12'
  detail: AdColony was absorbed into Digital Turbine's DT Exchange, so every path on adcolony.com now 308-redirects to digitalturbine.com and the one HTTP API it shipped — the Publisher Reporting API v2.3 — survives only as a PDF link on a support host that no longer accepts connections.
  evidence:
  - status: 308
    url: https://www.adcolony.com/
  - status: 0
    url: https://support.adcolony.com/wp-content/uploads/2019/07/AdColony-Publisher-Reporting-API-v2.3_Nov222016.pdf
  - status: 200
    url: https://github.com/AdColony/AdColony-Android-SDK/wiki/Publisher-Reporting-API
  - status: 403
    url: https://adcolony-www-common.s3.amazonaws.com/Javadoc/4.8.0/index.html
  reason: defunct
  state: none
created: '2026-07-17'
description: AdColony was a mobile advertising and app-monetization company known for its high-definition video and interactive (Aurora HD) mobile ad SDKs and its Publisher and Advertiser reporting APIs. AdColony was acquired by Digital Turbine in 2021; adcolony.com and its developer support/docs hosts now 308-redirect to digitalturbine.com, so the historical reporting-API and helpdesk documentation is no longer served. The first-party AdColony mobile ads SDKs for iOS (CocoaPods) and Android (Maven Central) remain published, and the iOS SDK source remains archived on GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adcolony.png
layout: provider
modified: '2026-08-12'
name: AdColony
nav: Providers
network: true
overview: 'AdColony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Mobile Advertising, AdTech, and SDK.


  The AdColony catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  AdColony''s developer surface includes changelog, documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: AdColony Plans Pricing
  plan_count: 0
  slug: adcolony-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: AdColony Rate Limits
  slug: adcolony-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.66
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 33.3
  previous_composite: 29.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adcolony/adcolony-2026-07-25T181608.png
security:
- kind: domain-security
  name: AdColony Domain Security
  slug: adcolony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adcolony
tags:
- Company
- Advertising
- Mobile Advertising
- AdTech
- SDK
- Monetization
- Mobile
website: https://www.adcolony.com/
---
