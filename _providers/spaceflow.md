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
- group: auth
  href: https://artifacts.apis.io/spaceflow/security/spaceflow-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spaceflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spaceflow/well-known/spaceflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spaceflow-security.txt
- group: auth
  href: https://artifacts.apis.io/spaceflow/well-known/spaceflow-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spaceflow-app-security.txt
- group: agent
  href: https://artifacts.apis.io/spaceflow/well-known/spaceflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spaceflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/spaceflow/hosts/spaceflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spaceflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/spaceflow/vendors/spaceflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spaceflow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spaceflow.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spaceflow.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.spaceflow.io/blog-category/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spaceflow.io/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.spaceflow.io/blog
- group: auth
  href: https://artifacts.apis.io/spaceflow/security/spaceflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spaceflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spaceflow/security/spaceflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaceflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spaceflow.io
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.spaceflow.io
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Spaceflow delivers a tenant experience platform that integrates digital operations, community engagement, and property management tools to improve resident satisfaction and operational efficiency. Founded in 2016, the company powers over 1,000,000 sqm of real estate across residential, student living, coliving, and commercial assets, serving thousands of units with a unified SaaS solution.
image: https://cdn.prod.website-files.com/66d9734ba71c81836f336df0/678e28419a8f72885a36ee6a_Spaceflow_open_graph.jpg
layout: provider
modified: '2026-12-22'
name: Spaceflow
nav: Providers
network: true
overview: 'Spaceflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PropTech, Software-as-a-Service, Tenant Experience, Real Estate, and Community.


  Spaceflow''s developer surface includes getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.86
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
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spaceflow Domain Security
  slug: spaceflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spaceflow Vulnerability Disclosure
  slug: spaceflow-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spaceflow
tags:
- PropTech
- Software-as-a-Service
- Tenant Experience
- Real Estate
- Community
website: https://www.spaceflow.io
---
