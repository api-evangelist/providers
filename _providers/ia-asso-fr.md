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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IA-Asso.fr Agentic Access
  operation_count: 6
  slug: ia-asso-fr-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Public REST API for French associations directory
  name: IA-Asso.fr Public API
  slug: ia-asso-fr-public-api
- baseURL: https://ia-asso.fr/api
  baseurl_source: declared
  description: The Associations API from IA-Asso.fr — 1 operation(s) for associations.
  name: IA-Asso.fr Associations API
  slug: ia-asso-fr-associations-api
- baseURL: https://ia-asso.fr/api
  baseurl_source: declared
  description: The Departements API from IA-Asso.fr — 1 operation(s) for departements.
  name: IA-Asso.fr Departements API
  slug: ia-asso-fr-departements-api
- baseURL: https://ia-asso.fr/api
  baseurl_source: declared
  description: The Search API from IA-Asso.fr — 2 operation(s) for search.
  name: IA-Asso.fr Search API
  slug: ia-asso-fr-search-api
- baseURL: https://ia-asso.fr/api
  baseurl_source: declared
  description: The Stats API from IA-Asso.fr — 2 operation(s) for stats.
  name: IA-Asso.fr Stats API
  slug: ia-asso-fr-stats-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/ia-asso-fr/capabilities/ia-asso-fr-capability-edges.yml
  title: IA-Asso.fr Business Capability Map
  type: CapabilityMap
  url: capabilities/ia-asso-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ia-asso-fr/agentic-access/ia-asso-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ia-asso-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ia-asso-fr/rules/ia-asso-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/ia-asso-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/ia-asso-fr/json-ld/ia-asso-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ia-asso-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/ia-asso-fr/vocabulary/ia-asso-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ia-asso-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ia-asso-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ia-asso-fr/data-model/ia-asso-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ia-asso-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/ia-asso-fr/errors/ia-asso-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ia-asso-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ia-asso-fr/conformance/ia-asso-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ia-asso-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ia-asso-fr/llms/ia-asso-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ia-asso-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/ia-asso-fr/a2a/ia-asso-fr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ia-asso-fr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ia-asso-fr/well-known/ia-asso-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ia-asso-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/ia-asso-fr/hosts/ia-asso-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ia-asso-fr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ia-asso-fr/security/ia-asso-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ia-asso-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ia-asso.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://ia-asso.fr/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://ia-asso.fr/api-documentation
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ia-asso.fr/.well-known/agent-skills/index.json
created: '2026-11-11'
description: IA-Asso.fr provides a comprehensive directory of French associations, aggregating data from the national association registry (RNA). It offers enriched RNA data, searchable by city, department, activity, or name, and includes API access via a REST interface and an MCP server for AI assistants. The platform aims to facilitate volunteer connections, research, and public access to association information.
image: https://ia-asso.fr/og-image.png
jsonld:
- class_count: 3
  name: Ia Asso Fr Context
  property_count: 29
  slug: ia-asso-fr-context
layout: provider
modified: '2026-11-11'
name: IA-Asso.fr
nav: Providers
network: true
overview: 'IA-Asso.fr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Associations API, Departements API, Search API, and 2 more. Tagged areas include Associations, Directory, French, Open Data, and MCP.


  The IA-Asso.fr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IA-Asso.fr''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: IA-Asso.fr API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: ia-asso-fr-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 28.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 54.6
    developer_ergonomics: 18.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ia-asso-fr/ia-asso-fr-2026-12-08T215720.png
security:
- kind: domain-security
  name: IA-Asso.fr Domain Security
  slug: ia-asso-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ia-asso-fr
tags:
- Associations
- Directory
- French
- Open Data
- MCP
website: https://ia-asso.fr/
---
