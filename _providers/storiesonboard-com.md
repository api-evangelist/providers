---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: StoriesOnBoard provides a platform for creating and managing storyboards. Documentation is available at the Help Center. No machine‑readable API contract was found.
  name: StoriesOnBoard API
  slug: storiesonboard-api
- description: StoriesOnBoard API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: StoriesOnBoard API
  slug: storiesonboard-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/storiesonboard-com/plans/storiesonboard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storiesonboard-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storiesonboard-com/rules/storiesonboard-com-rules.yml
  title: ''
  type: Spectral
  url: rules/storiesonboard-com-rules.yml
- group: design
  href: https://artifacts.apis.io/storiesonboard-com/json-ld/storiesonboard-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storiesonboard-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/storiesonboard-com/vocabulary/storiesonboard-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storiesonboard-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/storiesonboard-com/data-model/storiesonboard-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storiesonboard-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/storiesonboard-com/changelog/storiesonboard-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/storiesonboard-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/storiesonboard-com/conformance/storiesonboard-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storiesonboard-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storiesonboard-com/llms/storiesonboard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storiesonboard-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/storiesonboard-com/well-known/storiesonboard-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/storiesonboard-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/storiesonboard-com/well-known/storiesonboard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storiesonboard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/storiesonboard-com/hosts/storiesonboard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storiesonboard-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storiesonboard.com/terms-of-service.html
- group: operate
  title: ''
  type: StatusPage
  url: http://status.storiesonboard.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storiesonboard.com/privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://storiesonboard.com/pricing.html
- group: start
  title: ''
  type: Login
  url: https://app.storiesonboard.com/login
- group: company
  title: ''
  type: Blog
  url: https://storiesonboard.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.storiesonboard.com/en/articles/7181917-getting-started-with-storiesonboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.storiesonboard.com/
- group: auth
  href: https://artifacts.apis.io/storiesonboard-com/security/storiesonboard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storiesonboard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storiesonboard.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.storiesonboard.com/openapi.json
  - status: 404
    url: https://app.storiesonboard.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: StoriesOnBoard provides a visual, collaborative user story mapping platform for software product teams. It enables agile teams, product managers, and stakeholders to capture user journeys, personas, stories, decisions, and release context in a single map that can be queried by humans or AI agents. The tool also includes feedback management, roadmapping, and integration with common collaboration services.
image: https://framerusercontent.com/assets/2pMFtLxFMJBoG5VBbVTPcqCTPs.png
json_schemas:
- name: PostApiV1InsightsSubmissionsRequest
  property_count: 2
  slug: storiesonboard-com-post-api-v1-insights-submissions-request
- name: PostApiV1InsightsSubmissionsResponse
  property_count: 2
  slug: storiesonboard-com-post-api-v1-insights-submissions-response
jsonld:
- class_count: 2
  name: Storiesonboard Com Context
  property_count: 4
  slug: storiesonboard-com-context
layout: provider
modified: '2026-11-26'
name: StoriesOnBoard
nav: Providers
network: true
overview: 'StoriesOnBoard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Story Mapping, Product Management, Agile Tools, Collaboration, and Feedback Management.


  The StoriesOnBoard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StoriesOnBoard''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: StoriesOnBoard Plans Pricing
  plan_count: 6
  slug: storiesonboard-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: StoriesOnBoard API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: storiesonboard-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 37.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StoriesOnBoard Domain Security
  slug: storiesonboard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storiesonboard-com
tags:
- Story Mapping
- Product Management
- Agile Tools
- Collaboration
- Feedback Management
website: https://storiesonboard.com/
---
