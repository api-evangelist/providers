---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The SanDisk iXpand SDK enables third-party iOS application developers to access and manage iXpand Flash Drive storage through the Lightning interface. It provides File System APIs with a familiar file
  name: SanDisk iXpand SDK
  slug: sandisk-ixpand-sdk
- description: The SanDisk HQME (Home Quality Media Experience) SDK is based on the IEEE P2200/D2 draft standard for content storage and retrieval. It provides additional APIs beyond the standard to support advanced
  name: SanDisk HQME SDK
  slug: sandisk-hqme-sdk
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/sandisk/plans/sandisk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sandisk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sandisk/rate-limits/sandisk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sandisk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sandisk/finops/sandisk-finops.yml
  title: ''
  type: FinOps
  url: finops/sandisk-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/HQME-developer/SanDisk-HQME-SDK/issues
- group: auth
  href: https://artifacts.apis.io/sandisk/security/sandisk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandisk-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sandisk
- group: company
  title: ''
  type: Website
  url: https://www.sandisk.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.westerndigital.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SanDisk-Open-Source
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/westerndigitalcorporation
- group: operate
  title: ''
  type: Support
  url: https://support-en.sandisk.com
- group: design
  href: https://artifacts.apis.io/sandisk/vocabulary/sandisk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sandisk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sandisk/json-ld/sandisk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sandisk-context.jsonld
created: '2026-05-02'
description: SanDisk, a Western Digital brand, is a leading manufacturer of flash memory products including memory cards, USB flash drives, solid-state drives, and embedded storage solutions. SanDisk provides developer SDKs for integrating iXpand storage devices into iOS applications, enabling third-party app developers to access and manage iXpand Flash Drive storage through the Lightning interface. Western Digital also maintains the My Cloud Home platform with RESTful APIs for building off-device cloud storage applications.
finops:
- has_sources: false
  method: generated
  name: SanDisk Finops
  primary_unit: request
  service_category: API
  slug: sandisk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sandisk.png
jsonld:
- class_count: 4
  name: Sandisk Context
  property_count: 8
  slug: sandisk-context
layout: provider
modified: '2026-05-02'
name: SanDisk
nav: Providers
network: true
overview: 'SanDisk is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Flash Memory, Storage, SDK, Mobile, and Consumer Electronics.


  The SanDisk catalog on APIs.io includes 1 JSON-LD context.


  SanDisk''s developer surface includes support and 12 more developer resources.'
plans:
- name: SanDisk Plans Pricing
  plan_count: 3
  slug: sandisk-plans-pricing
press:
- date: ''
  title: SanDisk's next report carries a high bar
  url: https://www.facebook.com/TheStreet/posts/sandisks-next-report-carries-a-high-barsandisks-next-earnings-report-could-show-/1504098784644834/
- date: ''
  title: Sandisk, Western Digital Report Jumps in Third-Quarter ...
  url: https://www.wsj.com/business/earnings/sandisk-western-digital-report-jumps-in-third-quarter-profit-on-ai-data-storage-demand-fa592c02
- date: ''
  title: Inside Sandisk's Massive AI Shift (NASDAQ:SNDK)
  url: https://seekingalpha.com/article/4908371-inside-sandisks-massive-ai-shift
- date: ''
  title: Sandisk Reports Fiscal Second Quarter 2026 Financial ...
  url: https://investor.sandisk.com/news-releases/news-release-details/sandisk-reports-fiscal-second-quarter-2026-financial-results
- date: ''
  title: Sandisk Announces Launch of Secondary Offering ...
  url: https://investor.sandisk.com/news-releases/news-release-details/sandisk-announces-launch-secondary-offering-common-stock-0
random_paper: 29
rate_limits:
- limit_count: 5
  name: SanDisk Rate Limits
  slug: sandisk-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 7.9
    developer_ergonomics: 24.4
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sandisk/sandisk-2026-06-20T193405.png
security:
- kind: domain-security
  name: SanDisk Domain Security
  slug: sandisk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sandisk
tags:
- Flash Memory
- Storage
- SDK
- Mobile
- Consumer Electronics
- Fortune 500
website: https://www.sandisk.com
---
