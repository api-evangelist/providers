---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Limzo Agentic Access
  operation_count: 4
  slug: limzo-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://limzo.com
  baseurl_source: declared
  description: The Public API from Limzo — 3 operation(s) for public.
  name: Limzo Public API
  slug: limzo-com-public-api
- baseURL: https://limzo.com
  baseurl_source: declared
  description: The S API from Limzo — 1 operation(s) for s.
  name: Limzo S API
  slug: limzo-com-s-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/limzo-com/agentic-access/limzo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limzo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/limzo-com/plans/limzo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limzo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/limzo-com/rules/limzo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/limzo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/limzo-com/json-ld/limzo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/limzo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/limzo-com/vocabulary/limzo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/limzo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/limzo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/limzo-com/data-model/limzo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limzo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/limzo-com/errors/limzo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limzo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limzo-com/conformance/limzo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limzo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limzo-com/llms/limzo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limzo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/limzo-com/hosts/limzo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limzo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/limzo-com/vendors/limzo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limzo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limzo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://limzo.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limzo.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://limzo.com/docs/
- group: auth
  href: https://artifacts.apis.io/limzo-com/security/limzo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limzo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limzo.com/
created: '2026-11-17'
description: Limzo offers a Telegram bot that provides group analytics, anti‑spam protection, newcomer captcha, moderation tools, and chat games. It supplies a Mini App admin panel for switches and lists, a public group profile page, and a directory listing for groups that choose to be discoverable. The service is free forever with optional paid plans for additional features.
image: https://limzo.com/assets/img/limzo.png
json_schemas:
- name: GlobalStats
  property_count: 5
  slug: limzo-com-global-stats
- name: GroupDirectory
  property_count: 7
  slug: limzo-com-group-directory
- name: PublicGroupStats
  property_count: 8
  slug: limzo-com-public-group-stats
jsonld:
- class_count: 4
  name: Limzo Com Context
  property_count: 13
  slug: limzo-com-context
layout: provider
modified: '2026-11-17'
name: Limzo
nav: Providers
network: true
overview: 'Limzo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Public API and S API. Tagged areas include Telegram, Bot, Anti-Spam, and Group Analytics.


  The Limzo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Limzo''s developer surface includes support, API reference, and 16 more developer resources.'
plans:
- name: Limzo Plans Pricing
  plan_count: 3
  slug: limzo-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Limzo API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: limzo-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 36.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 13.4
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/limzo-com/limzo-com-2026-12-08T224740.png
security:
- kind: domain-security
  name: Limzo Domain Security
  slug: limzo-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-group-stats
  slug: limzo-com-get-group-stats-skill
  url: https://artifacts.apis.io/limzo-com/skills/limzo-com-get-group-stats-skill.md
slug: limzo-com
tags:
- Telegram
- Bot
- Anti-Spam
- Group Analytics
website: https://limzo.com/
---
