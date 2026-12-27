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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sniff Dog Genetics Atlas Agentic Access
  operation_count: 23
  slug: sniff-world-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: Breed profiles, genetic geometry, nearest breeds.
  name: Sniff Dog Genetics Atlas Breeds API
  slug: sniff-world-breeds-api
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: The companion API from Sniff Dog Genetics Atlas — 4 operation(s) for companion.
  name: Sniff Dog Genetics Atlas Companion API
  slug: sniff-world-companion-api
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: Filtered search, semantic search, metadata.
  name: Sniff Dog Genetics Atlas Discovery API
  slug: sniff-world-discovery-api
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: Disease → gene/variant/breed links (knowledge graph).
  name: Sniff Dog Genetics Atlas Diseases API
  slug: sniff-world-diseases-api
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: Variants within a gene.
  name: Sniff Dog Genetics Atlas Genes API
  slug: sniff-world-genes-api
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: Service orientation, health, agent manual.
  name: Sniff Dog Genetics Atlas Meta API
  slug: sniff-world-meta-api
- baseURL: https://api.sniff.world
  baseurl_source: declared
  description: Single-variant lookup and the joined context query.
  name: Sniff Dog Genetics Atlas Variants API
  slug: sniff-world-variants-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/sniff-world/capabilities/sniff-world-capability-edges.yml
  title: Sniff Dog Genetics Atlas Business Capability Map
  type: CapabilityMap
  url: capabilities/sniff-world-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sniff-world/agentic-access/sniff-world-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sniff-world-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sniff-world/rules/sniff-world-rules.yml
  title: ''
  type: Spectral
  url: rules/sniff-world-rules.yml
- group: design
  href: https://artifacts.apis.io/sniff-world/json-ld/sniff-world-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sniff-world-context.jsonld
- group: design
  href: https://artifacts.apis.io/sniff-world/vocabulary/sniff-world-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sniff-world-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sniff-world/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sniff-world/data-model/sniff-world-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sniff-world-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sniff-world/security/sniff-world-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sniff-world-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sniff-world/errors/sniff-world-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sniff-world-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sniff-world/conformance/sniff-world-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sniff-world-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sniff-world/llms/sniff-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sniff-world-llms.txt
- group: build
  href: https://artifacts.apis.io/sniff-world/mcp/sniff-world-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sniff-world-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sniff-world/mcp/sniff-world-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sniff-world-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sniff-world/well-known/sniff-world-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sniff-world-security.txt
- group: agent
  href: https://artifacts.apis.io/sniff-world/well-known/sniff-world-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sniff-world-well-known.yml
- group: other
  href: https://artifacts.apis.io/sniff-world/hosts/sniff-world-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sniff-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/sniff-world/vendors/sniff-world-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sniff-world-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sniff.world/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sniff.world/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://sniff.world/press/
- group: start
  title: ''
  type: Login
  url: https://sniff.world/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sniff.world/changelog/
- group: auth
  href: https://artifacts.apis.io/sniff-world/security/sniff-world-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sniff-world-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sniff-world/security/sniff-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sniff-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sniff.world/
created: '2026-11-24'
description: Sniff Dog Genetics Atlas provides a comprehensive, free, and continuously growing atlas of dog genetics. It aggregates all scientific measurements about dogs, offering detailed breed information, disease data, and genetic markers. Users can explore their own dog's genetics, see cited sources, and discover traits that have not been studied before. The platform aims to make canine genetic knowledge accessible to researchers, veterinarians, and pet owners alike, with a commitment to open data and transparent methodology.
image: https://sniff.world/og-card-2.png
jsonld:
- class_count: 2
  name: Sniff World Context
  property_count: 6
  slug: sniff-world-context
layout: provider
mcp_servers:
- description: Remote MCP server at sniff.world.
  name: Sniff Dog Genetics Atlas MCP Server
  slug: sniff-world-mcp-yml
modified: '2026-11-24'
name: Sniff Dog Genetics Atlas
nav: Providers
network: true
overview: 'Sniff Dog Genetics Atlas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Breeds API, Companion API, Discovery API, and 4 more. Tagged areas include Genetics, Dogs, Atlas, Open Data, and Science.


  The Sniff Dog Genetics Atlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sniff Dog Genetics Atlas'' developer surface includes changelog and 24 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Sniff Dog Genetics Atlas API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: sniff-world-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 13.3
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 1.7
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Sniff Dog Genetics Atlas Domain Security
  slug: sniff-world-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sniff Dog Genetics Atlas Vulnerability Disclosure
  slug: sniff-world-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sniff-world-disease-lookup
  slug: sniff-world-disease-lookup
  url: https://artifacts.apis.io/sniff-world/skills/sniff-world-disease-lookup.md
slug: sniff-world
tags:
- Genetics
- Dogs
- Atlas
- Open Data
- Science
website: https://sniff.world/
---
