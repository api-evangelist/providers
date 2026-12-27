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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for querying IT asset, software, user, and site data discovered and inventoried by Lansweeper. Authentication is via Personal Access Token or OAuth Bearer token; all requests are HTTP POST
  name: Lansweeper Data API
  slug: data-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/lansweeper/security/lansweeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lansweeper-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lansweeper
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lansweeper
- group: company
  title: ''
  type: Website
  url: https://www.lansweeper.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lansweeper.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lansweeper.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.lansweeper.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.lansweeper.com/feed/
created: '2026-05-11'
description: Lansweeper is an IT asset discovery and management platform that automatically scans and inventories hardware, software, users, and cloud resources across on-premises, cloud, and OT environments. It provides a unified technology asset intelligence platform used for IT asset management (ITAM), cybersecurity asset management (CAAM), software asset management, and compliance. The Lansweeper Data API is a GraphQL endpoint that exposes the technology asset intelligence stored in your Lansweeper sites using Bearer token authentication.
graphqls:
- description: GraphQL API for querying IT asset, software, user, and site data discovered and inventoried by Lansweeper. Authentication is via Personal Access Token or OAuth Bearer token; all requests are HTTP POST
  name: Lansweeper GraphQL API
  slug: lansweeper-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lansweeper.png
layout: provider
modified: '2026-05-11'
name: Lansweeper
nav: Providers
network: true
overview: 'Lansweeper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IT Asset Management, Asset Discovery, Cybersecurity Asset Management, Network Discovery, and Software Asset Management.


  Lansweeper''s developer surface includes documentation, pricing, signup flow, engineering blog, and 4 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lansweeper/lansweeper-2026-06-20T184316.png
security:
- kind: domain-security
  name: Lansweeper Domain Security
  slug: lansweeper-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lansweeper
tags:
- IT Asset Management
- Asset Discovery
- Cybersecurity Asset Management
- Network Discovery
- Software Asset Management
- GraphQL
website: https://www.lansweeper.com
---
