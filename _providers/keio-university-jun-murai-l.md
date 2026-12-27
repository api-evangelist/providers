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
  href: https://artifacts.apis.io/keio-university-jun-murai-l/hosts/keio-university-jun-murai-l-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keio-university-jun-murai-l-hosts.yml
- group: other
  href: https://artifacts.apis.io/keio-university-jun-murai-l/vendors/keio-university-jun-murai-l-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keio-university-jun-murai-l-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.keio.ac.jp/en/education/libraries/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keio.ac.jp/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.keio.ac.jp/en/news/
- group: company
  title: ''
  type: Blog
  url: https://www.keio.ac.jp/en/about/president/blog/
- group: auth
  href: https://artifacts.apis.io/keio-university-jun-murai-l/security/keio-university-jun-murai-l-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keio-university-jun-murai-l-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keio.ac.jp/en/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.keio.ac.jp/en/
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: Keio University, a prestigious private university in Japan founded in 1858, offers a wide range of undergraduate and graduate programs across disciplines such as law, economics, medicine, science and technology. It conducts extensive research, supports global collaborations, and provides comprehensive information for prospective students, alumni, and partners through its multilingual website.
image: https://www.keio.ac.jp/ogp-keio.webp
layout: provider
modified: '2026-11-29'
name: Keio University
nav: Providers
network: true
overview: 'Keio University is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, University, Japan, Research, and Alumni.


  Keio University''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keio-university-jun-murai-l/keio-university-jun-murai-l-2026-12-08T222605.png
security:
- kind: domain-security
  name: Keio University Domain Security
  slug: keio-university-jun-murai-l-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keio-university-jun-murai-l
tags:
- Education
- University
- Japan
- Research
- Alumni
website: https://www.keio.ac.jp/en/
---
