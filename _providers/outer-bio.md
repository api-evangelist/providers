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
  href: https://artifacts.apis.io/outer-bio/hosts/outer-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outer-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/outer-bio/vendors/outer-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/outer-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/outer-bio/security/outer-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outer-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outerbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outerbio.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://outerbio.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/outer-biosciences
coverage:
  checked: '2026-12-23'
  detail: Outer Bio sells skin-biology discovery (living human skin models, screening and bioactive compounds) through research partnerships; its site outerbio.com has no developer, docs or API pages, and api.outerbio.com does not resolve.
  evidence:
  - status: 200
    url: https://outerbio.com/
  - status: 200
    url: https://outerbio.com/data-and-ai
  - status: 200
    url: https://outerbio.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Outer Bio is a skin-biology discovery company that pairs machine learning with YUNA, its platform of full-thickness ex vivo human skin kept viable for four weeks, plus automated in vitro phenotype screening, to discover new mechanisms and bioactive compounds for anti-aging, regeneration, barrier function and inflammation. It partners with biotech, pharma, skincare, cosmetics and ingredient suppliers on research collaborations. It publishes no public API or developer program.
image: https://cdn.sanity.io/images/2l9wltmn/production/1d7af6cfe2bb9a29ea26b6214eaf73a122e172ae-2998x2000.jpg
layout: provider
modified: '2026-12-23'
name: Outer Bio
nav: Providers
network: true
overview: Outer Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Skincare, Machine Learning, and Drug Discovery.
random_paper: 38
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Outer Bio Domain Security
  slug: outer-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: outer-bio
tags:
- Company
- Biotechnology
- Skincare
- Machine Learning
- Drug Discovery
- Life Sciences
website: https://www.outerbio.com/
---
