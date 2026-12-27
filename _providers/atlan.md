---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The core REST API for the Atlan platform, providing programmatic access to all platform capabilities including asset management, data lineage, glossary terms, classifications, custom metadata, persona
  name: Atlan REST API
  slug: atlan-rest-api
- description: GraphQL interface for querying Atlan's knowledge graph, enabling flexible traversal of metadata relationships including asset lineage, classifications, tags, business glossary links, and governance po
  name: Atlan GraphQL API
  slug: atlan-graphql-api
- description: Real-time event webhooks that capture and deliver notifications when metadata changes occur within the Atlan platform, enabling downstream integrations, automation pipelines, and event-driven governan
  name: Atlan Webhooks API
  slug: atlan-webhooks-api
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/atlan/security/atlan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atlan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atlan/security/atlan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atlan.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/atlanhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atlan-hq/
- group: company
  title: ''
  type: Blog
  url: https://blog.atlan.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://atlan.com/data-catalog-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.atlan.com/
- group: other
  title: ''
  type: X
  url: https://x.com/atlanhq
- group: commercial
  href: https://artifacts.apis.io/atlan/plans/atlan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atlan/rate-limits/atlan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atlan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atlan/finops/atlan-finops.yml
  title: ''
  type: FinOps
  url: finops/atlan-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlanhq/agent-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlanhq/mcp-cookbook
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://atlan.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Atlan is a data catalog and metadata management platform — the Context Layer for AI — that unifies metadata from 80+ business systems into a single knowledge graph. It provides REST and GraphQL APIs for managing data assets, lineage, classifications, glossary terms, and data governance workflows. Customers execute 10,000+ API calls per week powering automated documentation, metadata enrichment, and custom integrations across the modern data stack.
finops:
- has_sources: false
  method: generated
  name: Atlan Finops
  primary_unit: ''
  service_category: ''
  slug: atlan-finops
  template: true
graphqls:
- description: Atlan exposes a tenant-scoped GraphQL API that provides flexible querying of the platform's knowledge graph — the unified metadata layer spanning 80+ data sources. Through GraphQL, clients can travers
  name: Atlan GraphQL API
  slug: atlan-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlan.png
jsonld:
- class_count: 7
  name: Atlan Context
  property_count: 29
  slug: atlan-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atlan.com over HTTP.
  name: Atlan MCP Server
  slug: atlan
modified: '2026-06-13'
name: Atlan
nav: Providers
network: true
overview: 'Atlan is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Catalog, Metadata Management, Data Governance, Data Lineage, and GraphQL.


  The Atlan catalog on APIs.io includes 1 JSON-LD context.


  Atlan''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Atlan Plans Pricing
  plan_count: 3
  slug: atlan-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Atlan Rate Limits
  slug: atlan-rate-limits
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 34.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 53.7
    developer_ergonomics: 29.5
    discoverability: 80.0
    operational_transparency: 28.6
  previous_composite: 35.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlan/atlan-2026-06-20T172523.png
security:
- kind: domain-security
  name: Atlan Domain Security
  slug: atlan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Atlan Vulnerability Disclosure
  slug: atlan-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: atlan
tags:
- Data Catalog
- Metadata Management
- Data Governance
- Data Lineage
- GraphQL
- REST
- Artificial Intelligence
- Analytics
website: https://atlan.com/
---
