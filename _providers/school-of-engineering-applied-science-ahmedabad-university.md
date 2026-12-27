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
- group: agent
  href: https://artifacts.apis.io/school-of-engineering-applied-science-ahmedabad-university/llms/school-of-engineering-applied-science-ahmedabad-university-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/school-of-engineering-applied-science-ahmedabad-university-llms.txt
- group: other
  href: https://artifacts.apis.io/school-of-engineering-applied-science-ahmedabad-university/hosts/school-of-engineering-applied-science-ahmedabad-university-hosts.yml
  title: ''
  type: Hosts
  url: hosts/school-of-engineering-applied-science-ahmedabad-university-hosts.yml
- group: other
  href: https://artifacts.apis.io/school-of-engineering-applied-science-ahmedabad-university/vendors/school-of-engineering-applied-science-ahmedabad-university-vendors.yml
  title: ''
  type: Vendors
  url: vendors/school-of-engineering-applied-science-ahmedabad-university-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://ahduni.edu.in/academics/libraries/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ahduni.edu.in/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ahduni.edu.in/academics/schools-centres/school-of-engineering-and-applied-science/news/
- group: auth
  href: https://artifacts.apis.io/school-of-engineering-applied-science-ahmedabad-university/security/school-of-engineering-applied-science-ahmedabad-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/school-of-engineering-applied-science-ahmedabad-university-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ahduni.edu.in/academics/schools-centres/school-of-engineering-and-applied-science/
- group: other
  href: https://artifacts.apis.io/school-of-engineering-applied-science-ahmedabad-university/privacy/school-of-engineering-applied-science-ahmedabad-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/school-of-engineering-applied-science-ahmedabad-university-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://ahduni.edu.in/academics/schools-centres/school-of-engineering-and-applied-science/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: School of Engineering & Applied Science, Ahmedabad University is a premier engineering school within Ahmedabad University, offering undergraduate and postgraduate programs in engineering, technology, and applied sciences. It focuses on research, innovation, and industry collaboration, serving students in India and abroad.
image: https://s3.ahduni.edu.in/site/assets/files/2111/seas.jpg
layout: provider
modified: '2026-10-28'
name: School of Engineering & Applied Science, Ahmedabad University
nav: Providers
network: true
overview: School of Engineering & Applied Science, Ahmedabad University is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Engineering, Higher Education, India, and Research.
random_paper: 24
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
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
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/school-of-engineering-applied-science-ahmedabad-university/school-of-engineering-applied-science-ahmedabad-university-2026-11-03T142819.png
security:
- kind: domain-security
  name: School of Engineering & Applied Science, Ahmedabad University Domain Security
  slug: school-of-engineering-applied-science-ahmedabad-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: school-of-engineering-applied-science-ahmedabad-university
tags:
- Education
- Engineering
- Higher Education
- India
- Research
website: https://ahduni.edu.in/academics/schools-centres/school-of-engineering-and-applied-science/
---
