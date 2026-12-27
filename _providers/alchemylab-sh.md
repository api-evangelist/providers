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
    agent_skills: false
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Full-depth, key-gated access to Horizon's aggregated AI-industry corpus — LLM-scored news, semantic search, a cited RAG answer endpoint, an incremental delta feed, regional lenses (china, korea, japan
  name: Horizon API
  slug: horizon-api
- baseURL: https://horizon.alchemylab.sh
  baseurl_source: declared
  description: Full-depth, key-gated access to Horizon's aggregated AI-industry corpus — LLM-scored news, semantic search, a cited RAG answer endpoint, an incremental delta feed, regional lenses (china, korea, japan
  name: Horizon API API
  slug: horizon-api-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/alchemylab-sh/mcp/alchemylab-sh-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/alchemylab-sh-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/alchemylab-sh/rules/alchemylab-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/alchemylab-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/alchemylab-sh/json-ld/alchemylab-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alchemylab-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/alchemylab-sh/vocabulary/alchemylab-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alchemylab-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/alchemylab-sh/conformance/alchemylab-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alchemylab-sh-conformance.yml
- group: design
  href: https://artifacts.apis.io/alchemylab-sh/data-model/alchemylab-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alchemylab-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/alchemylab-sh/errors/alchemylab-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alchemylab-sh-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/alchemylab-sh/llms/alchemylab-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alchemylab-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/alchemylab-sh/well-known/alchemylab-sh-horizon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alchemylab-sh-horizon-security.txt
- group: agent
  href: https://artifacts.apis.io/alchemylab-sh/well-known/alchemylab-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alchemylab-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/alchemylab-sh/hosts/alchemylab-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alchemylab-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/alchemylab-sh/vendors/alchemylab-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alchemylab-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alchemylab-sh/security/alchemylab-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alchemylab-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alchemylab.sh/
created: '2026-10-29'
description: Alchemy Lab is a software studio that builds a portfolio of AI‑enhanced products. Their offerings include GM Grimoire, an AI narrator for Foundry VTT; Horizon, a daily AI landscape briefing service; ArtistAlly, a convention‑organizing tool; JMD, an automated job‑search tracker; and upcoming projects like Stitchbook and SCP Researcher. The studio emphasizes human‑crafted content, refusing AI‑generated art, and operates with a small, collaborative team of developers and AI agents.
image: https://alchemylab.sh/og.png
json_schemas:
- name: ContentItem
  property_count: 12
  slug: alchemylab-sh-content-item
jsonld:
- class_count: 1
  name: Alchemylab Sh Context
  property_count: 12
  slug: alchemylab-sh-context
layout: provider
modified: '2026-10-29'
name: alchemylab-sh
nav: Providers
network: true
overview: 'alchemylab-sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Horizon API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Software, Studio, and Product.


  The alchemylab-sh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: alchemylab-sh API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: alchemylab-sh-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alchemylab-sh/alchemylab-sh-2026-11-03T120604.png
security:
- kind: domain-security
  name: alchemylab-sh Domain Security
  slug: alchemylab-sh-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alchemylab-sh
tags:
- Company
- Artificial Intelligence
- Software
- Studio
- Product
website: https://alchemylab.sh/
---
