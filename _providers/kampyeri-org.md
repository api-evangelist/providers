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
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kamp Yeri Agentic Access
  operation_count: 3
  slug: kampyeri-org-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://kampyeri.org
  baseurl_source: declared
  description: The Ai API from Kamp Yeri — 3 operation(s) for ai.
  name: Kamp Yeri AI API
  slug: kampyeri-org-ai-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/kampyeri-org/capabilities/kampyeri-org-capability-edges.yml
  title: Kamp Yeri Business Capability Map
  type: CapabilityMap
  url: capabilities/kampyeri-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kampyeri-org/agentic-access/kampyeri-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kampyeri-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kampyeri-org/rules/kampyeri-org-rules.yml
  title: ''
  type: Spectral
  url: rules/kampyeri-org-rules.yml
- group: design
  href: https://artifacts.apis.io/kampyeri-org/json-ld/kampyeri-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kampyeri-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/kampyeri-org/vocabulary/kampyeri-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kampyeri-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kampyeri-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kampyeri-org/data-model/kampyeri-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kampyeri-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/kampyeri-org/errors/kampyeri-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kampyeri-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kampyeri-org/conformance/kampyeri-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kampyeri-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kampyeri-org/llms/kampyeri-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kampyeri-org-llms.txt
- group: other
  href: https://artifacts.apis.io/kampyeri-org/a2a/kampyeri-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kampyeri-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/kampyeri-org/mcp/kampyeri-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kampyeri-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kampyeri-org/mcp/kampyeri-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kampyeri-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kampyeri-org/well-known/kampyeri-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kampyeri-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/kampyeri-org/hosts/kampyeri-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kampyeri-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/kampyeri-org/vendors/kampyeri-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kampyeri-org-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://kampyeri.org/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.kampyeri.org/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.kampyeri.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kampyeri
- group: auth
  href: https://artifacts.apis.io/kampyeri-org/security/kampyeri-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kampyeri-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kampyeri.org/
created: '2026-11-13'
description: Kamp Yeri is a Turkish online platform that aggregates and showcases the best camping sites, caravan parks, glamping locations, and tiny houses across Turkey. Users can browse camps by region, city, or type, view detailed information, photos, prices, and amenities, and search for accommodations that suit their outdoor adventure needs.
image: https://kampyeri.org/images/hero-camping-sunset.jpg
json_schemas:
- name: AvailabilityResult
  property_count: 2
  slug: kampyeri-org-availability-result
- name: CampsiteDetail
  property_count: 16
  slug: kampyeri-org-campsite-detail
- name: CampsiteSummary
  property_count: 15
  slug: kampyeri-org-campsite-summary
jsonld:
- class_count: 4
  name: Kampyeri Org Context
  property_count: 27
  slug: kampyeri-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at kampyeri.org.
  name: Kamp Yeri MCP Server
  slug: kampyeri-org-mcp-yml
modified: '2026-11-13'
name: Kamp Yeri
nav: Providers
network: true
overview: 'Kamp Yeri publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: AI API. Tagged areas include Company, Camping, Travel, Turkey, and Outdoors.


  The Kamp Yeri catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kamp Yeri''s developer surface includes engineering blog, documentation, API reference, and 19 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Kamp Yeri API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: kampyeri-org-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 31.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kampyeri-org/kampyeri-org-2026-12-08T222405.png
security:
- kind: domain-security
  name: Kamp Yeri Domain Security
  slug: kampyeri-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search
  slug: kampyeri-org-search
  url: https://artifacts.apis.io/kampyeri-org/skills/kampyeri-org-search.md
slug: kampyeri-org
tags:
- Company
- Camping
- Travel
- Turkey
- Outdoors
website: https://kampyeri.org/
---
