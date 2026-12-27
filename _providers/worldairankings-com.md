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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: World AI Rankings Agentic Access
  operation_count: 2
  slug: worldairankings-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Daily ranking of open-source AI models and projects with usage metrics.
  name: World AI Rankings API
  slug: world-ai-rankings-api
- baseURL: https://api.worldairankings.com
  baseurl_source: declared
  description: The Badges API from World AI Rankings, for badges.
  name: World AI Rankings Badges API
  slug: worldairankings-com-badges-api
- baseURL: https://api.worldairankings.com
  baseurl_source: declared
  description: The Ranking API from World AI Rankings, for ranking.
  name: World AI Rankings Ranking API
  slug: worldairankings-com-ranking-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/worldairankings-com/agentic-access/worldairankings-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldairankings-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/worldairankings-com/rules/worldairankings-com-rules.yml
  title: ''
  type: Spectral
  url: rules/worldairankings-com-rules.yml
- group: design
  href: https://artifacts.apis.io/worldairankings-com/json-ld/worldairankings-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldairankings-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldairankings-com/vocabulary/worldairankings-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldairankings-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/worldairankings-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/worldairankings-com/data-model/worldairankings-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldairankings-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/worldairankings-com/conformance/worldairankings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldairankings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/worldairankings-com/llms/worldairankings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldairankings-com-llms.txt
- group: other
  href: https://artifacts.apis.io/worldairankings-com/hosts/worldairankings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldairankings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldairankings-com/vendors/worldairankings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worldairankings-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/worldairankings-com/security/worldairankings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldairankings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldairankings.com
- group: docs
  title: ''
  type: Documentation
  url: https://worldairankings.com/api-docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worldairankings.com/privacy/
created: '2026-12-06'
description: World AI Rankings provides a free public data API that delivers a daily ranking of over 2,100 open‑source AI models and projects. The ranking aggregates usage metrics from Hugging Face, GitHub, PyPI and npm, offering JSON data via /export.json and SVG badges via /badge/<slug>.svg. The service is openly accessible without authentication and encourages attribution when used.
image: https://worldairankings.com/og.png
jsonld:
- class_count: 2
  name: Worldairankings Com Context
  property_count: 27
  slug: worldairankings-com-context
layout: provider
modified: '2026-12-06'
name: World AI Rankings
nav: Providers
network: true
overview: 'World AI Rankings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Badges API, Ranking API, and 1 more. Tagged areas include Company, Artificial Intelligence, Rankings, Open Data, and Models.


  The World AI Rankings catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World AI Rankings'' developer surface includes documentation and 13 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: World AI Rankings API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: worldairankings-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 31.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 11.0
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: World AI Rankings Domain Security
  slug: worldairankings-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: getranking
  slug: worldairankings-com-getranking
  url: https://artifacts.apis.io/worldairankings-com/skills/worldairankings-com-getranking.md
slug: worldairankings-com
tags:
- Company
- Artificial Intelligence
- Rankings
- Open Data
- Models
website: https://worldairankings.com
---
