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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only public API for searching opportunities, programs, and exporting data.
  name: Open Medici Public API
  slug: open-medici-public-api
- baseURL: https://openmedici.com
  baseurl_source: declared
  description: Read-only access to Open Medici's published opportunities, organizations, application seasons, awards, recipients, facets, and exports. Database vocabulary is discoverable through facet endpoints inst
  name: Open Medici Public API V1 API
  slug: open-medici-public-api-v1-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/openmedici-com/rules/openmedici-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openmedici-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openmedici-com/json-ld/openmedici-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openmedici-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openmedici-com/vocabulary/openmedici-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openmedici-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openmedici-com/data-model/openmedici-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openmedici-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/openmedici-com/errors/openmedici-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openmedici-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openmedici-com/conformance/openmedici-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openmedici-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openmedici-com/llms/openmedici-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openmedici-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openmedici-com/mcp/openmedici-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openmedici-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openmedici-com/well-known/openmedici-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openmedici-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openmedici-com/hosts/openmedici-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openmedici-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openmedici-com/vendors/openmedici-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openmedici-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://openmedici.com/developers
- group: auth
  href: https://artifacts.apis.io/openmedici-com/security/openmedici-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmedici-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openmedici.com/
created: '2026-11-19'
description: Open Medici provides a global directory of fellowships, grants, scholarships, prizes, residencies, and funds. Users can search by deadline, eligibility, funding amount, and source, accessing official information about academic and research opportunities worldwide. The platform aggregates data from institutions, foundations, and governments to help scholars discover financial support for their studies and projects.
image: https://openmedici.com/opengraph-image.png
json_schemas:
- name: AwardListResponse
  property_count: 2
  slug: openmedici-com-award-list-response
- name: CycleListResponse
  property_count: 2
  slug: openmedici-com-cycle-list-response
- name: FacetResponse
  property_count: 2
  slug: openmedici-com-facet-response
- name: OrganizationDetailResponse
  property_count: 1
  slug: openmedici-com-organization-detail-response
- name: ProgramDetailResponse
  property_count: 1
  slug: openmedici-com-program-detail-response
- name: SearchResponse
  property_count: 2
  slug: openmedici-com-search-response
jsonld:
- class_count: 25
  name: Openmedici Com Context
  property_count: 76
  slug: openmedici-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at openmedici.com.
  name: Open Medici MCP Server
  slug: openmedici-com-mcp-yml
modified: '2026-11-19'
name: Open Medici
nav: Providers
network: true
overview: 'Open Medici publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API V1 API, and 1 more. Tagged areas include Education, Grants, Scholarships, Research, and Fellowship.


  The Open Medici catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Medici''s developer surface includes API reference and 13 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Open Medici API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: openmedici-com-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 27.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 7.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Open Medici Domain Security
  slug: openmedici-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openmedici-com
tags:
- Education
- Grants
- Scholarships
- Research
- Fellowship
website: https://openmedici.com/
---
