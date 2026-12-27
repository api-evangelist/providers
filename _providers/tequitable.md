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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tequitable/hosts/tequitable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tequitable-hosts.yml
- group: other
  href: https://artifacts.apis.io/tequitable/vendors/tequitable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tequitable-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tequitable/security/tequitable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tequitable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tEQuitable.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tEQuitable.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tEQuitable.com/s/Privacy-Policy_2025.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tEQuitable.com/s/Terms-and-Conditions_2025.pdf
- group: operate
  title: ''
  type: Contact
  url: https://www.tequitable.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tequitable/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tEQuitable.com/s/Privacy-Policy_2025.pdf
coverage:
  checked: '2026-12-24'
  detail: tEQuitable's Squarespace marketing site (www.tequitable.com) sells a confidential Ombuds service through a Get More Info form and its sitemap lists no developer, API, docs or pricing page; api.tequitable.com answered no contract and npm/PyPI/RubyGems hold no package.
  evidence:
  - status: 200
    url: https://www.tequitable.com/
  - status: 200
    url: https://www.tequitable.com/sitemap.xml
  - status: 404
    url: https://www.tequitable.com/pricing
  - status: 404
    url: https://www.tequitable.com/security
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: tEQuitable provides an independent, confidential digital platform that lets employees raise workplace problems and receive professional guidance, while aggregating data for organizations to identify systemic issues and improve psychological safety, employee engagement, and workplace culture. It serves companies seeking to reduce unfair treatment, litigation risk, and turnover.
image: http://static1.squarespace.com/static/59c19d9c4c0dbf3555c0f484/t/6377efe271ed2f7ff4b757f5/1668804582167/Home+page+social+image.jpg?format=1500w
layout: provider
modified: '2026-12-24'
name: tEQuitable
nav: Providers
network: true
overview: 'tEQuitable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ombuds, Workplace Culture, Employee Engagement, Psychological Safety, and Conflict Resolution.


  tEQuitable''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: tEQuitable Plans Pricing
  plan_count: 0
  slug: tequitable-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: tEQuitable Domain Security
  slug: tequitable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tequitable
tags:
- Ombuds
- Workplace Culture
- Employee Engagement
- Psychological Safety
- Conflict Resolution
- Data Insights
website: https://www.tEQuitable.com/
---
