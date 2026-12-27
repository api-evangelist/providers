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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Core Hibernate ORM framework for object-relational mapping.
  name: Hibernate ORM API
  slug: hibernate-orm-api
- description: Bean Validation reference implementation with additional constraints.
  name: Hibernate Validator API
  slug: hibernate-validator-api
- description: Full-text search for domain model with Apache Lucene and Elasticsearch integration.
  name: Hibernate Search API
  slug: hibernate-search-api
- description: Reactive API for Hibernate ORM with non-blocking database access.
  name: Hibernate Reactive API
  slug: hibernate-reactive-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/hibernate/plans/hibernate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hibernate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hibernate/rate-limits/hibernate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hibernate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hibernate/finops/hibernate-finops.yml
  title: ''
  type: FinOps
  url: finops/hibernate-finops.yml
- group: company
  title: ''
  type: Website
  url: https://hibernate.org
- group: operate
  title: ''
  type: Releases
  url: https://github.com/hibernate/hibernate-orm/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/hibernate/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/hibernate/hibernate-orm/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/hibernate/security/hibernate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hibernate-domain-security.yml
- group: operate
  title: ''
  type: Community
  url: https://hibernate.org/community/
- group: operate
  title: ''
  type: Forums
  url: https://discourse.hibernate.org/
- group: operate
  title: ''
  type: Issue Tracker
  url: https://hibernate.atlassian.net/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Hibernate
- group: other
  title: ''
  type: Zulip Chat
  url: https://hibernate.zulipchat.com/
- group: commercial
  title: ''
  type: License
  url: https://www.gnu.org/licenses/lgpl-2.1.html
- group: docs
  title: ''
  type: Contributing Guide
  url: https://hibernate.org/community/contribute/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hibernate/skills
created: '2024'
description: Hibernate ORM is a powerful object/relational mapping solution for Java applications, providing a framework for mapping an object-oriented domain model to a relational database.
finops:
- has_sources: false
  method: generated
  name: Hibernate ORM Finops
  primary_unit: request
  service_category: API
  slug: hibernate-finops
  template: true
image: https://hibernate.org/images/hibernate-logo.svg
layout: provider
modified: '2026-09-16'
name: Hibernate ORM
nav: Providers
network: true
overview: Hibernate ORM is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Java, JPA, Object-Relational Mapping, and ORM.
plans:
- name: Hibernate ORM Plans Pricing
  plan_count: 3
  slug: hibernate-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Hibernate ORM Rate Limits
  slug: hibernate-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: 4.63
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 18.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 21.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hibernate/hibernate-2026-06-20T182721.png
security:
- kind: domain-security
  name: Hibernate ORM Domain Security
  slug: hibernate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hibernate
tags:
- Database
- Java
- JPA
- Object-Relational Mapping
- ORM
- Persistence
website: https://hibernate.org
---
