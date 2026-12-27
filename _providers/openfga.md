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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: OpenFGA Agentic Access
  operation_count: 24
  slug: openfga-agentic-access
  summary_line: 24 operations · 14 acting
api_count: 1
apis:
- description: The Assertions API from OpenFGA — 1 operation(s) for assertions.
  name: OpenFGA Assertions API
  slug: openfga-assertions-api
- description: The Authorization Models API from OpenFGA — 2 operation(s) for authorization models.
  name: OpenFGA Authorization Models API
  slug: openfga-authorization-models-api
- description: The AuthZenService API from OpenFGA — 6 operation(s) for authzenservice.
  name: OpenFGA AuthZenService API
  slug: openfga-authzenservice-api
- description: The Relationship Queries API from OpenFGA — 6 operation(s) for relationship queries.
  name: OpenFGA Relationship Queries API
  slug: openfga-relationship-queries-api
- description: The Relationship Tuples API from OpenFGA — 3 operation(s) for relationship tuples.
  name: OpenFGA Relationship Tuples API
  slug: openfga-relationship-tuples-api
- description: The Stores API from OpenFGA — 2 operation(s) for stores.
  name: OpenFGA Stores API
  slug: openfga-stores-api
artifact_total: 20
collections:
- collection_type: open
  name: OpenFGA Assertions API
  slug: open-openfga-assertions-api
- collection_type: open
  name: OpenFGA Assertions Authorization Models API
  slug: open-openfga-authorization-models-api
- collection_type: open
  name: OpenFGA Assertions AuthZenService API
  slug: open-openfga-authzenservice-api
- collection_type: open
  name: OpenFGA Assertions Relationship Queries API
  slug: open-openfga-relationship-queries-api
- collection_type: open
  name: OpenFGA Assertions Relationship Tuples API
  slug: open-openfga-relationship-tuples-api
- collection_type: open
  name: OpenFGA Assertions Stores API
  slug: open-openfga-stores-api
- collection_type: open
  name: OpenFGA
  slug: open-openfga
common:
- group: commercial
  href: https://artifacts.apis.io/openfga/plans/openfga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openfga-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openfga/rate-limits/openfga-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openfga-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openfga/finops/openfga-finops.yml
  title: ''
  type: FinOps
  url: finops/openfga-finops.yml
- group: other
  href: https://artifacts.apis.io/openfga/capabilities/openfga-capability-edges.yml
  title: OpenFGA Business Capability Map
  type: CapabilityMap
  url: capabilities/openfga-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.openfga.dev/
- group: agent
  href: https://artifacts.apis.io/openfga/agentic-access/openfga-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openfga-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openfga/security/openfga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openfga-domain-security.yml
- group: docs
  title: OpenFGA Documentation
  type: Documentation
  url: https://openfga.dev/docs/
- group: build
  title: OpenFGA GitHub
  type: GitHubOrg
  url: https://github.com/openfga
- group: agent
  title: ''
  type: LlmsText
  url: https://openfga.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://openfga.dev/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openfga/agent-skills
created: '2026-03-16'
description: OpenFGA is a CNCF incubating high-performance authorization system implementing fine-grained access control based on the Zanzibar model. It provides a flexible relationship-based authorization engine that evaluates access decisions using a type system defined in a modeling language. OpenFGA supports authorization checks, relationship queries, and list operations through its API.
finops:
- has_sources: false
  method: generated
  name: OpenFGA Finops
  primary_unit: request
  service_category: API
  slug: openfga-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openfga.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openfga.dev over HTTP; 2 tools listed.
  name: OpenFGA MCP Server
  slug: openfga
modified: '2026-05-19'
name: OpenFGA
nav: Providers
network: true
overview: 'OpenFGA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assertions API, Authorization Models API, AuthZenService API, and 3 more. Tagged areas include Access Control, Authorization, Cloud-Native, Fine-Grained, and Incubating.


  The OpenFGA catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenFGA''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: OpenFGA Plans Pricing
  plan_count: 3
  slug: openfga-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: OpenFGA Rate Limits
  slug: openfga-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OpenFGA API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: openfga-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 26.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/openfga/openfga-2026-06-20T191007.png
security:
- kind: domain-security
  name: OpenFGA Domain Security
  slug: openfga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openfga
tags:
- Access Control
- Authorization
- Cloud-Native
- Fine-Grained
- Incubating
- Zanzibar
website: https://www.openfga.dev/
---
