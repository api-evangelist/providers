---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Zvonok Agentic Access
  operation_count: 67
  slug: zvonok-agentic-access
  summary_line: 67 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zvonok.com
  baseurl_source: declared
  description: The Абонентские номера API from Zvonok — 50 operation(s) for абонентские номера.
  name: Zvonok Абонентские номера API
  slug: zvonok-default-api
- baseURL: https://api.zvonok.com
  baseurl_source: declared
  description: SIP-линии для бесплатной переадресации вызовов из кампании.
  name: Zvonok SIP Линии API
  slug: zvonok-sip-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/zvonok/capabilities/zvonok-capability-edges.yml
  title: Zvonok Business Capability Map
  type: CapabilityMap
  url: capabilities/zvonok-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zvonok/vendors/zvonok-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zvonok-vendors.yml
- group: agent
  href: https://artifacts.apis.io/zvonok/agentic-access/zvonok-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zvonok-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zvonok/rules/zvonok-rules.yml
  title: ''
  type: Spectral
  url: rules/zvonok-rules.yml
- group: design
  href: https://artifacts.apis.io/zvonok/json-ld/zvonok-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zvonok-context.jsonld
- group: design
  href: https://artifacts.apis.io/zvonok/vocabulary/zvonok-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zvonok-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zvonok/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zvonok/data-model/zvonok-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zvonok-data-model.yml
- group: design
  href: https://artifacts.apis.io/zvonok/errors/zvonok-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zvonok-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zvonok/conformance/zvonok-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zvonok-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zvonok/llms/zvonok-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zvonok-llms.txt
- group: other
  href: https://artifacts.apis.io/zvonok/hosts/zvonok-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zvonok-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://zvonok.com/manager/users/new_auth/login/?country=ru
- group: company
  title: ''
  type: Blog
  url: https://zvonok.com/ru-ru/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.zvonok.com/
- group: auth
  href: https://artifacts.apis.io/zvonok/authentication/zvonok-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zvonok-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zvonok/security/zvonok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zvonok-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zvonok.com/
created: '2026-11-16'
description: Zvonok provides an automated calling service platform, offering AI‑driven outbound calls, inbound call handling, number verification, and API‑based integration for businesses. Their solutions target marketing, sales, support, and various industry use‑cases, delivering high call‑connect rates and flexible pricing from as low as 3 RUB per minute. The service includes customizable call scripts, voice technologies, and a developer API for programmatic call management.
json_schemas:
- name: CampaignAiCreate
  property_count: 29
  slug: zvonok-campaign-ai-create
- name: CampaignAiRead
  property_count: 39
  slug: zvonok-campaign-ai-read
- name: CampaignAiUpdate
  property_count: 28
  slug: zvonok-campaign-ai-update
- name: CampaignModernCreateSchema
  property_count: 33
  slug: zvonok-campaign-modern-create-schema
- name: CampaignModernReadSchema
  property_count: 43
  slug: zvonok-campaign-modern-read-schema
- name: CampaignModernUpdateSchema
  property_count: 32
  slug: zvonok-campaign-modern-update-schema
jsonld:
- class_count: 120
  name: Zvonok Context
  property_count: 234
  slug: zvonok-context
layout: provider
modified: '2026-11-16'
name: Zvonok
nav: Providers
network: true
overview: 'Zvonok publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Абонентские номера API and SIP Линии API. Tagged areas include Company, Telephony, Automation, Artificial Intelligence, and Marketing.


  The Zvonok catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zvonok''s developer surface includes engineering blog, documentation, authentication, and 15 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Zvonok API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 8
  slug: zvonok-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zvonok Authentication
  slug: zvonok-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zvonok Domain Security
  slug: zvonok-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: zvonok-copy-and-start-campaign
  slug: zvonok-copy-and-start-campaign
  url: https://artifacts.apis.io/zvonok/skills/zvonok-copy-and-start-campaign.md
slug: zvonok
tags:
- Company
- Telephony
- Automation
- Artificial Intelligence
- Marketing
- Sales
website: https://zvonok.com/
---
