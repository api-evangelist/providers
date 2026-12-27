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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/genecis-bio/hosts/genecis-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genecis-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/genecis-bio/vendors/genecis-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genecis-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genecis-bio/security/genecis-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genecis-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genecis.co/
created: '2026-12-16'
description: Genecis Bioindustries Inc. (Genecis Bio) is a Toronto-based, Y Combinator-backed climate biotech company that uses a two-stage microbial fermentation to turn organic food waste into PHA (polyhydroxyalkanoate), a biodegradable biopolymer for single-use items, packaging, automotive and textile parts and medical applications, plus microencapsulation technology used by its consumer brands Folly Nutrition and Health Journi. Its website is a holding page and it publishes no public API or developer documentation.
image: https://genecisbio.wpenginepowered.com/wp-content/plugins/genecis-holding-page/assets/favicon.png
layout: provider
modified: '2026-12-16'
name: Genecis Bioindustries
nav: Providers
network: true
overview: Genecis Bioindustries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Climate Tech, Bioplastics, and PHA.
plans:
- name: Genecis Bioindustries Plans Pricing
  plan_count: 0
  slug: genecis-bio-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Genecis Bioindustries Rate Limits
  slug: genecis-bio-rate-limits
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: derived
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
  name: Genecis Bioindustries Domain Security
  slug: genecis-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genecis-bio
tags:
- Company
- Biotechnology
- Climate Tech
- Bioplastics
- PHA
- Biomaterials
- Waste To Value
website: https://www.genecis.co/
---
