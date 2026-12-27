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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/indian-institute-of-technology-bombay-iit-bombay/hosts/indian-institute-of-technology-bombay-iit-bombay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indian-institute-of-technology-bombay-iit-bombay-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.iitb.ac.in/news
- group: auth
  href: https://artifacts.apis.io/indian-institute-of-technology-bombay-iit-bombay/security/indian-institute-of-technology-bombay-iit-bombay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indian-institute-of-technology-bombay-iit-bombay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iitb.ac.in
- group: docs
  title: ''
  type: Documentation
  url: https://www.iitb.ac.in/about
coverage:
  checked: '2026-10-26'
  detail: The IIT Bombay website provides HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.iitb.ac.in/about
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Indian Institute of Technology Bombay (IIT Bombay) is a premier public technical university in India, established in 1958. It offers undergraduate, graduate, and doctoral programs across engineering, science, and technology, and conducts cutting‑edge research. The institute collaborates with industry and government, providing technology transfer, consultancy, and innovation services. Its website hosts extensive information about academics, admissions, research, and various institutional resources.
layout: provider
modified: '2026-10-26'
name: Indian Institute of Technology Bombay (IIT Bombay)
nav: Providers
network: true
overview: 'Indian Institute of Technology Bombay (IIT Bombay) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Education, University, India, Engineering, and Research.


  Indian Institute of Technology Bombay (IIT Bombay)''s developer surface includes documentation and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indian-institute-of-technology-bombay-iit-bombay/indian-institute-of-technology-bombay-iit-bombay-2026-11-03T133737.png
security:
- kind: domain-security
  name: Indian Institute of Technology Bombay (IIT Bombay) Domain Security
  slug: indian-institute-of-technology-bombay-iit-bombay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: indian-institute-of-technology-bombay-iit-bombay
tags:
- Education
- University
- India
- Engineering
- Research
- Company
website: https://www.iitb.ac.in
---
