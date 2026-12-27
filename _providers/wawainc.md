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
  href: https://artifacts.apis.io/wawainc/hosts/wawainc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wawainc-hosts.yml
- group: build
  href: https://artifacts.apis.io/wawainc/integrations/wawainc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wawainc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wawainc/vendors/wawainc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wawainc-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wawa
- group: auth
  href: https://artifacts.apis.io/wawainc/security/wawainc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wawainc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wawa.com/
- group: company
  title: ''
  type: About
  url: https://www.wawa.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.wawa.com/about-us/public-relations/2026-press-releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wawa.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://careers.wawa.com/us/en
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wawainc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wawa-inc-/
- group: company
  title: ''
  type: Facebook
  url: http://www.facebook.com/wawa
- group: company
  title: ''
  type: Instagram
  url: http://www.instagram.com/wawa
coverage:
  checked: '2026-12-24'
  detail: Wawa, Inc. is a convenience-store and fuel retailer. Its homepage and careers site link to no developer portal, API documentation or API reference. www.wawa.com puts deep paths behind an Imperva/Incapsula bot challenge (HTTP 403) that a browser user-agent also gets, so those pointers are live but unverified.
  evidence:
  - note: redirects to https://www.wawa.com/; meta description names Wawa; footer reads Wawa, Inc.
    status: 200
    url: https://wawa.com/
  - note: Incapsula bot challenge; linked from the Wawa, Inc. App Store listing
    status: 403
    url: https://www.wawa.com/privacy
  - note: Incapsula bot challenge; linked from careers.wawa.com
    status: 403
    url: https://www.wawa.com/about-us
  - note: Incapsula bot challenge; linked from the wawa.com homepage
    status: 403
    url: https://www.wawa.com/about-us/public-relations/2026-press-releases
  - status: 200
    url: https://careers.wawa.com/us/en
  - note: P856 official website https://www.wawa.com/
    status: 200
    url: https://www.wikidata.org/wiki/Special:ItemByTitle/enwiki/Wawa_(company)
  - note: 'REJECTED preflight candidate: Women Aligned With Abundance, an unrelated Connecticut coaching group'
    status: 200
    url: https://wawainc.org/
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Wawa, Inc. is a privately held American chain of convenience stores and gas stations. It started in the Philadelphia metropolitan area and is headquartered in Chester Heights, Pennsylvania, with stores along the East Coast of the United States. The stores sell Built-To-Order food, coffee, beverages, groceries and fuel. Customers can also order through the Wawa mobile app, online ordering at order.wawa.com, catering, delivery and the Wawa Rewards loyalty program. The company publishes no public developer program or API documentation. It is listed on the EquityZen secondary market as Wawa Inc.
image: https://s3.amazonaws.com/wawa-kentico-prod/wawa/media/misc/fbshare.jpg
layout: provider
modified: '2026-12-24'
name: Wawa, Inc.
nav: Providers
network: true
overview: 'Wawa, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Convenience Stores, Retail, Food Service, and Fuel.


  Wawa, Inc.''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wawa, Inc. Domain Security
  slug: wawainc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wawainc
tags:
- Company
- Convenience Stores
- Retail
- Food Service
- Fuel
- Gas Stations
- Loyalty Programs
- Mobile Ordering
website: https://www.wawa.com/
---
