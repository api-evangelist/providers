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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gas Québec Agentic Access
  operation_count: 6
  slug: gasquebec-ca-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.gasquebec.ca
  baseurl_source: declared
  description: The Cities API from Gas Québec — 2 operation(s) for cities.
  name: Gas Québec Cities API
  slug: gasquebec-ca-cities-api
- baseURL: https://www.gasquebec.ca
  baseurl_source: declared
  description: The Fair Price API from Gas Québec — 1 operation(s) for fair price.
  name: Gas Québec Fair Price API
  slug: gasquebec-ca-fair-price-api
- baseURL: https://www.gasquebec.ca
  baseurl_source: declared
  description: The Health API from Gas Québec — 1 operation(s) for health.
  name: Gas Québec Health API
  slug: gasquebec-ca-health-api
- baseURL: https://www.gasquebec.ca
  baseurl_source: declared
  description: The Search API from Gas Québec — 1 operation(s) for search.
  name: Gas Québec Search API
  slug: gasquebec-ca-search-api
- baseURL: https://www.gasquebec.ca
  baseurl_source: declared
  description: The Stations API from Gas Québec — 1 operation(s) for stations.
  name: Gas Québec Stations API
  slug: gasquebec-ca-stations-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/gasquebec-ca/capabilities/gasquebec-ca-capability-edges.yml
  title: Gas Québec Business Capability Map
  type: CapabilityMap
  url: capabilities/gasquebec-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gasquebec-ca/agentic-access/gasquebec-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gasquebec-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gasquebec-ca/rules/gasquebec-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/gasquebec-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/gasquebec-ca/json-ld/gasquebec-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gasquebec-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/gasquebec-ca/vocabulary/gasquebec-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gasquebec-ca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gasquebec-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gasquebec-ca/data-model/gasquebec-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gasquebec-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/gasquebec-ca/errors/gasquebec-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gasquebec-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gasquebec-ca/conformance/gasquebec-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gasquebec-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gasquebec-ca/llms/gasquebec-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gasquebec-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/gasquebec-ca/well-known/gasquebec-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gasquebec-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/gasquebec-ca/hosts/gasquebec-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gasquebec-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/gasquebec-ca/vendors/gasquebec-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gasquebec-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gasquebec.ca/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gasquebec.ca/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.gasquebec.ca/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.gasquebec.ca/llms.txt
- group: auth
  href: https://artifacts.apis.io/gasquebec-ca/security/gasquebec-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gasquebec-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gasquebec.ca/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gasquebec.ca/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.gasquebec.ca/.well-known/agent-skills/index.json
created: '2026-11-09'
description: 'gasquebec-ca is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.gasquebec.ca/og-image.jpg
json_schemas:
- name: Attribution
  property_count: 3
  slug: gasquebec-ca-attribution
- name: CityDirectory
  property_count: 4
  slug: gasquebec-ca-city-directory
- name: CityPrices
  property_count: 12
  slug: gasquebec-ca-city-prices
- name: NearbyStation
  property_count: 12
  slug: gasquebec-ca-nearby-station
- name: Source
  property_count: 0
  slug: gasquebec-ca-source
jsonld:
- class_count: 7
  name: Gasquebec Ca Context
  property_count: 32
  slug: gasquebec-ca-context
layout: provider
modified: '2026-11-09'
name: Gas Québec
nav: Providers
network: true
overview: 'Gas Québec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cities API, Fair Price API, Health API, and 2 more. Tagged areas include Company.


  The Gas Québec catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gas Québec''s developer surface includes documentation, API reference, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Gas Québec API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 1
  slug: gasquebec-ca-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 36.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.99
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 18.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gasquebec-ca/gasquebec-ca-2026-12-08T211427.png
security:
- kind: domain-security
  name: Gas Québec Domain Security
  slug: gasquebec-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-prices
  slug: gasquebec-ca-get-prices
  url: https://artifacts.apis.io/gasquebec-ca/skills/gasquebec-ca-get-prices.md
slug: gasquebec-ca
tags:
- Company
website: https://www.gasquebec.ca/
---
