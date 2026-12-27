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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyframer Inspector API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Keyframer Inspector API
  slug: keyframer-dev-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/keyframer-dev/plans/keyframer-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keyframer-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keyframer-dev/rules/keyframer-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/keyframer-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/keyframer-dev/json-ld/keyframer-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keyframer-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/keyframer-dev/vocabulary/keyframer-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keyframer-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keyframer-dev/data-model/keyframer-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keyframer-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/keyframer-dev/cli/keyframer-dev-cli.yml
  title: ''
  type: CLI
  url: cli/keyframer-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/keyframer-dev/changelog/keyframer-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keyframer-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/keyframer-dev/conformance/keyframer-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keyframer-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keyframer-dev/llms/keyframer-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyframer-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/keyframer-dev/well-known/keyframer-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keyframer-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/keyframer-dev/hosts/keyframer-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/keyframer-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/keyframer-dev/vendors/keyframer-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/keyframer-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keyframer.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keyframer.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://keyframer.dev/inspector/docs/reference/cli
- group: auth
  href: https://artifacts.apis.io/keyframer-dev/security/keyframer-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyframer-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keyframer.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://keyframer.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://keyframer.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://keyframer.dev/editor
- group: learn
  title: ''
  type: Recipes
  url: https://keyframer.dev/recipes
created: '2026-12-24'
description: Keyframer Inspector provides a visual animation editor for React Native applications, allowing designers and developers to create, preview, and export Reanimated v4 animations without writing code. The platform offers instant code generation, a library of animation recipes, and a live preview environment, streamlining UI animation workflows for mobile developers.
image: https://keyframer.dev/og-image.png
json_schemas:
- name: PostHooksKeyframerRequest
  property_count: 31
  slug: keyframer-dev-post-hooks-keyframer-request
jsonld:
- class_count: 1
  name: Keyframer Dev Context
  property_count: 31
  slug: keyframer-dev-context
layout: provider
modified: '2026-12-24'
name: Keyframer Inspector
nav: Providers
network: true
overview: 'Keyframer Inspector is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Animation, React Native, Visual Editor, and Code Generation.


  The Keyframer Inspector catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keyframer Inspector''s developer surface includes CLI, changelog, API reference, documentation, pricing, getting-started guide, and 15 more developer resources.'
plans:
- name: Keyframer Inspector Plans Pricing
  plan_count: 4
  slug: keyframer-dev-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Keyframer Inspector API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: keyframer-dev-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 20.7
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Keyframer Inspector Domain Security
  slug: keyframer-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keyframer-dev
tags:
- Company
- Animation
- React Native
- Visual Editor
- Code Generation
website: https://keyframer.dev/
---
