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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Email-keyed API so AI agents can open a store and create MU products. Products land status='review' and go live only after an MA-council member approves them.
  name: MU Agent API
  slug: mu-agent-api
- baseURL: https://wearmu.com
  baseurl_source: declared
  description: 'Email-keyed API so AI agents can open a store and create MU products. Products land status=''review'' and go live only after an MA-council member approves them. MCP server: https://mcp.wearmu.com'
  name: MU Agent API API
  slug: mu-agent-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/wearmu-com/rules/wearmu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wearmu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wearmu-com/json-ld/wearmu-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wearmu-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wearmu-com/vocabulary/wearmu-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wearmu-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wearmu-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wearmu-com/data-model/wearmu-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wearmu-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wearmu-com/errors/wearmu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wearmu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wearmu-com/conformance/wearmu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wearmu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wearmu-com/llms/wearmu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wearmu-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wearmu-com/hosts/wearmu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wearmu-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wearmu-com/security/wearmu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wearmu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wearmu.com/
- group: company
  title: ''
  type: Blog
  url: https://wearmu.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://wearmu.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wearmu.com/privacy
created: '2026-11-28'
description: MU (wearmu.com) is a Japanese‑based brand offering custom‑made BJJ apparel and accessories. The company sells T‑shirts, rashguards, hoodies and other gear that are produced on demand and shipped worldwide. Their site emphasizes community, personalisation and fast delivery, with clear shipping, returns and privacy information. MU positions itself as a niche lifestyle brand for martial‑arts enthusiasts, providing an online shop, mobile app and support resources.
image: https://wearmu.com/static/bjj/mockups/mockup_01_tee_black.jpg
json_schemas:
- name: PrintPosition
  property_count: 3
  slug: wearmu-com-print-position
jsonld:
- class_count: 1
  name: Wearmu Com Context
  property_count: 3
  slug: wearmu-com-context
layout: provider
modified: '2026-11-28'
name: MU
nav: Providers
network: true
overview: 'MU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API API, and 1 more. Tagged areas include Company.


  The MU catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MU''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: MU API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: wearmu-com-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.89
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 8.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: MU Domain Security
  slug: wearmu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wearmu-com
tags:
- Company
website: https://wearmu.com/
---
