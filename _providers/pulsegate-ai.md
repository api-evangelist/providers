---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PulseGate Agentic Access
  operation_count: 11
  slug: pulsegate-ai-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.pulsegate.ai
  baseurl_source: declared
  description: Keyless, read-only HTTP API over the PulseGate global software index - bounded catalogue search, app listings and facets, categories, public index statistics, individual project records and the indust
  name: PulseGate API
  slug: pulsegate-api
- description: Remote Model Context Protocol server (ai.pulsegate/provenance) over stateless Streamable HTTP JSON-RPC, offering bounded software search, unknown requirements and the origins of project identifiers, a
  name: PulseGate MCP Server
  slug: pulsegate-mcp-server
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/pulsegate-ai/agentic-access/pulsegate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pulsegate-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pulsegate-ai/rate-limits/pulsegate-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pulsegate-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pulsegate-ai/rules/pulsegate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pulsegate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pulsegate-ai/json-ld/pulsegate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pulsegate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pulsegate-ai/vocabulary/pulsegate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pulsegate-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pulsegate-ai/data-model/pulsegate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pulsegate-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pulsegate-ai/changelog/pulsegate-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pulsegate-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/pulsegate-ai/errors/pulsegate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pulsegate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pulsegate-ai/conformance/pulsegate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pulsegate-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/pulsegate-ai/mcp/pulsegate-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pulsegate-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/pulsegate-ai/well-known/pulsegate-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pulsegate-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/pulsegate-ai/well-known/pulsegate-ai-pulsegate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pulsegate-ai-pulsegate-security.txt
- group: build
  href: https://artifacts.apis.io/pulsegate-ai/integrations/pulsegate-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pulsegate-ai-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pulsegate.ai/terms
- group: agent
  href: https://artifacts.apis.io/pulsegate-ai/llms/pulsegate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulsegate-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pulsegate-ai/well-known/pulsegate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pulsegate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pulsegate-ai/hosts/pulsegate-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pulsegate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pulsegate-ai/vendors/pulsegate-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pulsegate-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PulseGate
- group: auth
  href: https://artifacts.apis.io/pulsegate-ai/security/pulsegate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pulsegate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pulsegate-ai/security/pulsegate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulsegate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pulsegate.ai/
- group: other
  title: ''
  type: APICatalog
  url: https://www.pulsegate.ai/.well-known/api-catalog
- group: docs
  title: ''
  type: Documentation
  url: https://www.pulsegate.ai/developers
- group: operate
  title: ''
  type: StatusPage
  url: https://www.pulsegate.ai/status
- group: company
  title: ''
  type: About
  url: https://www.pulsegate.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pulsegate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pulsegate.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.pulsegate.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pulsegate.ai/blog
created: '2026-11-22'
description: PulseGate is a global software index that aggregates public signals from repositories, app stores, and launch platforms to provide a comprehensive, AI‑enhanced view of the software ecosystem. It helps product teams, analysts, and developers discover emerging projects, track changes, and understand market trends through publicly available evidence. Operated by Dymaxio s.r.o. and founded by Lukas Nacovsky, PulseGate combines specialized AI agents with human supervision to deliver actionable insights across the software landscape.
json_schemas:
- name: AppsPage
  property_count: 3
  slug: pulsegate-ai-apps-page
- name: AppsUnavailable
  property_count: 4
  slug: pulsegate-ai-apps-unavailable
- name: FacetCounts
  property_count: 5
  slug: pulsegate-ai-facet-counts
- name: McpRequest
  property_count: 0
  slug: pulsegate-ai-mcp-request
- name: PublicStats
  property_count: 11
  slug: pulsegate-ai-public-stats
- name: SearchResponse
  property_count: 14
  slug: pulsegate-ai-search-response
jsonld:
- class_count: 59
  name: Pulsegate Ai Context
  property_count: 196
  slug: pulsegate-ai-context
layout: provider
mcp_servers:
- description: Bounded software search, unknown requirements, and the origins of project identifiers.
  name: PulseGate MCP (ai.pulsegate/provenance)
  slug: pulsegate-mcp-ai-pulsegate-provenance
modified: '2026-12-23'
name: PulseGate
nav: Providers
network: true
overview: 'PulseGate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Software, Index, Artificial Intelligence, and Analytics.


  The PulseGate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PulseGate''s developer surface includes changelog, documentation, engineering blog, and 27 more developer resources.'
random_paper: 17
rate_limits:
- limit_count: 7
  name: PulseGate Rate Limits
  slug: pulsegate-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PulseGate API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 7
  slug: pulsegate-ai-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 32.7
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 11.6
    discoverability: 81.7
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PulseGate Domain Security
  slug: pulsegate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PulseGate Vulnerability Disclosure
  slug: pulsegate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pulsegate-ai
tags:
- Company
- Software
- Index
- Artificial Intelligence
- Analytics
- Global
website: https://www.pulsegate.ai/
---
