---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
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
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: RuSender Agentic Access
  operation_count: 100
  slug: rusender-ru-agentic-access
  summary_line: 100 operations · 53 acting
api_count: 1
apis:
- baseURL: https://api.rusender.ru/api
  baseurl_source: declared
  description: The Аккаунт API from RuSender — 69 operation(s) for аккаунт.
  name: RuSender Аккаунт API
  slug: rusender-ru-default-api
artifact_total: 15
asyncapis:
- description: ''
  name: Rusender Ru Webhooks
  slug: rusender-ru-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rusender-ru/agentic-access/rusender-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rusender-ru-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rusender-ru/plans/rusender-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rusender-ru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/rules/rusender-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/rusender-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/json-ld/rusender-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rusender-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/rusender-ru/vocabulary/rusender-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rusender-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rusender-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/asyncapi/rusender-ru-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rusender-ru-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/data-model/rusender-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rusender-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/conventions/rusender-ru-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rusender-ru-conventions.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/conventions/rusender-ru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rusender-ru-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rusender-ru/authentication/rusender-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rusender-ru-authentication.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/errors/rusender-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rusender-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rusender-ru/conformance/rusender-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rusender-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rusender-ru/llms/rusender-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rusender-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/rusender-ru/hosts/rusender-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rusender-ru-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rusender.ru/
- group: start
  title: ''
  type: GettingStarted
  url: https://rusender.ru/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://rusender.ru/docs/intro/
- group: auth
  href: https://artifacts.apis.io/rusender-ru/security/rusender-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rusender-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rusender.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://rusender.ru/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://rusender.ru/pricing/
- group: company
  title: ''
  type: Blog
  url: https://rusender.ru/blog/
- group: operate
  title: ''
  type: Support
  url: https://rusender.ru/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rusender.ru/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rusender.ru/legal/agreement/
created: '2026-11-24'
description: RuSender is a Russian email marketing and mailing service offering a full suite of tools including email builders, subscription forms, A/B testing, email sequences, API and SMTP integration, email validation, analytics, and marketing automation. It targets businesses in Russia, stores all user data on servers within the Russian Federation, and provides a free tier for up to 500 subscribers. The platform emphasizes data security, compliance with Russian regulations, and supports integrations via REST API and webhooks.
image: https://rusender.ru/wp-content/themes/honey/assets/img/meta-image/meta-image-main.jpg?version=main-025-01-14
json_schemas:
- name: CampaignDetailsDto
  property_count: 28
  slug: rusender-ru-campaign-details-dto
- name: CampaignDto
  property_count: 24
  slug: rusender-ru-campaign-dto
- name: ContactUpsertResultDto
  property_count: 13
  slug: rusender-ru-contact-upsert-result-dto
- name: CreateCampaignDataDto
  property_count: 12
  slug: rusender-ru-create-campaign-data-dto
- name: SendEmailDataDto
  property_count: 15
  slug: rusender-ru-send-email-data-dto
- name: UpdateCampaignDataDto
  property_count: 12
  slug: rusender-ru-update-campaign-data-dto
jsonld:
- class_count: 120
  name: Rusender Ru Context
  property_count: 183
  slug: rusender-ru-context
layout: provider
modified: '2026-11-24'
name: RuSender
nav: Providers
network: true
overview: 'RuSender publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Аккаунт API. Tagged areas include Email Marketing, Russian, Software-as-a-Service, and Marketing Automation.


  The RuSender catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RuSender''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: RuSender Plans Pricing
  plan_count: 5
  slug: rusender-ru-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: RuSender API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: rusender-ru-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: RuSender Authentication
  slug: rusender-ru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RuSender Domain Security
  slug: rusender-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-public-lists
  slug: rusender-ru-get-public-lists
  url: https://artifacts.apis.io/rusender-ru/skills/rusender-ru-get-public-lists.md
slug: rusender-ru
tags:
- Email Marketing
- Russian
- Software-as-a-Service
- Marketing Automation
website: https://rusender.ru/
---
