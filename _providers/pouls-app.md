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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pouls Agentic Access
  operation_count: 1
  slug: pouls-app-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.pouls.app
  baseurl_source: declared
  description: The Polls.json API from Pouls — 1 operation(s) for polls.json.
  name: Pouls Polls.json API
  slug: pouls-app-polls-json-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/pouls-app/agentic-access/pouls-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pouls-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pouls-app/rules/pouls-app-rules.yml
  title: ''
  type: Spectral
  url: rules/pouls-app-rules.yml
- group: design
  href: https://artifacts.apis.io/pouls-app/json-ld/pouls-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pouls-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/pouls-app/vocabulary/pouls-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pouls-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pouls-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pouls-app/data-model/pouls-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pouls-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/pouls-app/errors/pouls-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pouls-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pouls-app/conformance/pouls-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pouls-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pouls-app/llms/pouls-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pouls-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/pouls-app/well-known/pouls-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pouls-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pouls-app/hosts/pouls-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pouls-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pouls-app/vendors/pouls-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pouls-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://pouls.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pouls.app/privacy
- group: auth
  href: https://artifacts.apis.io/pouls-app/security/pouls-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pouls-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pouls.app/
- group: docs
  title: ''
  type: Documentation
  url: https://pouls.app/api
- group: docs
  title: ''
  type: APIReference
  url: https://pouls.app/api/openapi.json
- group: agent
  title: ''
  type: llms
  url: https://pouls.app/llms.txt
created: '2026-11-21'
description: Pouls is a French polling platform that provides real‑time weighted averages of French presidential election polls. The site displays daily poll results for candidates such as Marine Le Pen and Jean‑Luc Mélenchon, including margins of error, trends, and duel comparisons. It serves an API at api.pouls.app offering JSON endpoints for poll data, and publishes documentation, an OpenAPI spec, and a llms.txt index.
image: https://pouls.app/og/v1/2026-11-21T20%3A00%3A37.766Z/classement.png
json_schemas:
- name: PollsContract
  property_count: 11
  slug: pouls-app-polls-contract
jsonld:
- class_count: 12
  name: Pouls App Context
  property_count: 47
  slug: pouls-app-context
layout: provider
modified: '2026-11-21'
name: Pouls
nav: Providers
network: true
overview: 'Pouls publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Polls.json API. Tagged areas include Company, Polling, French, Elections, and Data.


  The Pouls catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pouls'' developer surface includes support, documentation, API reference, and 16 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Pouls API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: pouls-app-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 34.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 40.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 22.7
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Pouls Domain Security
  slug: pouls-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-polls
  slug: pouls-app-get-polls
  url: https://artifacts.apis.io/pouls-app/skills/pouls-app-get-polls.md
slug: pouls-app
tags:
- Company
- Polling
- French
- Elections
- Data
website: https://pouls.app/
---
