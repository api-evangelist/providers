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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Emora Health Agentic Access
  operation_count: 4
  slug: teenadhd-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://teenadhd.ai
  baseurl_source: declared
  description: Clinician-reviewed editorial content.
  name: Emora Health Articles API
  slug: teenadhd-ai-articles-api
- baseURL: https://teenadhd.ai
  baseurl_source: declared
  description: Model Context Protocol transport.
  name: Emora Health MCP API
  slug: teenadhd-ai-mcp-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/teenadhd-ai/capabilities/teenadhd-ai-capability-edges.yml
  title: Emora Health Business Capability Map
  type: CapabilityMap
  url: capabilities/teenadhd-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/teenadhd-ai/agentic-access/teenadhd-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teenadhd-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/teenadhd-ai/rules/teenadhd-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/teenadhd-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/teenadhd-ai/json-ld/teenadhd-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teenadhd-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/teenadhd-ai/vocabulary/teenadhd-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teenadhd-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teenadhd-ai/data-model/teenadhd-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teenadhd-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/teenadhd-ai/errors/teenadhd-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teenadhd-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teenadhd-ai/conformance/teenadhd-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teenadhd-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teenadhd-ai/llms/teenadhd-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teenadhd-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/teenadhd-ai/a2a/teenadhd-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/teenadhd-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/teenadhd-ai/mcp/teenadhd-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/teenadhd-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/teenadhd-ai/mcp/teenadhd-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teenadhd-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teenadhd-ai/well-known/teenadhd-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teenadhd-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/teenadhd-ai/hosts/teenadhd-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teenadhd-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/teenadhd-ai/vendors/teenadhd-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teenadhd-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teenadhd.ai/privacy
- group: auth
  href: https://artifacts.apis.io/teenadhd-ai/security/teenadhd-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teenadhd-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teenadhd.ai/
created: '2026-11-25'
description: Emora Health operates the teenadhd.ai website, an independent information hub offering tools, stories, and evidence‑based resources for teens with ADHD and their families. The site provides clinical‑reviewed guides on school accommodations, executive‑function systems, evaluations, therapy, medication, and related mental‑health topics, all curated by licensed clinicians and funded by Emora Health.
image: https://teenadhd.ai/teenadhd/opengraph-image-156309?d92a4a2b1481a366
json_schemas:
- name: ArticleList
  property_count: 3
  slug: teenadhd-ai-article-list
- name: Article
  property_count: 2
  slug: teenadhd-ai-article
jsonld:
- class_count: 4
  name: Teenadhd Ai Context
  property_count: 11
  slug: teenadhd-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at teenadhd.ai.
  name: Emora Health MCP Server
  slug: teenadhd-ai-mcp-yml
modified: '2026-11-25'
name: Emora Health
nav: Providers
network: true
overview: 'Emora Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Articles API and MCP API. Tagged areas include Health, Mental Health, ADHD, Teens, and Education.


  The Emora Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Emora Health API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: teenadhd-ai-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 12.1
      score: 12.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Emora Health Domain Security
  slug: teenadhd-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teenadhd-ai
tags:
- Health
- Mental Health
- ADHD
- Teens
- Education
website: https://teenadhd.ai/
---
