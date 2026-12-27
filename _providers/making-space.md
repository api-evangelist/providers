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
  href: https://artifacts.apis.io/making-space/hosts/making-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/making-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/making-space/vendors/making-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/making-space-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makingspace.org/terms--conditions.html
- group: auth
  href: https://artifacts.apis.io/making-space/security/making-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/making-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.makingspace.org/
coverage:
  checked: '2026-12-15'
  detail: Making Space is a charitable craft organization with no developer program or public API.
  evidence:
  - status: 200
    url: https://www.makingspace.org/
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Making Space is a UK‑based charity that creates purpose‑built studios and workshops in Leigh Park, Hampshire, to enable people and organisations to engage in craft. Through a range of courses, masterclasses, community projects and outreach, it aims to improve confidence, skills and social inclusion, especially in deprived areas. The organisation runs residential studios, offers bursaries, and partners with local charities, schools and arts groups to deliver creative opportunities and support the local cultural landscape.
image: https://www.makingspace.org/uploads/1/5/0/1/150149783/making-space-medium_orig.png
layout: provider
modified: '2026-12-15'
name: Making Space
nav: Providers
network: true
overview: Making Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Charity, Arts, Community, Education, and United Kingdom.
random_paper: 0
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 18.4
      score: 5.1
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.53
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Making Space Domain Security
  slug: making-space-domain-security
  summary_line: TLSv1.3 · DMARC
slug: making-space
tags:
- Charity
- Arts
- Community
- Education
- United Kingdom
website: https://www.makingspace.org/
---
