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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Veabird Agentic Access
  operation_count: 20
  slug: veabird-com-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://veabird.com/api/v1
  baseurl_source: declared
  description: The Beach API from Veabird — 10 operation(s) for beach.
  name: Veabird Beach API
  slug: veabird-com-beach-api
- baseURL: https://veabird.com/api/v1
  baseurl_source: declared
  description: The Host API from Veabird — 1 operation(s) for host.
  name: Veabird Host API
  slug: veabird-com-host-api
- baseURL: https://veabird.com/api/v1
  baseurl_source: declared
  description: The Ski API from Veabird — 3 operation(s) for ski.
  name: Veabird Ski API
  slug: veabird-com-ski-api
- baseURL: https://veabird.com/api/v1
  baseurl_source: declared
  description: The Trip API from Veabird — 3 operation(s) for trip.
  name: Veabird Trip API
  slug: veabird-com-trip-api
- baseURL: https://veabird.com/api/v1
  baseurl_source: declared
  description: The Weather API from Veabird — 3 operation(s) for weather.
  name: Veabird Weather API
  slug: veabird-com-weather-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/veabird-com/capabilities/veabird-com-capability-edges.yml
  title: Veabird Business Capability Map
  type: CapabilityMap
  url: capabilities/veabird-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/veabird-com/agentic-access/veabird-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veabird-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/veabird-com/rules/veabird-com-rules.yml
  title: ''
  type: Spectral
  url: rules/veabird-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/veabird-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veabird-com/conformance/veabird-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veabird-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veabird-com/llms/veabird-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veabird-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/veabird-com/mcp/veabird-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veabird-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/veabird-com/hosts/veabird-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veabird-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/veabird-com/vendors/veabird-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veabird-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veabird.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veabird.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://veabird.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://veabird.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/veabird-com/security/veabird-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veabird-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veabird.com/
created: '2026-11-28'
description: Veabird provides detailed snow forecasts for skiers and snowboarders, as well as Caribbean beach forecasts using a satellite-trained sargassum model. The service offers free, up-to‑a‑year‑out forecasts, helping users plan perfect days for winter sports or beach outings. It aggregates weather data and environmental models to deliver run‑by‑run predictions, aiming to enhance outdoor experiences worldwide.
image: https://veabird.com/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at veabird.com.
  name: Veabird MCP Server
  slug: veabird-com-mcp-yml
modified: '2026-11-28'
name: Veabird
nav: Providers
network: true
overview: 'Veabird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Beach API, Host API, Ski API, and 2 more. Tagged areas include Snow, Beach, Resorts, and Weather Data.


  The Veabird catalog on APIs.io includes 1 Spectral governance ruleset.


  Veabird''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Veabird API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: veabird-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 33.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 22.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Veabird Domain Security
  slug: veabird-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: forecast-skill
  slug: veabird-com-forecast-skill
  url: https://artifacts.apis.io/veabird-com/skills/veabird-com-forecast-skill.md
slug: veabird-com
tags:
- Snow
- Beach
- Resorts
- Weather Data
website: https://veabird.com/
---
