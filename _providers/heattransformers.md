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
  href: https://artifacts.apis.io/heattransformers/hosts/heattransformers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heattransformers-hosts.yml
- group: other
  href: https://artifacts.apis.io/heattransformers/vendors/heattransformers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heattransformers-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.heattransformers.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heattransformers.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.heattransformers.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HeatTransformers
- group: auth
  href: https://artifacts.apis.io/heattransformers/security/heattransformers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heattransformers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heattransformers.com
coverage:
  checked: '2026-12-03'
  detail: No public API specifications or documentation were found on the provider's domains.
  evidence:
  - status: 404
    url: https://api.heattransformers.com
  - status: 404
    url: https://preview.api.heattransformers.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: HeatTransformers is a Dutch company focused on providing hybrid and all‑electric heat pump solutions to help Europe transition to a gas‑free future. Founded in 2019, the firm offers a range of products, from hybrid warmtepompen to monoblocks, and aims to make sustainable heating accessible for households and businesses. Their mission emphasizes reducing energy consumption, supporting renewable technologies, and contributing to a greener future across Europe.
image: https://cdn.prod.website-files.com/6672a42c875741950cee6732/67f685cf2861bcc17eb0ca67_Thumnail.jpg
layout: provider
modified: '2026-12-03'
name: HeatTransformers
nav: Providers
network: true
overview: 'HeatTransformers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Heat Pumps, Renewable Energy, Netherlands, and Sustainable Heating.


  HeatTransformers'' developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heattransformers/heattransformers-2026-12-08T214124.png
security:
- kind: domain-security
  name: HeatTransformers Domain Security
  slug: heattransformers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heattransformers
tags:
- Company
- Heat Pumps
- Renewable Energy
- Netherlands
- Sustainable Heating
website: https://www.heattransformers.com
---
