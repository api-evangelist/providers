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
api_count: 1
apis:
- description: Baebies provides diagnostic testing platforms; see their website for product information.
  name: Baebies API
  slug: baebies-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://baebies.com/feed/
- group: other
  href: https://artifacts.apis.io/baebies/hosts/baebies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baebies-hosts.yml
- group: other
  href: https://artifacts.apis.io/baebies/vendors/baebies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baebies-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baebies.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://baebies.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/baebies/security/baebies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baebies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baebies.com
- group: other
  href: https://artifacts.apis.io/baebies/privacy/baebies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baebies-privacy-policy.yml
coverage:
  checked: 2026-09-27
  detail: Baebies website provides only marketing pages with no machine‑readable API specification.
  evidence:
  - status: 0
    url: https://api.baebies.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Baebies is a diagnostics company specializing in digital microfluidics technology to deliver rapid, multifunctional point‑of‑care tests. Based in Durham, North Carolina, Baebies creates platforms such as the FINDER series for G6PD, Flu A/B, SARS‑CoV‑2, and Anti‑Factor Xa, aiming to bring high‑quality testing to laboratories and bedside settings worldwide.
layout: provider
modified: '2026-10-06'
name: Baebies
nav: Providers
network: true
overview: 'Baebies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Digital Microfluidics, Point of Care, and Healthcare.


  Baebies'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baebies/baebies-2026-10-11T101442.png
security:
- kind: domain-security
  name: Baebies Domain Security
  slug: baebies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: baebies
tags:
- Company
- Diagnostics
- Digital Microfluidics
- Point of Care
- Healthcare
website: https://baebies.com
---
