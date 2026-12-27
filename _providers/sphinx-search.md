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
- group: operate
  href: https://artifacts.apis.io/sphinx-search/changelog/sphinx-search-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sphinx-search-changelog.yml
- group: other
  href: https://artifacts.apis.io/sphinx-search/hosts/sphinx-search-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sphinx-search-hosts.yml
- group: build
  href: https://artifacts.apis.io/sphinx-search/packages/sphinx-search-packages.yml
  title: ''
  type: SDKs
  url: packages/sphinx-search-packages.yml
- group: build
  href: https://artifacts.apis.io/sphinx-search/packages/sphinx-search-packages.yml
  title: ''
  type: Packages
  url: packages/sphinx-search-packages.yml
- group: operate
  title: ''
  type: Support
  url: http://sphinxsearch.com/services/support
- group: start
  title: ''
  type: SignUp
  url: http://sphinxsearch.com/forum/register.html
- group: company
  title: ''
  type: Newsroom
  url: https://sphinxsearch.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sphinxsearch
- group: auth
  href: https://artifacts.apis.io/sphinx-search/security/sphinx-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphinx-search-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sphinxsearch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sphinxsearch.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://sphinxsearch.com/blog/
- group: company
  title: ''
  type: About
  url: https://sphinxsearch.com/about/company/
coverage:
  checked: '2026-11-16'
  detail: Documentation is provided as HTML manuals without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://sphinxsearch.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Sphinx Search provides an open-source full-text search engine that enables fast, scalable, and relevance-ranked searching of large volumes of data. It supports a variety of query types, real‑time indexing, and advanced features such as distributed master‑follower replication, custom ranking, and extensive language dictionaries. The platform is used for website search, e‑commerce, logging, and analytics, offering both community and enterprise support options.
layout: provider
modified: '2026-11-16'
name: Sphinx Search
nav: Providers
network: true
overview: 'Sphinx Search is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Open Source, Full-Text Search, Enterprise, and Community.


  Sphinx Search''s developer surface includes changelog, support, signup flow, documentation, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sphinx Search Domain Security
  slug: sphinx-search-domain-security
  summary_line: TLSv1.2
slug: sphinx-search
tags:
- Search
- Open Source
- Full-Text Search
- Enterprise
- Community
website: https://sphinxsearch.com/
---
