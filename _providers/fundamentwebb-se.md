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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fundament Agentic Access
  operation_count: 4
  slug: fundamentwebb-se-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.fundamentwebb.se
  baseurl_source: declared
  description: Company profiles (Sweden, Norway, Finland, United Kingdom)
  name: Fundament Company API
  slug: fundamentwebb-se-company-api
- baseURL: https://api.fundamentwebb.se
  baseurl_source: declared
  description: Annual report figures
  name: Fundament Financials API
  slug: fundamentwebb-se-financials-api
- baseURL: https://api.fundamentwebb.se
  baseurl_source: declared
  description: Free helpers
  name: Fundament Free API
  slug: fundamentwebb-se-free-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/fundamentwebb-se/capabilities/fundamentwebb-se-capability-edges.yml
  title: Fundament Business Capability Map
  type: CapabilityMap
  url: capabilities/fundamentwebb-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fundamentwebb-se/agentic-access/fundamentwebb-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fundamentwebb-se-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fundamentwebb-se/rules/fundamentwebb-se-rules.yml
  title: ''
  type: Spectral
  url: rules/fundamentwebb-se-rules.yml
- group: design
  href: https://artifacts.apis.io/fundamentwebb-se/vocabulary/fundamentwebb-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fundamentwebb-se-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fundamentwebb-se/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fundamentwebb-se/errors/fundamentwebb-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundamentwebb-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fundamentwebb-se/conformance/fundamentwebb-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundamentwebb-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fundamentwebb-se/llms/fundamentwebb-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundamentwebb-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/fundamentwebb-se/mcp/fundamentwebb-se-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fundamentwebb-se-mcp.yml
- group: other
  href: https://artifacts.apis.io/fundamentwebb-se/hosts/fundamentwebb-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fundamentwebb-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/fundamentwebb-se/vendors/fundamentwebb-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fundamentwebb-se-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fundamentwebb-se/security/fundamentwebb-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundamentwebb-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundamentwebb.se/
created: '2026-11-08'
description: Fundament is a web agency based in Jönköping, Sweden, offering modern, mobile‑responsive websites for craftsmen and small businesses across the country. They provide design, development, hosting, SEO, and ongoing maintenance, with transparent pricing and a focus on helping clients increase online visibility and acquire more customers. Their services include custom website design, e‑commerce solutions, and continuous support to ensure a strong online presence for local businesses. By combining aesthetic design with technical expertise, Fundament helps clients attract more customers and grow their digital footprint.
layout: provider
mcp_servers:
- description: Remote MCP server at api.fundamentwebb.se.
  name: Fundament MCP Server
  slug: fundamentwebb-se-mcp-yml
modified: '2026-11-08'
name: Fundament
nav: Providers
network: true
overview: 'Fundament publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Company API, Financials API, and Free API. Tagged areas include Web Agency, Web Design, Small Business, Sweden, and Jönköping.


  The Fundament catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Fundament API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: fundamentwebb-se-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 24.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.8
    developer_ergonomics: 6.3
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/fundamentwebb-se/fundamentwebb-se-2026-12-08T211026.png
security:
- kind: domain-security
  name: Fundament Domain Security
  slug: fundamentwebb-se-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-company
  slug: fundamentwebb-se-get-company
  url: https://artifacts.apis.io/fundamentwebb-se/skills/fundamentwebb-se-get-company.md
slug: fundamentwebb-se
tags:
- Web Agency
- Web Design
- Small Business
- Sweden
- Jönköping
website: https://fundamentwebb.se/
---
