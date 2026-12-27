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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/henry/llms/henry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/henry-llms.txt
- group: other
  href: https://artifacts.apis.io/henry/hosts/henry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/henry-hosts.yml
- group: other
  href: https://artifacts.apis.io/henry/vendors/henry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/henry-vendors.yml
- group: build
  href: https://artifacts.apis.io/henry/packages/henry-packages.yml
  title: ''
  type: SDKs
  url: packages/henry-packages.yml
- group: build
  href: https://artifacts.apis.io/henry/packages/henry-packages.yml
  title: ''
  type: Packages
  url: packages/henry-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soyHenry
- group: auth
  href: https://artifacts.apis.io/henry/security/henry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/henry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soyhenry.com/
- group: other
  title: ''
  type: Hiring
  url: https://www.soyhenry.com/hiring-en
- group: company
  title: ''
  type: About
  url: https://www.soyhenry.com/nosotros
- group: company
  title: ''
  type: Blog
  url: https://www.soyhenry.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.soyhenry.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soyhenry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soyhenry.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/soyhenry/
created: '2026-12-16'
description: Henry (soyhenry.com) is a Latin American online tech education company, founded in 2019 and backed by Y Combinator (Summer 2020), that trains people in live online programs in Full Stack web development, Data Science, Data Engineering, AI Engineering and AI Automation with job-oriented, practical training. Through Henry Talent it also connects companies with AI-native tech talent in LATAM. It operates in Spanish-speaking markets including Argentina, Colombia and Mexico. No public developer API is advertised on its site.
image: https://assets.soyhenry.com/logoOG.png
layout: provider
modified: '2026-12-16'
name: Henry
nav: Providers
network: true
overview: 'Henry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Bootcamp, Artificial Intelligence, and Tech Talent.


  Henry''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 18.4
      score: 10.8
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.6
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Henry Domain Security
  slug: henry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: henry
tags:
- Company
- Education
- Bootcamp
- Artificial Intelligence
- Tech Talent
- Recruiting
- Latin America
website: https://www.soyhenry.com/
---
