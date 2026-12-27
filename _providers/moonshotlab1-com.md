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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Moonshot Lab Agentic Access
  operation_count: 29
  slug: moonshotlab1-com-agentic-access
  summary_line: 29 operations · 8 acting
api_count: 1
apis:
- description: Synthetic vehicle inventory demo API.
  name: Moonshot Lab Demo API
  slug: moonshot-lab-demo-api
- baseURL: https://moonshotlab1.com
  baseurl_source: declared
  description: The dealers API from Moonshot Lab, for dealers.
  name: Moonshot Lab Dealers API
  slug: moonshotlab1-com-dealers-api
- baseURL: https://moonshotlab1.com
  baseurl_source: declared
  description: The Estimates API from Moonshot Lab, for estimates.
  name: Moonshot Lab Estimates API
  slug: moonshotlab1-com-estimates-api
- baseURL: https://moonshotlab1.com
  baseurl_source: declared
  description: The Inventory API from Moonshot Lab, for inventory.
  name: Moonshot Lab Inventory API
  slug: moonshotlab1-com-inventory-api
- baseURL: https://moonshotlab1.com
  baseurl_source: declared
  description: The Meta API from Moonshot Lab, for meta.
  name: Moonshot Lab Meta API
  slug: moonshotlab1-com-meta-api
- baseURL: https://moonshotlab1.com
  baseurl_source: declared
  description: The Rules API from Moonshot Lab, for rules.
  name: Moonshot Lab Rules API
  slug: moonshotlab1-com-rules-api
- baseURL: https://moonshotlab1.com
  baseurl_source: declared
  description: The saved searches API from Moonshot Lab, for saved searches.
  name: Moonshot Lab saved searches API
  slug: moonshotlab1-com-saved-searches-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/moonshotlab1-com/agentic-access/moonshotlab1-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moonshotlab1-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/moonshotlab1-com/rules/moonshotlab1-com-rules.yml
  title: ''
  type: Spectral
  url: rules/moonshotlab1-com-rules.yml
- group: design
  href: https://artifacts.apis.io/moonshotlab1-com/vocabulary/moonshotlab1-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moonshotlab1-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moonshotlab1-com/conformance/moonshotlab1-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moonshotlab1-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/moonshotlab1-com/well-known/moonshotlab1-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moonshotlab1-com-security.txt
- group: agent
  href: https://artifacts.apis.io/moonshotlab1-com/well-known/moonshotlab1-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moonshotlab1-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/moonshotlab1-com/hosts/moonshotlab1-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonshotlab1-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/moonshotlab1-com/security/moonshotlab1-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonshotlab1-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonshotlab1.com/
created: '2026-11-19'
description: Moonshot Lab provides a read‑only, agent‑only vehicle inventory index as a synthetic demo. It serves mock data for 863 fictional vehicles across 20 fictional dealers in eight US states. The API offers REST and MCP access for out‑the‑door price estimates, search, and saved‑search alerts, all without real offers or personal data. This demo is intended for AI agents to discover and use vehicle inventory data safely.
jsonld:
- class_count: 18
  name: Moonshotlab1 Com Context
  property_count: 113
  slug: moonshotlab1-com-context
layout: provider
modified: '2026-11-19'
name: Moonshot Lab
nav: Providers
network: true
overview: 'Moonshot Lab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Dealers API, Estimates API, Inventory API, and 4 more. Tagged areas include Vehicles, Demo, Artificial Intelligence, Synthetic, and Inventory.


  The Moonshot Lab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Moonshot Lab API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: moonshotlab1-com-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 0.0
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Moonshot Lab Domain Security
  slug: moonshotlab1-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: search-vehicles
  slug: moonshotlab1-com-search-vehicles
  url: https://artifacts.apis.io/moonshotlab1-com/skills/moonshotlab1-com-search-vehicles.md
slug: moonshotlab1-com
tags:
- Vehicles
- Demo
- Artificial Intelligence
- Synthetic
- Inventory
website: https://moonshotlab1.com/
---
