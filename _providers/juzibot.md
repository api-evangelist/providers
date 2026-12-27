---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 1
  name: JuziBot Agentic Access
  operation_count: 41
  slug: juzibot-agentic-access
  summary_line: 41 operations · 29 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://insight.juzibot.com
  baseurl_source: declared
  description: The 数据知识库 API from JuziBot, for 数据知识库.
  name: JuziBot 数据知识库 API
  slug: juzibot-default-api
- baseURL: https://insight.juzibot.com
  baseurl_source: declared
  description: The Insight Open API API from JuziBot, for insight open api.
  name: JuziBot Insight Open API
  slug: juzibot-insight-open-api-api
- baseURL: https://insight.juzibot.com
  baseurl_source: declared
  description: The Insight Open API/知识库/FAQ API from JuziBot, for insight open api/知识库/faq.
  name: JuziBot Insight Open API/知识库/FAQ API
  slug: juzibot-insight-open-api-faq-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/juzibot/agentic-access/juzibot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/juzibot-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/juzibot/rules/juzibot-rules.yml
  title: ''
  type: Spectral
  url: rules/juzibot-rules.yml
- group: design
  href: https://artifacts.apis.io/juzibot/json-ld/juzibot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/juzibot-context.jsonld
- group: design
  href: https://artifacts.apis.io/juzibot/vocabulary/juzibot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/juzibot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/juzibot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/juzibot/data-model/juzibot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/juzibot-data-model.yml
- group: design
  href: https://artifacts.apis.io/juzibot/conventions/juzibot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/juzibot-conventions.yml
- group: design
  href: https://artifacts.apis.io/juzibot/errors/juzibot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/juzibot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/juzibot/conformance/juzibot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juzibot-conformance.yml
- group: other
  href: https://artifacts.apis.io/juzibot/overlays/juzibot-insight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/juzibot-insight-overlay.yaml
- group: other
  href: https://artifacts.apis.io/juzibot/hosts/juzibot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juzibot-hosts.yml
- group: build
  href: https://artifacts.apis.io/juzibot/integrations/juzibot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/juzibot-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/juzibot/packages/juzibot-packages.yml
  title: ''
  type: SDKs
  url: packages/juzibot-packages.yml
- group: build
  href: https://artifacts.apis.io/juzibot/packages/juzibot-packages.yml
  title: ''
  type: Packages
  url: packages/juzibot-packages.yml
- group: auth
  href: https://artifacts.apis.io/juzibot/authentication/juzibot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juzibot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/juzibot/security/juzibot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juzibot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.juzibot.com/
- group: start
  title: ''
  type: SignUp
  url: https://az-bg.juzibot.com/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juzibot.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juzibot.com/privacy.html
created: '2026-12-17'
description: JuziBot (句子互动, legal entity 北京句子互动科技有限公司 / Beijing Juzi Hudong Technology Co., Ltd.; international operations by GroComm Inc., Sunnyvale, CA) is a Y Combinator-backed Chinese company that deploys AI employees for enterprises. Its products include Mio (an AI office assistant), a no-code agent builder, agent supervision and evaluation, a knowledge and memory layer, a unified workbench across instant-messaging channels such as WeCom, a CLI execution layer, and digital infrastructure. It also offers role-specific AI agents for sales, shopping guidance, customer service, government mediation, financial advisory, HR screening and GEO marketing, aimed at online education, consumer e-commerce, finance, government and internet companies.
image: https://juzibot.com/logo.png
json_schemas:
- name: InsertDataDto
  property_count: 3
  slug: juzibot-insert-data-dto
- name: InsertDataResponse
  property_count: 3
  slug: juzibot-insert-data-response
- name: SqlDbModel
  property_count: 10
  slug: juzibot-sql-db-model
- name: SqlTableDefinitionModel
  property_count: 10
  slug: juzibot-sql-table-definition-model
- name: TableSchemaResponse
  property_count: 8
  slug: juzibot-table-schema-response
- name: UpdateDataDto
  property_count: 4
  slug: juzibot-update-data-dto
jsonld:
- class_count: 15
  name: Juzibot Context
  property_count: 42
  slug: juzibot-context
layout: provider
modified: '2026-12-17'
name: JuziBot
nav: Providers
network: true
overview: 'JuziBot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: 数据知识库 API, Insight Open API, and Insight Open API/知识库/FAQ API. Tagged areas include Company, Artificial Intelligence, AI Agents, Conversational AI, and Customer Service.


  The JuziBot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JuziBot''s developer surface includes authentication, signup flow, and 18 more developer resources.'
plans:
- name: JuziBot Plans Pricing
  plan_count: 0
  slug: juzibot-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: JuziBot Rate Limits
  slug: juzibot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: JuziBot API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: juzibot-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 17.9
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -6.6
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: JuziBot Authentication
  slug: juzibot-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: JuziBot Domain Security
  slug: juzibot-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: juzibot-manage-data-knowledge-table
  slug: juzibot-manage-data-knowledge-table
  url: https://artifacts.apis.io/juzibot/skills/juzibot-manage-data-knowledge-table.md
slug: juzibot
tags:
- Company
- Artificial Intelligence
- AI Agents
- Conversational AI
- Customer Service
- Enterprise Software
- Instant Messaging
- China
website: https://www.juzibot.com/
---
