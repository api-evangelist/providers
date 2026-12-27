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
- group: auth
  href: https://artifacts.apis.io/xpo-logistics/security/xpo-logistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xpo-logistics-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xpologistics
- group: company
  title: ''
  type: Website
  url: https://www.xpo.com
- group: other
  title: ''
  type: Customers
  url: https://www.xpo.com/customers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.xpo.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.xpo.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xpo.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xpo.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.xpo.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xpo
- group: other
  title: ''
  type: X
  url: https://twitter.com/XPOLogistics
created: '2026-03-24'
description: 'XPO Logistics, Inc. is a leading provider of less-than-truckload (LTL) transportation in North America. The company offers freight transportation through a proprietary network of service centers and uses technology to drive efficiency for more than 50,000 customers. XPO Logistics historically operated as part of XPO, Inc. (NYSE: XPO), the publicly traded company that spun off GXO Logistics (contract logistics) in 2021 and RXO (brokerage) in 2022, leaving XPO focused on LTL trucking. XPO Logistics does not currently publish a public developer API or developer portal; integrations are arranged through enterprise account managers.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xpo-logistics.png
layout: provider
modified: '2026-05-03'
name: XPO Logistics
nav: Providers
network: true
overview: 'XPO Logistics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fortune 500, Freight, LTL, and Logistics.


  XPO Logistics'' developer surface includes changelog, engineering blog, and 9 more developer resources.'
press:
- date: ''
  title: XPO Logistics to present benefits of its technological ...
  url: https://europenews.xpo.com/en/2964/xpo-to-present-its-technological-solutions-at-the-11th-smart-energy-congress/
- date: ''
  title: XPO leans on AI to minimize miles, handling for LTL freight
  url: https://www.truckingdive.com/news/xpo-ai-technology-linehaul-optimization-improve-freight-flows/748248/
- date: ''
  title: XPO and Google Cloud Enter Into Multi-Year Partnership to ...
  url: https://www.prnewswire.com/news-releases/xpo-and-google-cloud-enter-into-multi-year-partnership-to-build-faster-more-efficient-supply-chains-301561712.html
- date: ''
  title: How Is Technology Changing the Logistics Industry?
  url: https://europenews.xpo.com/en/2945/supply-chains-are-more-digital-than-you-think/
- date: ''
  title: XPO Logistics Announces Four New Technology Initiatives ...
  url: https://investors.xpo.com/news-releases/news-release-details/xpo-logistics-announces-four-new-technology-initiatives-less/
random_paper: 5
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.12
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 19.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xpo-logistics/xpo-logistics-2026-06-20T201713.png
security:
- kind: domain-security
  name: XPO Logistics Domain Security
  slug: xpo-logistics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xpo-logistics
tags:
- Company
- Fortune 500
- Freight
- LTL
- Logistics
- Transportation
- Trucking
website: https://www.xpo.com
---
