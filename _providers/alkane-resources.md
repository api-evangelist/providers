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
  href: https://artifacts.apis.io/alkane-resources/hosts/alkane-resources-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alkane-resources-hosts.yml
- group: auth
  href: https://artifacts.apis.io/alkane-resources/security/alkane-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkane-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alkres.com/
- group: other
  title: ''
  type: Leadership
  url: https://alkres.com/about/management/
- group: company
  title: ''
  type: Newsroom
  url: https://alkres.com/news-media/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alkres.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alkres.com/terms/
- group: other
  href: https://artifacts.apis.io/alkane-resources/privacy/alkane-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alkane-resources-privacy-policy.yml
created: '2026-10-21'
description: 'Alkane Resources Ltd (ASX: ALK, TSX: ALK, OTCQX: ALKRY) is an Australian gold and antimony producer headquartered in West Perth, Western Australia, operating three mines: the Tomingley gold mine in Central West New South Wales, the Costerfield gold-antimony operation in Central Victoria and the Björkdal gold mine in Sweden (the latter two added by its August 2025 merger with Mandalay Resources), and holding the Boda-Kaiser gold-copper project in New South Wales. Its site alkres.com publishes corporate, management, investor news, privacy and terms pages; no public developer API, documentation or developer portal was found.'
image: https://wp-alkane-2023.s3.ap-southeast-2.amazonaws.com/media/2023/04/DJI_0018-LR.jpg
layout: provider
modified: '2026-10-21'
name: Alkane Resources
nav: Providers
network: true
overview: Alkane Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Gold, Antimony, and Australia.
random_paper: 12
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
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
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alkane-resources/alkane-resources-2026-11-03T120634.png
security:
- kind: domain-security
  name: Alkane Resources Domain Security
  slug: alkane-resources-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alkane-resources
tags:
- Company
- Mining
- Gold
- Antimony
- Australia
- Natural Resources
- ASX Listed
website: https://alkres.com/
---
