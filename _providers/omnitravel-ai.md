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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OmniTravel Agentic Access
  operation_count: 4
  slug: omnitravel-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://omnitravel.ai/tm-api/v1
  baseurl_source: declared
  description: How the directory is organised.
  name: OmniTravel Categories API
  slug: omnitravel-ai-categories-api
- baseURL: https://omnitravel.ai/tm-api/v1
  baseurl_source: declared
  description: Tools catalogued in the directory.
  name: OmniTravel Listings API
  slug: omnitravel-ai-listings-api
- baseURL: https://omnitravel.ai/tm-api/v1
  baseurl_source: declared
  description: The OmniTravel TravelMCP Directory API API from OmniTravel — 1 operation(s) for omnitravel travelmcp directory api.
  name: OmniTravel OmniTravel TravelMCP Directory API
  slug: omnitravel-ai-omnitravel-travelmcp-directory-api-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/omnitravel-ai/agentic-access/omnitravel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omnitravel-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/omnitravel-ai/rules/omnitravel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/omnitravel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/omnitravel-ai/json-ld/omnitravel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omnitravel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/omnitravel-ai/vocabulary/omnitravel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omnitravel-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/omnitravel-ai/data-model/omnitravel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omnitravel-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/omnitravel-ai/errors/omnitravel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omnitravel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omnitravel-ai/conformance/omnitravel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omnitravel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omnitravel-ai/llms/omnitravel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnitravel-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/omnitravel-ai/hosts/omnitravel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnitravel-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/omnitravel-ai/security/omnitravel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnitravel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omnitravel.ai/
created: '2026-11-19'
description: OmniTravel AI provides a marketplace for travel-focused MCP (Machine-Readable) servers, agent skills, and APIs that enable AI agents to access hotel, flight, and destination data. The platform aggregates tools from various travel providers, offering deduplication, ID mapping, and real-time booking assistance, while emphasizing data sovereignty and open integration for developers.
jsonld:
- class_count: 3
  name: Omnitravel Ai Context
  property_count: 22
  slug: omnitravel-ai-context
layout: provider
modified: '2026-11-19'
name: OmniTravel
nav: Providers
network: true
overview: 'OmniTravel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Categories API, Listings API, and OmniTravel TravelMCP Directory API. Tagged areas include Company, Travel, Artificial Intelligence, MCP, and Marketplace.


  The OmniTravel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OmniTravel API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: omnitravel-ai-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 23.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 54.4
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: OmniTravel Domain Security
  slug: omnitravel-ai-domain-security
  summary_line: TLSv1.3
slug: omnitravel-ai
tags:
- Company
- Travel
- Artificial Intelligence
- MCP
- Marketplace
- Travel Tech
website: https://omnitravel.ai/
---
