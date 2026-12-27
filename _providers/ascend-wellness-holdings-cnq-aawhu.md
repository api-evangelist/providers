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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/ascend-wellness-holdings-cnq-aawhu/hosts/ascend-wellness-holdings-cnq-aawhu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ascend-wellness-holdings-cnq-aawhu-hosts.yml
- group: other
  href: https://artifacts.apis.io/ascend-wellness-holdings-cnq-aawhu/vendors/ascend-wellness-holdings-cnq-aawhu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ascend-wellness-holdings-cnq-aawhu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ascend-wellness-holdings-cnq-aawhu/security/ascend-wellness-holdings-cnq-aawhu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascend-wellness-holdings-cnq-aawhu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awholdings.com/
- group: operate
  title: ''
  type: Support
  url: https://awholdings.com/contact-us/
- group: other
  title: ''
  type: Leadership
  url: https://awholdings.com/awh-corporate/management/
- group: company
  title: ''
  type: Newsroom
  url: https://investors.awholdings.com/news/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.awholdings.com/
- group: company
  title: ''
  type: Careers
  url: https://awholdings.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awholdings.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awholdings.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ascendwellnessholdings/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AWHoldings
coverage:
  checked: '2026-12-09'
  detail: awholdings.com is a WordPress corporate site whose only machine-readable surface is the stock WordPress/Elementor REST index at /wp-json/ (a CMS, not a developer program); the sitemap lists no API, docs or developer page, and investors.awholdings.com returns 403.
  evidence:
  - status: 200
    url: https://awholdings.com/
  - status: 200
    url: https://awholdings.com/sitemap.xml
  - status: 200
    url: https://awholdings.com/wp-json/
  - status: 403
    url: https://investors.awholdings.com/
  - status: 404
    url: https://awholdings.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Ascend Wellness Holdings, Inc. (AWH; listed on the CSE as AAWH.U) is a vertically integrated multistate cannabis operator with licenses and assets in Illinois, Michigan, Ohio, Massachusetts, New Jersey, Pennsylvania and Maryland. It owns and operates Ascend dispensaries and cultivation facilities, and produces in-house brands including Simply Herb, Ozone, Common Goods, Effin' and Royale. The company publishes no public API or developer program; its web presence is a WordPress corporate site, an investor relations site and the letsascend.com retail storefront.
image: https://awholdings.com/wp-content/uploads/2025/09/logo.png
layout: provider
modified: '2026-12-09'
name: Ascend Wellness Holdings
nav: Providers
network: true
overview: 'Ascend Wellness Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Retail, Dispensaries, and Cultivation.


  Ascend Wellness Holdings'' developer surface includes support, YouTube channel, and 11 more developer resources.'
plans:
- name: Ascend Wellness Holdings Plans Pricing
  plan_count: 0
  slug: ascend-wellness-holdings-cnq-aawhu-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Ascend Wellness Holdings Rate Limits
  slug: ascend-wellness-holdings-cnq-aawhu-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ascend Wellness Holdings Domain Security
  slug: ascend-wellness-holdings-cnq-aawhu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ascend-wellness-holdings-cnq-aawhu
tags:
- Company
- Cannabis
- Retail
- Dispensaries
- Cultivation
- Consumer Products
- Healthcare
website: https://awholdings.com/
---
