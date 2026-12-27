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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spectacular Atlas Agentic Access
  operation_count: 3
  slug: spectacularatlas-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://spectacularatlas.com
  baseurl_source: declared
  description: The Events API from Spectacular Atlas — 2 operation(s) for events.
  name: Spectacular Atlas Events API
  slug: spectacularatlas-com-events-api
- baseURL: https://spectacularatlas.com
  baseurl_source: declared
  description: The Meta API from Spectacular Atlas — 1 operation(s) for meta.
  name: Spectacular Atlas Meta API
  slug: spectacularatlas-com-meta-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/spectacularatlas-com/agentic-access/spectacularatlas-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spectacularatlas-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spectacularatlas-com/rules/spectacularatlas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spectacularatlas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spectacularatlas-com/json-ld/spectacularatlas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spectacularatlas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spectacularatlas-com/vocabulary/spectacularatlas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spectacularatlas-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spectacularatlas-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spectacularatlas-com/data-model/spectacularatlas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spectacularatlas-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spectacularatlas-com/errors/spectacularatlas-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spectacularatlas-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spectacularatlas-com/conformance/spectacularatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spectacularatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spectacularatlas-com/llms/spectacularatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spectacularatlas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/spectacularatlas-com/hosts/spectacularatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spectacularatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spectacularatlas-com/vendors/spectacularatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spectacularatlas-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spectacularatlas-com/security/spectacularatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectacularatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spectacularatlas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://spectacularatlas.com/about/
- group: docs
  title: ''
  type: APIReference
  url: https://spectacularatlas.com/api/openapi.json
- group: other
  title: ''
  type: Data
  url: https://spectacularatlas.com/data/events.json
- group: other
  title: ''
  type: DataCSV
  url: https://spectacularatlas.com/data/events.csv
- group: other
  title: ''
  type: Calendar
  url: https://spectacularatlas.com/calendar.ics
- group: agent
  title: ''
  type: LLMS
  url: https://spectacularatlas.com/llms.txt
created: '2026-11-25'
description: Spectacular Atlas is a travel guide that curates the world’s most spectacular events, including light, lantern, ice and snow festivals, drone shows, projection mapping, immersive art, giant parades, carnivals, fire festivals, and quirky spectacles such as camel races and food fights. The site aggregates events from organizers’ official websites, verifies dates, and updates listings every three months to ensure travelers have accurate, up‑to‑date information for planning trips to these unique experiences.
image: https://spectacularatlas.com/og-image.png
json_schemas:
- name: SearchResult
  property_count: 8
  slug: spectacularatlas-com-search-result
jsonld:
- class_count: 2
  name: Spectacularatlas Com Context
  property_count: 38
  slug: spectacularatlas-com-context
layout: provider
modified: '2026-11-25'
name: Spectacular Atlas
nav: Providers
network: true
overview: 'Spectacular Atlas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Events API and Meta API. Tagged areas include Company, Travel, Event, Light Festivals, and Cultural Guides.


  The Spectacular Atlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spectacular Atlas'' developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Spectacular Atlas API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: spectacularatlas-com-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 22.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Spectacular Atlas Domain Security
  slug: spectacularatlas-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: search-events
  slug: spectacularatlas-com-search-events
  url: https://artifacts.apis.io/spectacularatlas-com/skills/spectacularatlas-com-search-events.md
slug: spectacularatlas-com
tags:
- Company
- Travel
- Event
- Light Festivals
- Cultural Guides
website: https://spectacularatlas.com/
---
