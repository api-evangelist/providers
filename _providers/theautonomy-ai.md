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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: theautonomy-ai Agentic Access
  operation_count: 12
  slug: theautonomy-ai-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The A2a API from theautonomy-ai — 1 operation(s) for a2a.
  name: theautonomy-ai A2a API
  slug: theautonomy-ai-a2a-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The Discover API from theautonomy-ai — 1 operation(s) for discover.
  name: theautonomy-ai Discover API
  slug: theautonomy-ai-discover-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The Discovery API from theautonomy-ai — 2 operation(s) for discovery.
  name: theautonomy-ai Discovery API
  slug: theautonomy-ai-discovery-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The Llms.txt API from theautonomy-ai — 1 operation(s) for llms.txt.
  name: theautonomy-ai Llms.txt API
  slug: theautonomy-ai-llms-txt-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The Mcp API from theautonomy-ai — 2 operation(s) for mcp.
  name: theautonomy-ai MCP API
  slug: theautonomy-ai-mcp-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The Openapi.json API from theautonomy-ai — 1 operation(s) for openapi.json.
  name: theautonomy-ai Openapi.json API
  slug: theautonomy-ai-openapi-json-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The Services API from theautonomy-ai — 2 operation(s) for services.
  name: theautonomy-ai Services API
  slug: theautonomy-ai-services-api
- baseURL: https://api.theautonomy.ai
  baseurl_source: declared
  description: The .well Known API from theautonomy-ai — 2 operation(s) for .well known.
  name: theautonomy-ai .well Known API
  slug: theautonomy-ai-well-known-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/theautonomy-ai/agentic-access/theautonomy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theautonomy-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/theautonomy-ai/rules/theautonomy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/theautonomy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/theautonomy-ai/errors/theautonomy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theautonomy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theautonomy-ai/conformance/theautonomy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theautonomy-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/theautonomy-ai/hosts/theautonomy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theautonomy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/theautonomy-ai/vendors/theautonomy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theautonomy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/theautonomy-ai/security/theautonomy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theautonomy-ai-domain-security.yml
created: '2026-11-26'
description: 'theautonomy-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-26'
name: theautonomy-ai
nav: Providers
network: true
overview: 'theautonomy-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2a API, Discover API, Discovery API, and 5 more. Tagged areas include Company.


  The theautonomy-ai catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: theautonomy-ai API Rules
  rule_count: 30
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 2
  slug: theautonomy-ai-rules
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: theautonomy-ai Domain Security
  slug: theautonomy-ai-domain-security
  summary_line: TLSv1.3
slug: theautonomy-ai
tags:
- Company
---
