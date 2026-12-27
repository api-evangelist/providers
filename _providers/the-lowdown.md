---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.thelowdown.com/feed
- group: auth
  href: https://artifacts.apis.io/the-lowdown/security/the-lowdown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-lowdown-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thelowdown.com
- group: company
  title: ''
  type: Blog
  url: https://thelowdown.com/blog
created: '2026-07-17'
description: The Lowdown is the UK's leading community-driven reproductive and sexual health platform for women, founded in 2019 by Alice Pelton. It enables people to review and research their health conditions, symptoms and medications so they can make more informed decisions, starting with contraception and expanding into menopause, fertility, PCOS, endometriosis, periods and weight care. The platform combines scientific information with a unique dataset of thousands of community reviews and hundreds of thousands of data points on lived experience across dozens of contraceptive methods and brands, alongside medical advice and online prescriptions. It is free to use, monetising through partnerships with the NHS, women's health innovators and clinical trial recruitment. The Lowdown was surfaced as a portfolio company of Speedinvest and added to the API Evangelist network for enrichment; it is a consumer web platform and currently exposes no public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-lowdown.png
layout: provider
modified: '2026-10-06'
name: The Lowdown
nav: Providers
network: true
overview: 'The Lowdown is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Women''s Health, Femtech, Reproductive Health, and Contraception.


  The Lowdown''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 5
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
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-lowdown/the-lowdown-2026-09-02T163358.png
security:
- kind: domain-security
  name: The Lowdown Domain Security
  slug: the-lowdown-domain-security
  summary_line: TLSv1.2 · DMARC
slug: the-lowdown
tags:
- Company
- Women's Health
- Femtech
- Reproductive Health
- Contraception
- Digital Health
- Healthcare
- Consumer
website: https://thelowdown.com
---
