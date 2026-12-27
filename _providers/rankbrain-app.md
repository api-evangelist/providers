---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RankBrain AI API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: RankBrain AI API
  slug: rankbrain-app-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/rankbrain-app/plans/rankbrain-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankbrain-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rankbrain-app/rules/rankbrain-app-rules.yml
  title: ''
  type: Spectral
  url: rules/rankbrain-app-rules.yml
- group: design
  href: https://artifacts.apis.io/rankbrain-app/json-ld/rankbrain-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rankbrain-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/rankbrain-app/vocabulary/rankbrain-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rankbrain-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rankbrain-app/data-model/rankbrain-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rankbrain-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rankbrain-app/changelog/rankbrain-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rankbrain-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rankbrain-app/authentication/rankbrain-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rankbrain-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/rankbrain-app/conformance/rankbrain-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankbrain-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankbrain-app/llms/rankbrain-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankbrain-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankbrain-app/well-known/rankbrain-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankbrain-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankbrain-app/hosts/rankbrain-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankbrain-app-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://rankbrain.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://rankbrain.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://rankbrain.app/blog/seo-mcp-setup
- group: auth
  href: https://artifacts.apis.io/rankbrain-app/security/rankbrain-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankbrain-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankbrain.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankbrain.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankbrain.app/terms
- group: company
  title: ''
  type: Blog
  url: https://rankbrain.app/blog
coverage:
  checked: '2026-11-22'
  detail: The provider's website offers human‑readable documentation but publishes no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://rankbrain.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RankBrain AI, developed by Maitreya Labs, offers an AI‑powered SEO optimization platform that analyzes websites to identify and fix issues preventing Google, ChatGPT, Claude, and other AI assistants from correctly understanding page content. The service provides automated recommendations for titles, descriptions, schema markup, and link text, applying approved changes directly to the site. It aims to improve search visibility and AI‑driven traffic for online businesses, offering a free trial and subscription plans.
image: https://rankbrain.app/proof/gsc/client-site-b.png
json_schemas:
- name: GetApiV1WebsiteRankResponse
  property_count: 4
  slug: rankbrain-app-get-api-v1-website-rank-response
jsonld:
- class_count: 1
  name: Rankbrain App Context
  property_count: 4
  slug: rankbrain-app-context
layout: provider
modified: '2026-11-22'
name: RankBrain AI
nav: Providers
network: true
overview: 'RankBrain AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Software-as-a-Service, and Automation.


  The RankBrain AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RankBrain AI''s developer surface includes changelog, authentication, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: RankBrain AI Plans Pricing
  plan_count: 1
  slug: rankbrain-app-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: RankBrain AI API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: rankbrain-app-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RankBrain AI Authentication
  slug: rankbrain-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RankBrain AI Domain Security
  slug: rankbrain-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rankbrain-app
tags:
- SEO
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Automation
website: https://rankbrain.app/
---
