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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: OwnerSpec Agentic Access
  operation_count: 10
  slug: ownerspec-com-agentic-access
  summary_line: 10 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The A2a API from OwnerSpec — 1 operation(s) for a2a.
  name: OwnerSpec A2a API
  slug: ownerspec-com-a2a-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Agent API from OwnerSpec — 1 operation(s) for agent.
  name: OwnerSpec Agent API
  slug: ownerspec-com-agent-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Index.json API from OwnerSpec — 1 operation(s) for index.json.
  name: OwnerSpec Index.json API
  slug: ownerspec-com-index-json-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Index.md API from OwnerSpec — 1 operation(s) for index.md.
  name: OwnerSpec Index.md API
  slug: ownerspec-com-index-md-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Index.xml API from OwnerSpec — 1 operation(s) for index.xml.
  name: OwnerSpec Index.xml API
  slug: ownerspec-com-index-xml-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Llms Full.txt API from OwnerSpec — 1 operation(s) for llms full.txt.
  name: OwnerSpec Llms Full.txt API
  slug: ownerspec-com-llms-full-txt-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Llms.txt API from OwnerSpec — 1 operation(s) for llms.txt.
  name: OwnerSpec Llms.txt API
  slug: ownerspec-com-llms-txt-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Mcp API from OwnerSpec — 1 operation(s) for mcp.
  name: OwnerSpec MCP API
  slug: ownerspec-com-mcp-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The OwnerSpec Read Only Content API API from OwnerSpec — 1 operation(s) for ownerspec read only content api.
  name: OwnerSpec OwnerSpec Read Only Content API
  slug: ownerspec-com-ownerspec-read-only-content-api-api
- baseURL: https://ownerspec.com
  baseurl_source: declared
  description: The Sitemap.xml API from OwnerSpec — 1 operation(s) for sitemap.xml.
  name: OwnerSpec Sitemap.xml API
  slug: ownerspec-com-sitemap-xml-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/ownerspec-com/capabilities/ownerspec-com-capability-edges.yml
  title: OwnerSpec Business Capability Map
  type: CapabilityMap
  url: capabilities/ownerspec-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ownerspec-com/agentic-access/ownerspec-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ownerspec-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ownerspec-com/rules/ownerspec-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ownerspec-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ownerspec-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ownerspec-com/security/ownerspec-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ownerspec-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ownerspec-com/errors/ownerspec-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ownerspec-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ownerspec-com/conformance/ownerspec-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ownerspec-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ownerspec-com/llms/ownerspec-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ownerspec-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ownerspec-com/a2a/ownerspec-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ownerspec-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ownerspec-com/mcp/ownerspec-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ownerspec-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ownerspec-com/well-known/ownerspec-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ownerspec-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ownerspec-com/well-known/ownerspec-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ownerspec-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ownerspec-com/hosts/ownerspec-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ownerspec-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ownerspec-com/vendors/ownerspec-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ownerspec-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ownerspec.com/air/guides/
- group: auth
  href: https://artifacts.apis.io/ownerspec-com/security/ownerspec-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ownerspec-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ownerspec-com/security/ownerspec-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownerspec-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ownerspec.com/
created: '2026-11-20'
description: OwnerSpec provides independent, numbers‑first reference information for home water, plumbing, and air equipment. The site offers calculators, guides, parts listings, and reviews to help homeowners size, select, and maintain systems such as water softeners, filters, water heaters, showers, garbage disposals, air purifiers, thermostats, and more. All data is sourced from manufacturers, EPA, NSF/ANSI, and other authoritative bodies, with affiliate disclosures and clear citations. Content is regularly updated and includes formulas, inputs, and source references, enabling users to verify specifications without relying on vendor claims.
image: https://ownerspec.com/images/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at ownerspec.com.
  name: OwnerSpec MCP Server
  slug: ownerspec-com-mcp-yml
modified: '2026-11-20'
name: OwnerSpec
nav: Providers
network: true
overview: 'OwnerSpec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including A2a API, Agent API, Index.json API, and 7 more. Tagged areas include Homes, Plumbing, Water, Air, and Guides.


  The OwnerSpec catalog on APIs.io includes 1 Spectral governance ruleset.


  OwnerSpec''s developer surface includes documentation and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: OwnerSpec API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ownerspec-com-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.5
    developer_ergonomics: 15.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OwnerSpec Domain Security
  slug: ownerspec-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OwnerSpec Vulnerability Disclosure
  slug: ownerspec-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-site-index
  slug: ownerspec-com-getsiteindex
  url: https://artifacts.apis.io/ownerspec-com/skills/ownerspec-com-getsiteindex.md
slug: ownerspec-com
tags:
- Homes
- Plumbing
- Water
- Air
- Guides
website: https://ownerspec.com/
---
