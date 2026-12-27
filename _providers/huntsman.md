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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/huntsman/hosts/huntsman-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/huntsman-hosts.yml
- group: other
  href: https://artifacts.apis.io/huntsman/vendors/huntsman-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/huntsman-vendors.yml
- group: auth
  href: https://artifacts.apis.io/huntsman/security/huntsman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huntsman-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/huntsman
- group: company
  title: ''
  type: Website
  url: https://www.huntsman.com/
- group: company
  title: ''
  type: Blog
  url: https://www.huntsman.com/news/media-releases/rss
created: '2026-03-24'
description: Huntsman Corporation is a publicly traded global chemical manufacturer of differentiated and specialty chemicals serving a diverse range of consumer and industrial end markets, with operating segments in polyurethanes, performance products, and advanced materials. Huntsman maintains a Technology Portal for partner collaborations, but no public developer APIs have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/huntsman.png
layout: provider
modified: '2026-04-28'
name: Huntsman
nav: Providers
network: true
overview: 'Huntsman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Chemicals, Manufacturing, Materials, Specialty Chemicals, and Fortune 500.


  Huntsman''s developer surface includes engineering blog and 5 more developer resources.'
press:
- date: ''
  title: Huntsman Announces First Quarter 2026 Earnings
  url: https://www.huntsman.com/news/media-releases/detail/623/huntsman-announces-first-quarter-2026-earnings
- date: ''
  title: Huntsman Corporation Appoints Amy Smedley as Executive Vice President, General Counsel & Secretary
  url: https://www.huntsman.com/news/media-releases/detail/616/huntsman-corporation-appoints-amy-smedley-as-executive-vice
- date: ''
  title: Huntsman Updates Fourth Quarter 2025 Outlook
  url: https://www.huntsman.com/news/media-releases/detail/615/huntsman-updates-fourth-quarter-2025-outlook
- date: ''
  title: How is Artificial Intelligence transforming cancer care? From ...
  url: https://www.facebook.com/HuntsmanCancerInstitute/videos/how-is-artificial-intelligence-transforming-cancer-care-from-improving-diagnoses/1104707831256623/
- date: ''
  title: Technology Portal
  url: https://www.huntsman.com/technology-portal
- date: ''
  title: Huntsman to Discuss Fourth Quarter 2025 Results on February 18, 2026
  url: https://www.huntsman.com/news/media-releases/detail/617/huntsman-to-discuss-fourth-quarter-2025-results-on-february
- date: ''
  title: Huntsman Turns Regulatory Compliance into Innovation Advancements for Aerospace OEMs
  url: https://www.huntsman.com/news/media-releases/detail/622/huntsman-turns-regulatory-compliance-into-innovation
- date: ''
  title: Huntsman Announces Fourth Quarter 2025 Earnings
  url: https://www.huntsman.com/news/media-releases/detail/618/huntsman-announces-fourth-quarter-2025-earnings
random_paper: 38
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huntsman/huntsman-2026-06-20T182949.png
security:
- kind: domain-security
  name: Huntsman Domain Security
  slug: huntsman-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huntsman
tags:
- Chemicals
- Manufacturing
- Materials
- Specialty Chemicals
- Fortune 500
website: https://www.huntsman.com/
---
