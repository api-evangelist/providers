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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Free Agentic Publication Digester Agentic Access
  operation_count: 7
  slug: fapd-info-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Day API from Free Agentic Publication Digester — 1 operation(s) for day.
  name: Free Agentic Publication Digester Day API
  slug: fapd-info-day-api
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Digests.json API from Free Agentic Publication Digester — 1 operation(s) for digests.json.
  name: Free Agentic Publication Digester Digests.json API
  slug: fapd-info-digests-json-api
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Feed.xml API from Free Agentic Publication Digester — 1 operation(s) for feed.xml.
  name: Free Agentic Publication Digester Feed.xml API
  slug: fapd-info-feed-xml-api
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Free Agentic Publication Digester — Static Read API API from Free Agentic Publication Digester — 1 operation(s) for free agentic publication digester — static read api.
  name: Free Agentic Publication Digester Free Agentic Publication Digester — Static Read API
  slug: fapd-info-free-agentic-publication-digester-static-read-api-api
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Llms.txt API from Free Agentic Publication Digester — 1 operation(s) for llms.txt.
  name: Free Agentic Publication Digester Llms.txt API
  slug: fapd-info-llms-txt-api
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Sources.json API from Free Agentic Publication Digester — 1 operation(s) for sources.json.
  name: Free Agentic Publication Digester Sources.json API
  slug: fapd-info-sources-json-api
- baseURL: https://fapd.info
  baseurl_source: declared
  description: The Today.json API from Free Agentic Publication Digester — 1 operation(s) for today.json.
  name: Free Agentic Publication Digester Today.json API
  slug: fapd-info-today-json-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/fapd-info/capabilities/fapd-info-capability-edges.yml
  title: Free Agentic Publication Digester Business Capability Map
  type: CapabilityMap
  url: capabilities/fapd-info-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fapd-info/agentic-access/fapd-info-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fapd-info-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fapd-info/rules/fapd-info-rules.yml
  title: ''
  type: Spectral
  url: rules/fapd-info-rules.yml
- group: design
  href: https://artifacts.apis.io/fapd-info/errors/fapd-info-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fapd-info-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fapd-info/conformance/fapd-info-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fapd-info-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fapd-info/llms/fapd-info-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fapd-info-llms.txt
- group: agent
  href: https://artifacts.apis.io/fapd-info/mcp/fapd-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fapd-info-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fapd-info/well-known/fapd-info-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fapd-info-well-known.yml
- group: other
  href: https://artifacts.apis.io/fapd-info/hosts/fapd-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fapd-info-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fapd.info/privacy.html
- group: auth
  href: https://artifacts.apis.io/fapd-info/security/fapd-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fapd-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fapd.info/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fapd.info/.well-known/agent-skills/index.json
created: '2026-11-07'
description: Free Agentic Publication Digester (FAPD) provides an automated, citation‑bound, opinion‑agnostic daily digest of official United States government publications. It aggregates congressional, executive, and judicial documents, presenting them in a human‑readable format and as structured data for AI agents. The service updates throughout the day, ensuring timely access to new federal records, and includes source guides, methods, and licensing information.
layout: provider
mcp_servers:
- description: Remote MCP server at fapd.info.
  name: Free Agentic Publication Digester MCP Server
  slug: fapd-info-mcp-yml
modified: '2026-11-07'
name: Free Agentic Publication Digester
nav: Providers
network: true
overview: 'Free Agentic Publication Digester publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Day API, Digests.json API, Feed.xml API, and 4 more. Tagged areas include Government, Data, Daily Digest, and Open Data.


  The Free Agentic Publication Digester catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Free Agentic Publication Digester API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: fapd-info-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 13.3
      score: 11.7
      weight: 0.15
    base: 24.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 41.8
    developer_ergonomics: 6.3
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Free Agentic Publication Digester Domain Security
  slug: fapd-info-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fapd-info
tags:
- Government
- Data
- Daily Digest
- Open Data
website: https://fapd.info/
---
