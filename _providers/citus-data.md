---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/citus-data/plans/citus-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citus-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citus-data/changelog/citus-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/citus-data-changelog.yml
- group: agent
  href: https://artifacts.apis.io/citus-data/well-known/citus-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citus-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/citus-data/hosts/citus-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citus-data-hosts.yml
- group: build
  href: https://artifacts.apis.io/citus-data/integrations/citus-data-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/citus-data-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/citus-data/vendors/citus-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citus-data-vendors.yml
- group: build
  href: https://artifacts.apis.io/citus-data/packages/citus-data-packages.yml
  title: ''
  type: SDKs
  url: packages/citus-data-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.citusdata.com/blog/tags/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.citusdata.com/newsroom/press/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.citusdata.com/en/v13.0/reference/common_errors.html
- group: company
  title: ''
  type: BlogRSS
  url: https://www.citusdata.com/feed.xml
- group: other
  title: Microsoft
  type: ParentCompany
  url: https://apis.io/providers/microsoft/
- group: auth
  href: https://artifacts.apis.io/citus-data/security/citus-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citus-data-domain-security.yml
- group: company
  title: Citus Data
  type: Website
  url: https://www.citusdata.com/
- group: docs
  title: Citus Documentation (Microsoft Learn)
  type: Documentation
  url: https://learn.microsoft.com/postgresql/citus/
- group: start
  title: Citus Product
  type: DeveloperPortal
  url: https://www.citusdata.com/product/
- group: start
  title: Getting Started with Citus
  type: GettingStarted
  url: https://www.citusdata.com/getting-started/
- group: build
  title: citusdata on GitHub
  type: GitHubOrganization
  url: https://github.com/citusdata
- group: company
  title: Citus Data Blog
  type: Blog
  url: https://www.citusdata.com/blog/
- group: operate
  title: Citus Support
  type: Support
  url: https://www.citusdata.com/support
- group: operate
  title: Citus CHANGELOG
  type: ChangeLog
  url: https://github.com/citusdata/citus/blob/main/CHANGELOG.md
- group: other
  title: Download Citus
  type: Download
  url: https://www.citusdata.com/download/
- group: build
  href: https://artifacts.apis.io/citus-data/packages/citus-data-packages.yml
  title: Citus distribution packages
  type: Packages
  url: packages/citus-data-packages.yml
- group: commercial
  title: Citus Pricing
  type: Pricing
  url: https://www.citusdata.com/pricing
- group: commercial
  title: Privacy Statement
  type: PrivacyPolicy
  url: https://www.citusdata.com/privacy
- group: operate
  title: Citus FAQ
  type: FAQ
  url: https://www.citusdata.com/faq
coverage:
  checked: '2026-11-12'
  detail: Citus is a PostgreSQL extension consumed over the Postgres wire protocol and SQL; citusdata.com and docs.citusdata.com publish no HTTP API, OpenAPI, llms.txt or MCP surface.
  evidence:
  - status: 200
    url: https://www.citusdata.com/
  - status: 200
    url: https://www.citusdata.com/pricing
  - status: 404
    url: https://www.citusdata.com/llms.txt
  - status: 404
    url: https://docs.citusdata.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Citus Data is the company behind Citus, an open source extension that turns PostgreSQL into a distributed database. Rather than forking Postgres, Citus adds sharding, distributed tables, reference tables, and a distributed query planner so applications can scale out across many nodes while keeping full SQL, ACID transactions, and the entire Postgres ecosystem. It is used for multi-tenant SaaS applications, real-time analytics dashboards, and microservices architectures. Founded in San Francisco and acquired by Microsoft in 2019, Citus is developed in the open on GitHub and is also offered as a managed cloud service (Azure Cosmos DB for PostgreSQL); its reference documentation is hosted on Microsoft Learn. Citus is consumed over the standard PostgreSQL wire protocol and SQL, so it exposes no REST/HTTP API, no OAuth surface, and no language SDKs of its own.
image: https://avatars.githubusercontent.com/u/2545424?s=200&v=4
layout: provider
modified: '2026-11-05'
name: Citus Data
nav: Providers
network: true
overview: 'Citus Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PostgreSQL, Database, Distributed Database, and Sharding.


  Citus Data''s developer surface includes changelog, API reference, documentation, getting-started guide, engineering blog, support, pricing, and 19 more developer resources.'
plans:
- name: Citus Data Plans Pricing
  plan_count: 2
  slug: citus-data-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 25.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 50.0
    operational_transparency: 28.6
  previous_composite: 25.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citus-data/citus-data-2026-07-25T205430.png
security:
- kind: domain-security
  name: Citus Data Domain Security
  slug: citus-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citus-data
tags:
- Company
- PostgreSQL
- Database
- Distributed Database
- Sharding
- Open Source
- Scalability
- Analytics
- Microsoft
website: https://www.citusdata.com/
---
