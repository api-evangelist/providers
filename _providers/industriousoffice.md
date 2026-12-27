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
- description: API for Industrious coworking space platform, providing access to location and membership information.
  name: Industrious Office API
  slug: industrious-office-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/industriousoffice/llms/industriousoffice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/industriousoffice-llms.txt
- group: other
  href: https://artifacts.apis.io/industriousoffice/hosts/industriousoffice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/industriousoffice-hosts.yml
- group: other
  href: https://artifacts.apis.io/industriousoffice/vendors/industriousoffice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/industriousoffice-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.industriousoffice.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.industriousoffice.com/meeting-rooms/70-st-mary-axe/press
- group: company
  title: ''
  type: Blog
  url: https://www.industriousoffice.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.industriousoffice.com/recruitment-privacy
- group: auth
  href: https://artifacts.apis.io/industriousoffice/security/industriousoffice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/industriousoffice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.industriousoffice.com
coverage:
  checked: '2026-12-04'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.industriousoffice.com/location-form
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Industrious provides coworking spaces, private offices, and suites designed for professionals seeking full-service, thoughtfully designed work environments. Their platform offers flexible membership options, community events, and amenities across multiple locations, emphasizing productivity and collaboration for modern businesses and remote workers.
image: https://www-assets.industriousoffice.com/images/defaultOpenGraphImage.webp
layout: provider
modified: '2026-12-04'
name: Industrious
nav: Providers
network: true
overview: 'Industrious is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Co-Working, Office Space, Real Estate, Flexible Work, and Community.


  Industrious'' developer surface includes engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/industriousoffice/industriousoffice-2026-12-08T220425.png
security:
- kind: domain-security
  name: Industrious Domain Security
  slug: industriousoffice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: industriousoffice
tags:
- Co-Working
- Office Space
- Real Estate
- Flexible Work
- Community
website: https://www.industriousoffice.com
---
