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
  href: https://artifacts.apis.io/visualcomfort/hosts/visualcomfort-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visualcomfort-hosts.yml
- group: other
  href: https://artifacts.apis.io/visualcomfort/vendors/visualcomfort-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visualcomfort-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/visualcomfort
- group: auth
  href: https://artifacts.apis.io/visualcomfort/security/visualcomfort-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visualcomfort-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visualcomfort.com
coverage:
  checked: '2026-12-15'
  detail: Visual Comfort & Co. provides lighting products and has no public developer API.
  evidence:
  - status: 200
    url: https://www.visualcomfort.com
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Visual Comfort & Co. is a premier resource of designer lighting, offering an extensive collection of high‑end light fixtures including pendant lights, chandeliers, and modern luminaires. The company focuses on delivering premium design aesthetics combined with quality craftsmanship, catering to interior designers, architects, and homeowners seeking stylish illumination solutions. Their online catalog showcases a curated selection of brands and custom lighting options, supported by free standard shipping and dedicated customer service.
image: https://www.visualcomfort.com/media_10463e4f6d5136fecae7efec0bba19df1d5091e31.jpg?width=1200&format=pjpg&optimize=medium
layout: provider
modified: '2026-12-14'
name: Visual Comfort & Co.
nav: Providers
network: true
overview: Visual Comfort & Co. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lighting, Design, E-Commerce, Homes, and Premium.
random_paper: 22
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Visual Comfort & Co. Domain Security
  slug: visualcomfort-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visualcomfort
tags:
- Lighting
- Design
- E-Commerce
- Homes
- Premium
website: https://visualcomfort.com
---
