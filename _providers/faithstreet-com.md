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
apis:
- description: API for FaithStreet platform providing church discovery and community features.
  name: FaithStreet API
  slug: faithstreet-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/faithstreet-com/hosts/faithstreet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faithstreet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faithstreet-com/vendors/faithstreet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faithstreet-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.faithstreet.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.faithstreet.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faithstreet.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.faithstreet.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.faithstreet.com/about/team
- group: company
  title: ''
  type: Blog
  url: https://blog.faithstreet.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.faithstreet.com/category/132-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.faithstreet.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FaithStreet
- group: auth
  href: https://artifacts.apis.io/faithstreet-com/security/faithstreet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faithstreet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.faithstreet.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on api.faithstreet.com despite probing common spec endpoints.
  evidence:
  - status: 403
    url: https://api.faithstreet.com/openapi.json
  - status: 403
    url: https://api.faithstreet.com/openapi.yaml
  - status: 403
    url: https://api.faithstreet.com/swagger.json
  - status: 403
    url: https://api.faithstreet.com/v1/openapi.json
  - status: 403
    url: https://api.faithstreet.com/api-docs
  - status: 403
    url: https://api.faithstreet.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FaithStreet.com is an online platform that helps people find and connect with local churches and faith communities. It offers tools for church discovery, online giving, community engagement, and resources for ministry leaders. The service aggregates thousands of churches across the United States, providing searchable directories, denomination information, and options for users to join or support their chosen congregations.
image: https://www.faithstreet.com/assets/community/fb-mtwtfs-4bc7b1eafab35684e978f24937e1061b5846905fe1d5ee96cfd6743298875245.jpg
layout: provider
modified: '2026-12-01'
name: FaithStreet.com
nav: Providers
network: true
overview: 'FaithStreet.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Faith, Community, Church, Directory, and Giving.


  FaithStreet.com''s developer surface includes support, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FaithStreet.com Domain Security
  slug: faithstreet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: faithstreet-com
tags:
- Faith
- Community
- Church
- Directory
- Giving
website: https://www.faithstreet.com/
---
