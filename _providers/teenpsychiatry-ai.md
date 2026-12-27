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
    pagination_ratio: na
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
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Psychiatry for Teens Agentic Access
  operation_count: 4
  slug: teenpsychiatry-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://teenpsychiatry.ai
  baseurl_source: declared
  description: Clinician-reviewed editorial content.
  name: Psychiatry for Teens Articles API
  slug: teenpsychiatry-ai-articles-api
- baseURL: https://teenpsychiatry.ai
  baseurl_source: declared
  description: Model Context Protocol transport.
  name: Psychiatry for Teens MCP API
  slug: teenpsychiatry-ai-mcp-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/teenpsychiatry-ai/capabilities/teenpsychiatry-ai-capability-edges.yml
  title: Psychiatry for Teens Business Capability Map
  type: CapabilityMap
  url: capabilities/teenpsychiatry-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/teenpsychiatry-ai/data-model/teenpsychiatry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teenpsychiatry-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/teenpsychiatry-ai/agentic-access/teenpsychiatry-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teenpsychiatry-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/teenpsychiatry-ai/rules/teenpsychiatry-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/teenpsychiatry-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/teenpsychiatry-ai/vocabulary/teenpsychiatry-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teenpsychiatry-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/teenpsychiatry-ai/security/teenpsychiatry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teenpsychiatry-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/teenpsychiatry-ai/errors/teenpsychiatry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teenpsychiatry-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teenpsychiatry-ai/conformance/teenpsychiatry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teenpsychiatry-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teenpsychiatry-ai/llms/teenpsychiatry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teenpsychiatry-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/teenpsychiatry-ai/a2a/teenpsychiatry-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/teenpsychiatry-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/teenpsychiatry-ai/mcp/teenpsychiatry-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/teenpsychiatry-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/teenpsychiatry-ai/mcp/teenpsychiatry-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teenpsychiatry-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teenpsychiatry-ai/well-known/teenpsychiatry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teenpsychiatry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/teenpsychiatry-ai/hosts/teenpsychiatry-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teenpsychiatry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/teenpsychiatry-ai/vendors/teenpsychiatry-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teenpsychiatry-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://teenpsychiatry.ai/
- group: company
  title: ''
  type: About
  url: https://teenpsychiatry.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://teenpsychiatry.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teenpsychiatry.ai/privacy
created: '2026-11-25'
description: Teen Psychiatry AI is an independent information site providing open‑access rating scales, evidence syntheses, and clinical reference guides for clinicians, trainees, parents, and educators treating adolescents with psychiatric conditions. Published by Emora Health, the platform offers in‑depth guides, practical tools, research summaries, and plain‑language explainers, all reviewed by licensed clinicians before publication.
image: https://teenpsychiatry.ai/teenpsychiatryai/opengraph-image-1aki5r?722a5698e6ba8117
json_schemas:
- name: ArticleList
  property_count: 0
  slug: teenpsychiatry-ai-article-list
- name: Article
  property_count: 0
  slug: teenpsychiatry-ai-article
layout: provider
mcp_servers:
- description: Remote MCP server at teenpsychiatry.ai.
  name: Psychiatry for Teens MCP Server
  slug: teenpsychiatry-ai-mcp-yml
modified: '2026-11-25'
name: Psychiatry for Teens
nav: Providers
network: true
overview: 'Psychiatry for Teens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Articles API and MCP API. Tagged areas include Healthcare, Psychiatry, Adolescents, Clinical Tools, and Open Access.


  The Psychiatry for Teens catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Psychiatry for Teens API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: teenpsychiatry-ai-rules
score:
  band: thin
  composite: 26.4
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
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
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
  name: Psychiatry for Teens Domain Security
  slug: teenpsychiatry-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teenpsychiatry-ai
tags:
- Healthcare
- Psychiatry
- Adolescents
- Clinical Tools
- Open Access
website: https://teenpsychiatry.ai/
---
