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
  href: https://artifacts.apis.io/dr-babasaheb-ambedkar-technological-university-dbatu/hosts/dr-babasaheb-ambedkar-technological-university-dbatu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dr-babasaheb-ambedkar-technological-university-dbatu-hosts.yml
- group: other
  href: https://artifacts.apis.io/dr-babasaheb-ambedkar-technological-university-dbatu/vendors/dr-babasaheb-ambedkar-technological-university-dbatu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dr-babasaheb-ambedkar-technological-university-dbatu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dr-babasaheb-ambedkar-technological-university-dbatu/security/dr-babasaheb-ambedkar-technological-university-dbatu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dr-babasaheb-ambedkar-technological-university-dbatu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dbatu.ac.in
- group: company
  title: ''
  type: About
  url: https://dbatu.ac.in/about-the-university-2/
- group: docs
  title: ''
  type: Documentation
  url: https://dbatu.ac.in/annual-reports/
- group: operate
  title: ''
  type: Contact
  url: https://dbatu.ac.in/contact-us/
coverage:
  checked: '2026-10-26'
  detail: The university website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://dbatu.ac.in
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Dr. Babasaheb Ambedkar Technological University (DBATU) is a public university located in Lonere, Maharashtra, India. Established in 2014, it offers undergraduate, postgraduate and doctoral programs across engineering, technology, and management disciplines. The university focuses on research, innovation, and industry collaboration, providing facilities such as labs, libraries, and student support services. Its website provides information on admissions, academic calendars, faculty, and campus events, serving students, staff, and the broader academic community.
layout: provider
modified: '2026-10-26'
name: Dr. Babasaheb Ambedkar Technological University (DBATU)
nav: Providers
network: true
overview: 'Dr. Babasaheb Ambedkar Technological University (DBATU) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include University, Education, India, Engineering, and Research.


  Dr. Babasaheb Ambedkar Technological University (DBATU)''s developer surface includes documentation and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dr-babasaheb-ambedkar-technological-university-dbatu/dr-babasaheb-ambedkar-technological-university-dbatu-2026-11-03T131020.png
security:
- kind: domain-security
  name: Dr. Babasaheb Ambedkar Technological University (DBATU) Domain Security
  slug: dr-babasaheb-ambedkar-technological-university-dbatu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dr-babasaheb-ambedkar-technological-university-dbatu
tags:
- University
- Education
- India
- Engineering
- Research
website: https://dbatu.ac.in
---
