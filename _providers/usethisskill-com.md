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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Use This Skill API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Use This Skill API
  slug: usethisskill-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/usethisskill-com/plans/usethisskill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usethisskill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usethisskill-com/rules/usethisskill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usethisskill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usethisskill-com/json-ld/usethisskill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usethisskill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usethisskill-com/vocabulary/usethisskill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usethisskill-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usethisskill-com/data-model/usethisskill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usethisskill-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usethisskill-com/conformance/usethisskill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usethisskill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usethisskill-com/llms/usethisskill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usethisskill-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usethisskill-com/hosts/usethisskill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usethisskill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usethisskill-com/vendors/usethisskill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usethisskill-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://usethisskill.com/best/security
- group: docs
  title: ''
  type: Documentation
  url: https://usethisskill.com/guides
- group: auth
  href: https://artifacts.apis.io/usethisskill-com/security/usethisskill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usethisskill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usethisskill.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://usethisskill.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usethisskill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usethisskill.com/privacy
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation is HTML pages without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://usethisskill.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Use This Skill provides a platform that showcases and validates AI-powered development skills, such as Claude, Codex, and Cursor integrations. The site indexes thousands of community-contributed skills, offers proof comparisons, pricing, and detailed documentation for each skill. Users can browse categories, test skills, and see side‑by‑side results to assess performance and safety. The service aims to help developers discover, evaluate, and adopt AI tools efficiently across design, testing, automation, and more.
image: https://usethisskill.com/opengraph-image.png?95410388cba75cd7
json_schemas:
- name: GetApiCheckResponse
  property_count: 9
  slug: usethisskill-com-get-api-check-response
- name: PostApiV4FeedbackRequest
  property_count: 1
  slug: usethisskill-com-post-api-v4-feedback-request
jsonld:
- class_count: 2
  name: Usethisskill Com Context
  property_count: 10
  slug: usethisskill-com-context
layout: provider
modified: '2026-11-27'
name: Use This Skill
nav: Providers
network: true
overview: 'Use This Skill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Development, Skills, Platform, and Community.


  The Use This Skill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Use This Skill''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: Use This Skill Plans Pricing
  plan_count: 6
  slug: usethisskill-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Use This Skill API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: usethisskill-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 30.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 24.6
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 30.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Use This Skill Domain Security
  slug: usethisskill-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: usethisskill-com
tags:
- Artificial Intelligence
- Development
- Skills
- Platform
- Community
website: https://usethisskill.com/
---
