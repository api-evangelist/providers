---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API platform for SpringBrand AI Agent Builder, documented at the developer portal.
  name: SpringBrand API
  slug: springbrand-api
- description: 'SpringBrand API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SpringBrand API
  slug: springbrand-ai-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/springbrand-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/springbrand-ai/rate-limits/springbrand-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/springbrand-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/springbrand-ai/plans/springbrand-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/springbrand-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/springbrand-ai/rules/springbrand-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/springbrand-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/springbrand-ai/json-ld/springbrand-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/springbrand-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/springbrand-ai/vocabulary/springbrand-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/springbrand-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/springbrand-ai/data-model/springbrand-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/springbrand-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/springbrand-ai/changelog/springbrand-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/springbrand-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/springbrand-ai/conformance/springbrand-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/springbrand-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/springbrand-ai/llms/springbrand-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/springbrand-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/springbrand-ai/hosts/springbrand-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/springbrand-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/springbrand-ai/vendors/springbrand-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/springbrand-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://springbrand.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://springbrand.ai/solutions/support
- group: auth
  title: ''
  type: Security
  url: https://springbrand.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://springbrand.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://springbrand.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://springbrand.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://springbrand.ai/whats-new
- group: company
  title: ''
  type: Blog
  url: https://springbrand.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://springbrand.ai/developers/cli
- group: docs
  title: ''
  type: Documentation
  url: https://doc.springbrand.ai/
- group: auth
  href: https://artifacts.apis.io/springbrand-ai/security/springbrand-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springbrand-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://springbrand.ai/
coverage:
  checked: '2026-11-25'
  detail: Developer documentation is HTML only and provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://springbrand.ai/developers/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SpringBrand provides an AI Agent Builder platform that lets users describe tasks and automatically creates AI agents equipped with plugins and APIs to accomplish them. The service offers a marketplace of tools, supports real‑world integrations, and aims to streamline automation for businesses and developers.
json_schemas:
- name: PostV2ActorsCompassRequest
  property_count: 4
  slug: springbrand-ai-post-v2-actors-compass-request
jsonld:
- class_count: 1
  name: Springbrand Ai Context
  property_count: 4
  slug: springbrand-ai-context
layout: provider
modified: '2026-11-25'
name: SpringBrand
nav: Providers
network: true
overview: 'SpringBrand is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agent Builder, Automation, Platform, and Tools.


  The SpringBrand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpringBrand''s developer surface includes changelog, support, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: SpringBrand Plans Pricing
  plan_count: 2
  slug: springbrand-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: SpringBrand Rate Limits
  slug: springbrand-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: SpringBrand API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: springbrand-ai-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 37.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.2
    catalog_earned_first_party: 20.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 43.5
    discoverability: 60.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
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
- kind: domain-security
  name: SpringBrand Domain Security
  slug: springbrand-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: springbrand-ai
tags:
- Artificial Intelligence
- Agent Builder
- Automation
- Platform
- Tools
website: https://springbrand.ai/
---
