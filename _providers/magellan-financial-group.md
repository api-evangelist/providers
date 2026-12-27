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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/magellan-financial-group/hosts/magellan-financial-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magellan-financial-group-hosts.yml
- group: auth
  href: https://artifacts.apis.io/magellan-financial-group/security/magellan-financial-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magellan-financial-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magellanfinancialgroup.com/
- group: company
  title: ''
  type: AboutUs
  url: https://magellanfinancialgroup.com/about/
- group: company
  title: ''
  type: InvestorRelations
  url: https://magellanfinancialgroup.com/shareholder-centre/
- group: operate
  title: ''
  type: Support
  url: https://magellanfinancialgroup.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magellanfinancialgroup.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magellanfinancialgroup.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magellan-financial-group/
- group: company
  title: Magellan Investment Partners
  type: Website
  url: https://magellaninvestmentpartners.com/
created: '2026-10-21'
description: 'Magellan Financial Group Ltd ("MFG", ASX: MFG) is an Australian financial services group operating across Financial Markets, Corporate Finance and Investment Management, with over 550 people and more than $40 billion in assets under management. Its investment management business trades as Magellan Investment Partners (global equities, global listed infrastructure, Australian equities via Airlie, systematic equities via Vinva, and Barrenjoey Private Capital), and it merged with Barrenjoey Capital Partners on 1 July 2026. The board proposed renaming the company Barrenjoey Group Limited (ticker BJY), subject to a shareholder vote at the 22 October 2026 AGM. No public developer API is published.'
image: https://magellanfinancialgroup.com/sites/magellanfg/cache/file/BDF16750-79F8-421B-850B9E3E6AE6F263_ogimage.jpg
layout: provider
modified: '2026-10-22'
name: Magellan Financial Group
nav: Providers
network: true
overview: 'Magellan Financial Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Investment Management, Asset Management, and Funds Management.


  Magellan Financial Group''s developer surface includes support and 9 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magellan-financial-group/magellan-financial-group-2026-11-03T135223.png
security:
- kind: domain-security
  name: Magellan Financial Group Domain Security
  slug: magellan-financial-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magellan-financial-group
tags:
- Company
- Financial Services
- Investment Management
- Asset Management
- Funds Management
- Corporate Finance
- Australia
- ASX Listed
website: https://magellanfinancialgroup.com/
---
