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
- group: company
  title: ''
  type: Newsroom
  url: https://www.orbustherapeutics.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.orbustherapeutics.com/leadership
- group: other
  href: https://artifacts.apis.io/orbus-therapeutics/hosts/orbus-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbus-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbus-therapeutics/vendors/orbus-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbus-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orbus-therapeutics/security/orbus-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbus-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbustherapeutics.com
- group: company
  title: ''
  type: Blog
  url: https://www.orbustherapeutics.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbustherapeutics.com/privacy-policy
coverage:
  checked: '2026-12-17'
  detail: The company website provides no public API documentation or machine‑readable spec; attempts to locate OpenAPI, GraphQL, or other contracts returned 404 or HTML pages.
  evidence:
  - status: 200
    url: https://www.orbustherapeutics.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Orbus Therapeutics is a biotechnology company focused on developing innovative therapies for brain tumors, including astrocytoma and eflornithine-based treatments. Based in Menlo Park, California, the company advances clinical programs through partnerships and research collaborations, aiming to bring novel oncology solutions to patients. The website provides information on leadership, product candidates, disease focus, partnering opportunities, news updates, and contact details.
image: http://static1.squarespace.com/static/56fd6b913c44d83096c0f4f9/t/595ea1f1579fb30f28973dc3/1499374066662/orbus+favicon.png?format=1500w
layout: provider
modified: '2026-12-17'
name: Orbus Therapeutics
nav: Providers
network: true
overview: 'Orbus Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Brain Tumors, and Clinical Trials.


  Orbus Therapeutics'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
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
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbus Therapeutics Domain Security
  slug: orbus-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbus-therapeutics
tags:
- Company
- Biotechnology
- Oncology
- Brain Tumors
- Clinical Trials
website: https://www.orbustherapeutics.com
---
