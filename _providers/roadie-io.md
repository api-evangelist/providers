---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Roadie Agentic Access
  operation_count: 21
  slug: roadie-io-agentic-access
  summary_line: 21 operations · 7 acting
api_count: 1
apis:
- description: Six agent-native Model Context Protocol (MCP) servers over the Roadie API - api-docs-query, backend-config, catalog-decorators, rich-catalog-entity, scaffolder-use, and tech-insights-facts - letting A
  name: Roadie MCP Servers
  slug: roadie-io-mcp-servers
- baseURL: https://api.roadie.so/api/catalog
  baseurl_source: declared
  description: Read Backstage software catalog entities in your Roadie tenant.
  name: Roadie Catalog API
  slug: roadie-io-catalog-api
- baseURL: https://api.roadie.so/api/catalog
  baseurl_source: declared
  description: Create, delete, and idempotently manage Roadie-owned catalog entities and entity sets.
  name: Roadie Entity Push API
  slug: roadie-io-entity-push-api
- baseURL: https://api.roadie.so/api/catalog
  baseurl_source: declared
  description: Backstage software templates - discover, dry-run, execute, and track scaffolder tasks.
  name: Roadie Scaffolder API
  slug: roadie-io-scaffolder-api
- baseURL: https://api.roadie.so/api/catalog
  baseurl_source: declared
  description: Facts, checks, and scorecards describing entity quality and compliance.
  name: Roadie Tech Insights API
  slug: roadie-io-tech-insights-api
- baseURL: https://api.roadie.so/api/catalog
  baseurl_source: declared
  description: Technical documentation (docs-like-code) metadata and static content. Modeled from Backstage.
  name: Roadie TechDocs API
  slug: roadie-io-techdocs-api
artifact_total: 19
collections:
- collection_type: open
  name: Roadie Catalog API
  slug: open-roadie-io-catalog-api
- collection_type: open
  name: Roadie Catalog Entity Push API
  slug: open-roadie-io-entity-push-api
- collection_type: open
  name: Roadie Catalog Scaffolder API
  slug: open-roadie-io-scaffolder-api
- collection_type: open
  name: Roadie Catalog Tech Insights API
  slug: open-roadie-io-tech-insights-api
- collection_type: open
  name: Roadie Catalog TechDocs API
  slug: open-roadie-io-techdocs-api
- collection_type: open
  name: Roadie API
  slug: open-roadie-io
common:
- group: auth
  href: https://artifacts.apis.io/roadie-io/security/roadie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roadie-io-domain-security.yml
- group: other
  href: https://artifacts.apis.io/roadie-io/capabilities/roadie-io-capability-edges.yml
  title: Roadie Business Capability Map
  type: CapabilityMap
  url: capabilities/roadie-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roadie-io/agentic-access/roadie-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roadie-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/roadie-io/authentication/roadie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roadie-io-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roadiehq
- group: company
  title: ''
  type: Website
  url: https://roadie.io
- group: docs
  title: ''
  type: Documentation
  url: https://roadie.io/docs/
- group: commercial
  href: https://artifacts.apis.io/roadie-io/plans/roadie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roadie-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roadie-io/rate-limits/roadie-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roadie-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roadie-io/finops/roadie-io-finops.yml
  title: ''
  type: FinOps
  url: finops/roadie-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://roadie.io/blog/
created: '2026-07-11'
description: Roadie is managed Backstage - a fully hosted internal developer portal (IDP) and software catalog delivered as SaaS, so teams get the Backstage software catalog, TechDocs, Scaffolder software templates, Tech Insights scorecards, and 75+ plugins without operating Backstage themselves. Roadie exposes a public REST API under https://api.roadie.so/api (Bearer-token authenticated with User or Service tokens) for reading catalog entities, pushing Roadie-managed entities and idempotent entity sets into the software catalog, running Scaffolder templates, and querying Tech Insights facts, checks, and scorecards. Roadie also ships six agent-native MCP servers over the same API base. Backstage itself is free and open source; Roadie is the commercial managed product, priced per contributing developer. Operated by Larder Software Limited.
finops:
- has_sources: true
  method: generated
  name: Roadie Finops
  primary_unit: ''
  service_category: Developer Tools and Platform Engineering
  slug: roadie-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roadie-io.png
layout: provider
modified: '2026-07-11'
name: Roadie
nav: Providers
network: true
overview: 'Roadie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalog API, Entity Push API, Scaffolder API, and 3 more. Tagged areas include Software Catalog, Internal Developer Portal, Backstage, Developer Experience, and Developer Portal.


  The Roadie catalog on APIs.io includes 1 Spectral governance ruleset.


  Roadie''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Roadie Plans Pricing
  plan_count: 3
  slug: roadie-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Roadie Rate Limits
  slug: roadie-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Roadie API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: roadie-io-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 28.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.93
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 44.3
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/roadie-io/roadie-io-2026-09-02T153952.png
security:
- kind: authentication
  name: Roadie Authentication
  slug: roadie-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Roadie Domain Security
  slug: roadie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roadie-io
tags:
- Software Catalog
- Internal Developer Portal
- Backstage
- Developer Experience
- Developer Portal
- Managed Backstage
- Scaffolder
- Tech Docs
- Service Catalog
- Platform Engineering
- Developer Tools
website: https://roadie.io
---
