---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: false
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
    operation_distinctiveness: na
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Rubrkit API provides endpoints for audits, artifact bundles, evaluations and jobs. Documentation at the API reference page.
  name: Rubrkit API
  slug: rubrkit-api
- description: 'Rubrkit API as documented publicly: 82 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Rubrkit API
  slug: rubrkit-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/rubrkit-com/plans/rubrkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rubrkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rubrkit-com/rules/rubrkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rubrkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rubrkit-com/json-ld/rubrkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rubrkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rubrkit-com/vocabulary/rubrkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rubrkit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rubrkit-com/data-model/rubrkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rubrkit-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/rubrkit-com/cli/rubrkit-com-cli.yml
  title: ''
  type: CLI
  url: cli/rubrkit-com-cli.yml
- group: design
  href: https://artifacts.apis.io/rubrkit-com/conformance/rubrkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rubrkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rubrkit-com/well-known/rubrkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rubrkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rubrkit-com/hosts/rubrkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rubrkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rubrkit-com/vendors/rubrkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rubrkit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rubrkit.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.rubrkit.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rubrkit.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.rubrkit.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.rubrkit.com/changelog
- group: auth
  href: https://artifacts.apis.io/rubrkit-com/security/rubrkit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rubrkit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rubrkit-com/security/rubrkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubrkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rubrkit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rubrkit.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rubrkit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.rubrkit.com/blog
- group: company
  title: ''
  type: About
  url: https://www.rubrkit.com/about
coverage:
  checked: '2026-11-24'
  detail: API reference page is a large HTML shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.rubrkit.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Rubrkit provides a platform that grades, rewrites, and tests AI instructions such as prompts, agent specifications, commands, and workflows. It evaluates them against a comprehensive 10‑dimension rubric covering clarity, safety, relevance, and performance, then offers improved rewrites. The service helps developers and AI practitioners ensure their prompts produce reliable, aligned outputs and meet best‑practice standards.
image: https://www.rubrkit.com/opengraph-image
json_schemas:
- name: GetApiV1ArtifactBundlesResponse
  property_count: 10
  slug: rubrkit-com-get-api-v1-artifact-bundles-response
- name: GetApiV1ArtifactBundles018F3E9D7A7273F49B7F7F0A97F71234Files3
  property_count: 7
  slug: rubrkit-com-get-api-v1-artifact-bundles018-f3-e9-d7-a7273-f49-b7-f7-f0-a97-f71234-files3
- name: GetApiV1ArtifactBundles018F3E9D7A7273F49B7F7F0A97F71234Files4
  property_count: 7
  slug: rubrkit-com-get-api-v1-artifact-bundles018-f3-e9-d7-a7273-f49-b7-f7-f0-a97-f71234-files4
- name: PostArtifactBundlesArtifactbundleidEvalsRequest
  property_count: 6
  slug: rubrkit-com-post-artifact-bundles-artifactbundleid-evals-request
- name: PostArtifactBundlesArtifactbundleidFilesFileidCompactRespons
  property_count: 7
  slug: rubrkit-com-post-artifact-bundles-artifactbundleid-files-fileid-compact-respons
- name: PostArtifactBundlesArtifactbundleidOutcomesRequest
  property_count: 6
  slug: rubrkit-com-post-artifact-bundles-artifactbundleid-outcomes-request
jsonld:
- class_count: 98
  name: Rubrkit Com Context
  property_count: 110
  slug: rubrkit-com-context
layout: provider
modified: '2026-11-24'
name: Rubrkit
nav: Providers
network: true
overview: 'Rubrkit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Prompt Engineering, Platform, Evaluation, and Rubrkit.


  The Rubrkit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rubrkit''s developer surface includes CLI, changelog, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Rubrkit Plans Pricing
  plan_count: 1
  slug: rubrkit-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Rubrkit API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: rubrkit-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 33.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rubrkit Domain Security
  slug: rubrkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rubrkit Vulnerability Disclosure
  slug: rubrkit-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: rubrkit-com
tags:
- Artificial Intelligence
- Prompt Engineering
- Platform
- Evaluation
- Rubrkit
website: https://www.rubrkit.com/
---
