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
    agent_card: conformant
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gold & Silver Company Agentic Access
  operation_count: 3
  slug: goldandsilvercompany-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://ask.goldandsilvercompany.com
  baseurl_source: declared
  description: État du service
  name: Gold & Silver Company Etat API
  slug: goldandsilvercompany-com-etat-api
- baseURL: https://ask.goldandsilvercompany.com
  baseurl_source: declared
  description: Questions en langage naturel sur Gold & Silver Company
  name: Gold & Silver Company Questions API
  slug: goldandsilvercompany-com-questions-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/goldandsilvercompany-com/agentic-access/goldandsilvercompany-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goldandsilvercompany-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/goldandsilvercompany-com/rules/goldandsilvercompany-com-rules.yml
  title: ''
  type: Spectral
  url: rules/goldandsilvercompany-com-rules.yml
- group: design
  href: https://artifacts.apis.io/goldandsilvercompany-com/json-ld/goldandsilvercompany-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goldandsilvercompany-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/goldandsilvercompany-com/vocabulary/goldandsilvercompany-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goldandsilvercompany-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/goldandsilvercompany-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goldandsilvercompany-com/data-model/goldandsilvercompany-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goldandsilvercompany-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/goldandsilvercompany-com/errors/goldandsilvercompany-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goldandsilvercompany-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goldandsilvercompany-com/conformance/goldandsilvercompany-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goldandsilvercompany-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goldandsilvercompany-com/llms/goldandsilvercompany-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goldandsilvercompany-com-llms.txt
- group: other
  href: https://artifacts.apis.io/goldandsilvercompany-com/a2a/goldandsilvercompany-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/goldandsilvercompany-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/goldandsilvercompany-com/hosts/goldandsilvercompany-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goldandsilvercompany-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goldandsilvercompany-com/vendors/goldandsilvercompany-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goldandsilvercompany-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://goldandsilvercompany.com/blog/
- group: auth
  href: https://artifacts.apis.io/goldandsilvercompany-com/security/goldandsilvercompany-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldandsilvercompany-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goldandsilvercompany.com/
created: '2026-11-10'
description: Gold & Silver Company specializes in the purchase, sale, and appraisal of gold and silver in Belgium. They provide daily gold price updates, expert evaluations, and direct access to a refinery in Dottignies. The company emphasizes transparent transactions, secure handling of precious metals, and personalized service for both private and institutional clients. Their online platform offers real-time pricing, detailed product information, and contact options for inquiries and transactions.
image: https://goldandsilvercompany.com/img/og-logo.png
json_schemas:
- name: Sante
  property_count: 1
  slug: goldandsilvercompany-com-sante
jsonld:
- class_count: 8
  name: Goldandsilvercompany Com Context
  property_count: 17
  slug: goldandsilvercompany-com-context
layout: provider
modified: '2026-11-10'
name: Gold & Silver Company
nav: Providers
network: true
overview: 'Gold & Silver Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Etat API and Questions API. Tagged areas include Company, Gold, Silver, Precious Metals, and Belgium.


  The Gold & Silver Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gold & Silver Company''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Gold & Silver Company API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: goldandsilvercompany-com-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 4.1
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goldandsilvercompany-com/goldandsilvercompany-com-2026-12-08T212749.png
security:
- kind: domain-security
  name: Gold & Silver Company Domain Security
  slug: goldandsilvercompany-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: goldandsilvercompany-com-ask-question
  slug: goldandsilvercompany-com-ask-question
  url: https://artifacts.apis.io/goldandsilvercompany-com/skills/goldandsilvercompany-com-ask-question.md
slug: goldandsilvercompany-com
tags:
- Company
- Gold
- Silver
- Precious Metals
- Belgium
- Finance
website: https://goldandsilvercompany.com/
---
