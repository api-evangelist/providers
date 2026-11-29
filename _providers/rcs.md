---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/rcs/hosts/rcs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rcs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rcs/security/rcs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rcs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rcsaustralia.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.rcsaustralia.com.au/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.rcsaustralia.com.au/contact-us/
coverage:
  checked: '2026-10-28'
  detail: The provider's website does not offer any developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://www.rcsaustralia.com.au/
  reason: not-a-software-company
  state: none
created: '2026-10-28'
description: RCS (Resource Consulting Services) provides professional education, advice, and support for regenerative agriculture in Australia since 1985. It offers training, consulting, and professional development services to farmers and graziers, helping them transform lives, businesses, and landscapes. The organization focuses on sustainable farm management, soil carbon farming, and natural capital initiatives.
image: https://www.rcsaustralia.com.au/wp-content/uploads/RCS-Logo-Inline-Tagline-Reverse.png
layout: provider
modified: '2026-10-28'
name: RCS (Resource Consulting Services)
nav: Providers
network: true
overview: 'RCS (Resource Consulting Services) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Consulting, Training, Professional Development, and Australia.


  RCS (Resource Consulting Services)''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 16
scopes:
- name: RCS (Resource Consulting Services) Scopes
  scope_count: 0
  slug: rcs-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 6.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 19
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
    developer_ergonomics: 7.1
    discoverability: 48.2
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
  previous_composite: 5.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rcs/rcs-2026-11-03T142003.png
security:
- kind: authentication
  name: RCS (Resource Consulting Services) Authentication
  slug: rcs-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: RCS (Resource Consulting Services) Domain Security
  slug: rcs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rcs
tags:
- Agriculture
- Consulting
- Training
- Professional Development
- Australia
website: https://rcsaustralia.com.au/
---
