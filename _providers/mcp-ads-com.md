---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: mcp-ads-com Agentic Access
  operation_count: 11
  slug: mcp-ads-com-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://mcp-ads.com
  baseurl_source: declared
  description: The developer API from mcp-ads-com — 8 operation(s) for developer.
  name: mcp-ads-com Developer API
  slug: mcp-ads-com-developer-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/mcp-ads-com/agentic-access/mcp-ads-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcp-ads-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mcp-ads-com/plans/mcp-ads-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcp-ads-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcp-ads-com/rules/mcp-ads-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcp-ads-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcp-ads-com/json-ld/mcp-ads-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcp-ads-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcp-ads-com/vocabulary/mcp-ads-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcp-ads-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcp-ads-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcp-ads-com/data-model/mcp-ads-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcp-ads-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/mcp-ads-com/cli/mcp-ads-com-cli.yml
  title: ''
  type: CLI
  url: cli/mcp-ads-com-cli.yml
- group: design
  href: https://artifacts.apis.io/mcp-ads-com/errors/mcp-ads-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcp-ads-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcp-ads-com/conformance/mcp-ads-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-ads-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcp-ads-com/llms/mcp-ads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-ads-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcp-ads-com/well-known/mcp-ads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcp-ads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcp-ads-com/hosts/mcp-ads-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-ads-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp-ads.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp-ads.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp-ads.com/pricing
- group: start
  title: ''
  type: Login
  url: https://mcp-ads.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://mcp-ads.com/docs
- group: company
  title: ''
  type: Blog
  url: https://mcp-ads.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mcp-ads.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp-ads.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/mcp-ads-com/authentication/mcp-ads-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcp-ads-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mcp-ads-com/security/mcp-ads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-ads-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp-ads.com/
created: '2026-11-18'
description: 'mcp-ads-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://mcp-ads.com/static/og-image.png?v=2
jsonld:
- class_count: 4
  name: Mcp Ads Com Context
  property_count: 6
  slug: mcp-ads-com-context
layout: provider
modified: '2026-11-18'
name: mcp-ads-com
nav: Providers
network: true
overview: 'mcp-ads-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Developer API. Tagged areas include AI Assistant, Marketing Automation, and Cross-Platform Ads.


  The mcp-ads-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mcp-ads-com''s developer surface includes CLI, pricing, documentation, engineering blog, API reference, getting-started guide, authentication, and 17 more developer resources.'
plans:
- name: mcp-ads-com Plans Pricing
  plan_count: 4
  slug: mcp-ads-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: mcp-ads-com API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: mcp-ads-com-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.79
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 52.9
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcp-ads-com/mcp-ads-com-2026-12-08T230410.png
security:
- kind: authentication
  name: mcp-ads-com Authentication
  slug: mcp-ads-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: mcp-ads-com Domain Security
  slug: mcp-ads-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: mcp-ads-com-manage-profile
  slug: mcp-ads-com-manage-profile
  url: https://artifacts.apis.io/mcp-ads-com/skills/mcp-ads-com-manage-profile.md
slug: mcp-ads-com
tags:
- AI Assistant
- Marketing Automation
- Cross-Platform Ads
website: https://mcp-ads.com/
---
