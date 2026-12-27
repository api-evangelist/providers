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
- description: API documentation for IPLD, providing libraries and data model details.
  name: IPLD API
  slug: ipld-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ipld/hosts/ipld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipld-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipld/vendors/ipld-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipld-vendors.yml
- group: build
  href: https://artifacts.apis.io/ipld/packages/ipld-packages.yml
  title: ''
  type: Packages
  url: packages/ipld-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://ipld.io/libraries/
- group: company
  title: ''
  type: Newsroom
  url: https://ipld.io/media/
- group: auth
  href: https://artifacts.apis.io/ipld/security/ipld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipld.io
- group: docs
  title: ''
  type: Documentation
  url: https://ipld.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ipld
- group: company
  title: ''
  type: Blog
  url: https://blog.ipld.io
coverage:
  checked: '2026-12-04'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be found.
  evidence:
  - status: 301
    url: https://ipld.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: IPLD (InterPlanetary Linked Data) is an open-source project and data model developed by Protocol Labs that provides a unified namespace for content-addressable data across various protocols. It enables interoperability between systems like IPFS, blockchain networks, and version control tools by allowing hash-linked data structures to be referenced and traversed uniformly. The project offers libraries in multiple languages, extensive documentation, and community-driven development to support decentralized applications and data sharing across the web.
image: https://ipld.io/img/ipld-logo.png
layout: provider
modified: '2026-12-04'
name: Ipld
nav: Providers
network: true
overview: 'Ipld is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Model, Content Addressing, Distributed Systems, Open Source, and Protocol.


  Ipld''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipld/ipld-2026-12-08T221213.png
security:
- kind: domain-security
  name: Ipld Domain Security
  slug: ipld-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipld
tags:
- Data Model
- Content Addressing
- Distributed Systems
- Open Source
- Protocol
website: https://ipld.io
---
