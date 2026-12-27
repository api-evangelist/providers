---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/msc-industrial-direct/security/msc-industrial-direct-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/msc-industrial-direct-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/msc-industrial-direct/security/msc-industrial-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/msc-industrial-direct-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/msc-industrial-supply
- group: company
  title: ''
  type: Website
  url: https://www.mscdirect.com
- group: operate
  title: ''
  type: Contact
  url: https://www.mscdirect.com/customerservice/contactus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mscdirect.com/info/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mscdirect.com/info/privacypolicy
created: '2026-03-24'
description: MSC Industrial Direct is one of the largest industrial product distributors in North America, providing metalworking, maintenance, repair, and operations products and services to manufacturers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/msc-industrial-direct.png
layout: provider
modified: '2026-04-28'
name: MSC Industrial Direct
nav: Providers
network: true
overview: MSC Industrial Direct is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Distribution, Industrial, Maintenance, Manufacturing, and Metalworking.
press:
- date: ''
  title: MSC Industrial Supply Co. to Webcast Review of Fiscal 2026 ...
  url: https://www.the-leader.com/press-release/story/43055/msc-industrial-supply-co-to-webcast-review-of-fiscal-2026-second-quarter-results/
- date: ''
  title: MSC Industrial Announces Agreement with Jacobson ...
  url: https://www.prnewswire.com/news-releases/msc-industrial-announces-agreement-with-jacobsongershwind-family-to-exchange-high-vote-stock-and-eliminate-dual-class-share-structure-301856491.html
- date: ''
  title: MSC Industrial Supply Co. To Webcast Review of Fiscal 2026 ...
  url: https://www.poughkeepsiejournal.com/press-release/story/14535/msc-industrial-supply-co-to-webcast-review-of-fiscal-2026-first-quarter-results/
- date: ''
  title: 'MSC Industrial Direct at Baird Conference: Strategic ...'
  url: https://www.investing.com/news/transcripts/msc-industrial-direct-at-baird-conference-strategic-growth-and-ai-focus-93CH-4349484
- date: ''
  title: MSC Industrial Supply Co. to Webcast Review of Fiscal 2026 ...
  url: https://www.thepublicopinion.com/press-release/story/40988/msc-industrial-supply-co-to-webcast-review-of-fiscal-2026-second-quarter-results/
random_paper: 15
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 5.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/msc-industrial-direct/msc-industrial-direct-2026-06-20T185850.png
security:
- kind: domain-security
  name: MSC Industrial Direct Domain Security
  slug: msc-industrial-direct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MSC Industrial Direct Vulnerability Disclosure
  slug: msc-industrial-direct-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: msc-industrial-direct
tags:
- Distribution
- Industrial
- Maintenance
- Manufacturing
- Metalworking
- MRO
- Procurement
- Fortune 1000
website: https://www.mscdirect.com
---
