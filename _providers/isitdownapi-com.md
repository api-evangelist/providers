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
    agentic_commerce: self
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 60SecMonitor Agentic Access
  operation_count: 3
  slug: isitdownapi-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.isitdownapi.com
  baseurl_source: declared
  description: The Incidents API from 60SecMonitor — 1 operation(s) for incidents.
  name: 60SecMonitor Incidents API
  slug: isitdownapi-com-incidents-api
- baseURL: https://api.isitdownapi.com
  baseurl_source: declared
  description: The Status API from 60SecMonitor — 2 operation(s) for status.
  name: 60SecMonitor Status API
  slug: isitdownapi-com-status-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/isitdownapi-com/capabilities/isitdownapi-com-capability-edges.yml
  title: 60SecMonitor Business Capability Map
  type: CapabilityMap
  url: capabilities/isitdownapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/isitdownapi-com/agentic-access/isitdownapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isitdownapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/isitdownapi-com/rules/isitdownapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/isitdownapi-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/isitdownapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/isitdownapi-com/errors/isitdownapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isitdownapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isitdownapi-com/conformance/isitdownapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isitdownapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/isitdownapi-com/llms/isitdownapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isitdownapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/isitdownapi-com/mcp/isitdownapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/isitdownapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/isitdownapi-com/well-known/isitdownapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isitdownapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/isitdownapi-com/hosts/isitdownapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isitdownapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/isitdownapi-com/vendors/isitdownapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isitdownapi-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://isitdownapi.com/category/security
- group: commercial
  title: ''
  type: Pricing
  url: https://isitdownapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://isitdownapi.com/blog/site-uptime-launch
- group: auth
  href: https://artifacts.apis.io/isitdownapi-com/security/isitdownapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isitdownapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isitdownapi-com/security/isitdownapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isitdownapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isitdownapi.com/
created: '2026-11-12'
description: 60SecMonitor provides real-time vendor outage monitoring for Site Reliability Engineers (SREs). It offers AI‑drafted incident hypotheses, multi‑region synthetic checks, and a public detection scoreboard. Users can query whether a vendor is down for a cent, retrieve recent incidents, or monitor up to 25 vendors simultaneously for a small fee, all paid in USDC without requiring signup. The service aims to replace noisy social‑media alerts with reliable, programmatic outage data.
image: https://isitdownapi.com/opengraph-v2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.isitdownapi.com.
  name: 60SecMonitor MCP Server
  slug: isitdownapi-com-mcp-yml
modified: '2026-11-12'
name: 60SecMonitor
nav: Providers
network: true
overview: '60SecMonitor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Incidents API and Status API. Tagged areas include Monitoring, Outage, Real-Time, and SRE.


  The 60SecMonitor catalog on APIs.io includes 1 Spectral governance ruleset.


  60SecMonitor''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: 60SecMonitor API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: isitdownapi-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.04
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 4.1
    discoverability: 76.7
    operational_transparency: 9.5
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/isitdownapi-com/isitdownapi-com-2026-12-08T221350.png
security:
- kind: domain-security
  name: 60SecMonitor Domain Security
  slug: isitdownapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 60SecMonitor Vulnerability Disclosure
  slug: isitdownapi-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: status
  slug: isitdownapi-com-status
  url: https://artifacts.apis.io/isitdownapi-com/skills/isitdownapi-com-status.md
slug: isitdownapi-com
tags:
- Monitoring
- Outage
- Real-Time
- SRE
website: https://isitdownapi.com/
---
