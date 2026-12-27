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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Citevana API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Citevana API
  slug: citevana-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/citevana-com/plans/citevana-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citevana-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citevana-com/rules/citevana-com-rules.yml
  title: ''
  type: Spectral
  url: rules/citevana-com-rules.yml
- group: design
  href: https://artifacts.apis.io/citevana-com/json-ld/citevana-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citevana-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/citevana-com/vocabulary/citevana-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citevana-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/citevana-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/citevana-com/data-model/citevana-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citevana-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/citevana-com/conformance/citevana-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citevana-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citevana-com/llms/citevana-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citevana-com-llms.txt
- group: other
  href: https://artifacts.apis.io/citevana-com/hosts/citevana-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citevana-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citevana.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://citevana.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citevana.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://citevana.com/developers
- group: auth
  href: https://artifacts.apis.io/citevana-com/security/citevana-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citevana-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citevana.com/
- group: company
  title: ''
  type: Blog
  url: https://citevana.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://citevana.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://citevana.com/about
- group: other
  title: ''
  type: SignIn
  url: https://citevana.com/login
- group: commercial
  href: https://artifacts.apis.io/citevana-com/terms/citevana-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citevana-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citevana-com/privacy/citevana-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citevana-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citevana-com/eligibility/citevana-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citevana-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citevana-com/ai-preferences/citevana-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citevana-com-ai-preferences.yml
created: '2026-11-03'
description: Citevana provides a free AI-powered search visibility and SEO platform that audits websites, identifies AI citation blocks, and offers fixes. It offers tools like AI crawler checker, llms.txt generator, page audit, and AI visibility check, all without agency services. The platform aims to improve AI citation of sites and enhance discoverability.
json_schemas:
- name: GetApiV1ToolsAiCrawlersResponse
  property_count: 2
  slug: citevana-com-get-api-v1-tools-ai-crawlers-response
- name: GetSitesResponse
  property_count: 2
  slug: citevana-com-get-sites-response
- name: GetSitesSiteidAuditsLatestResponse
  property_count: 2
  slug: citevana-com-get-sites-siteid-audits-latest-response
- name: PostToolsAiCrawlersResponse
  property_count: 2
  slug: citevana-com-post-tools-ai-crawlers-response
- name: PostToolsLlmsTxtResponse
  property_count: 2
  slug: citevana-com-post-tools-llms-txt-response
- name: PostToolsPageAuditResponse
  property_count: 2
  slug: citevana-com-post-tools-page-audit-response
jsonld:
- class_count: 10
  name: Citevana Com Context
  property_count: 5
  slug: citevana-com-context
layout: provider
modified: '2026-11-03'
name: Citevana
nav: Providers
network: true
overview: 'Citevana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, SEO, and Search Visibility.


  The Citevana catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Citevana''s developer surface includes API reference, engineering blog, pricing, documentation, and 19 more developer resources.'
plans:
- name: Citevana Plans Pricing
  plan_count: 5
  slug: citevana-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Citevana API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: citevana-com-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.45
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 24.9
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Citevana Domain Security
  slug: citevana-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-sites
  slug: citevana-com-list-sites
  url: https://artifacts.apis.io/citevana-com/skills/citevana-com-list-sites.md
slug: citevana-com
tags:
- Company
- Artificial Intelligence
- SEO
- Search Visibility
website: https://citevana.com/
---
