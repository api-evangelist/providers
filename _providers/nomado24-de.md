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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nomado24 Agentic Access
  operation_count: 2
  slug: nomado24-de-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.nomado24.de
  baseurl_source: declared
  description: The Public API from Nomado24 — 2 operation(s) for public.
  name: Nomado24 Public API
  slug: nomado24-de-public-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/nomado24-de/capabilities/nomado24-de-capability-edges.yml
  title: Nomado24 Business Capability Map
  type: CapabilityMap
  url: capabilities/nomado24-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nomado24-de/agentic-access/nomado24-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nomado24-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nomado24-de/rules/nomado24-de-rules.yml
  title: ''
  type: Spectral
  url: rules/nomado24-de-rules.yml
- group: design
  href: https://artifacts.apis.io/nomado24-de/json-ld/nomado24-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nomado24-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/nomado24-de/vocabulary/nomado24-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nomado24-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nomado24-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nomado24-de/data-model/nomado24-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nomado24-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/nomado24-de/errors/nomado24-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nomado24-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nomado24-de/conformance/nomado24-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nomado24-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nomado24-de/llms/nomado24-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomado24-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/nomado24-de/mcp/nomado24-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nomado24-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/nomado24-de/hosts/nomado24-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomado24-de-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nomado24.de/de/datenschutz
- group: start
  title: ''
  type: Login
  url: https://www.nomado24.de/de/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nomado24.de/de/remote-jobs/developer
- group: company
  title: ''
  type: Blog
  url: https://www.nomado24.de/de/community/blog/category/nomadenleben
- group: docs
  title: ''
  type: APIReference
  url: https://www.nomado24.de/llms.txt
- group: auth
  href: https://artifacts.apis.io/nomado24-de/security/nomado24-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomado24-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomado24.de/
created: '2026-11-19'
description: Nomado24 is a German platform that connects remote job seekers with employers offering fully remote positions across Europe. The service provides AI‑driven job matching, a personal dashboard for applications, and tools for companies to post remote opportunities. It features a multilingual interface, career guides, and a subscription model for premium job‑search assistance. The site emphasizes genuine remote work, avoiding attendance requirements, and includes media coverage from German news outlets.
image: https://www.nomado24.de/de/opengraph-image?7298eac0b9056e76
json_schemas:
- name: Job
  property_count: 14
  slug: nomado24-de-job
- name: JobsV2Response
  property_count: 7
  slug: nomado24-de-jobs-v2-response
- name: Meta
  property_count: 7
  slug: nomado24-de-meta
jsonld:
- class_count: 6
  name: Nomado24 De Context
  property_count: 57
  slug: nomado24-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.nomado24.de.
  name: Nomado24 MCP Server
  slug: nomado24-de-mcp-yml
modified: '2026-11-19'
name: Nomado24
nav: Providers
network: true
overview: 'Nomado24 publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Remote Jobs, Artificial Intelligence, Germany, Europe, and Job Search.


  The Nomado24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nomado24''s developer surface includes engineering blog, API reference, and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Nomado24 API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: nomado24-de-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 36.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Nomado24 Domain Security
  slug: nomado24-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-jobs
  slug: nomado24-de-list-jobs
  url: https://artifacts.apis.io/nomado24-de/skills/nomado24-de-list-jobs.md
slug: nomado24-de
tags:
- Remote Jobs
- Artificial Intelligence
- Germany
- Europe
- Job Search
website: https://nomado24.de/
---
