---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tomocube/vendors/tomocube-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tomocube-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/tomocube/plans/tomocube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tomocube-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tomocube/changelog/tomocube-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tomocube-changelog.yml
- group: other
  href: https://artifacts.apis.io/tomocube/hosts/tomocube-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tomocube-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tomocube.com/tomocube/news/150
- group: start
  title: ''
  type: GettingStarted
  url: https://featpaper.com/docs/en/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tomocube.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tomocube
- group: auth
  href: https://artifacts.apis.io/tomocube/security/tomocube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomocube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomocube.com
coverage:
  checked: '2026-12-23'
  detail: The main website contains no developer or API documentation and no machine‑readable spec could be found.
  evidence:
  - status: 200
    url: https://tomocube.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tomocube provides AI-powered, label‑free 3D holotomography imaging solutions for live cells, tissues, and organoids. Their HT‑X1 series enables researchers to capture quantitative phase‑contrast images without staining, supporting advanced analysis in biomedical research, drug discovery, and cell biology. The company focuses on delivering high‑resolution, real‑time volumetric data to accelerate scientific insights and innovation.
image: https://tomocube.com/tomocube/@resource/images/common/sns_share.png
layout: provider
modified: '2026-12-23'
name: Tomocube
nav: Providers
network: true
overview: 'Tomocube is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Holotomography, Live-Cell Imaging, and Cell Analysis.


  Tomocube''s developer surface includes changelog, getting-started guide, documentation, and 7 more developer resources.'
plans:
- name: Tomocube Plans Pricing
  plan_count: 4
  slug: tomocube-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 15.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 41.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tomocube Domain Security
  slug: tomocube-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tomocube
tags:
- Holotomography
- Live-Cell Imaging
- Cell Analysis
website: https://tomocube.com
---
