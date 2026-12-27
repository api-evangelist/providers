---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: quarter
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Finova Capital Ltd API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Finova Capital Ltd API
  slug: finova-capital-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/finova-capital/rules/finova-capital-rules.yml
  title: ''
  type: Spectral
  url: rules/finova-capital-rules.yml
- group: design
  href: https://artifacts.apis.io/finova-capital/json-ld/finova-capital-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finova-capital-context.jsonld
- group: design
  href: https://artifacts.apis.io/finova-capital/vocabulary/finova-capital-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finova-capital-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finova-capital/data-model/finova-capital-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finova-capital-data-model.yml
- group: build
  href: https://artifacts.apis.io/finova-capital/cli/finova-capital-cli.yml
  title: ''
  type: CLI
  url: cli/finova-capital-cli.yml
- group: design
  href: https://artifacts.apis.io/finova-capital/conformance/finova-capital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finova-capital-conformance.yml
- group: other
  href: https://artifacts.apis.io/finova-capital/hosts/finova-capital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finova-capital-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.home.google.com/matter/checklist
- group: docs
  title: ''
  type: Documentation
  url: https://docs.google.com/
- group: auth
  href: https://artifacts.apis.io/finova-capital/security/finova-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finova-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finovacapital.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
coverage:
  checked: '2026-12-02'
  detail: Finova Capital Ltd does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://finovacapital.org
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Finova Capital Ltd provides strategic financial solutions, including capital raising, advisory, and investment services for private market participants. The firm focuses on innovative financing structures, market analysis, and tailored client support, aiming to facilitate growth and liquidity for emerging companies and investors.
image: https://img1.wsimg.com/isteam/getty/1455167762
json_schemas:
- name: GetUserinfoResponse
  property_count: 6
  slug: finova-capital-get-userinfo-response
- name: PostFulfillmentResponse
  property_count: 9
  slug: finova-capital-post-fulfillment-response
- name: PostTokenResponse
  property_count: 1
  slug: finova-capital-post-token-response
- name: PostV1BetaModelsGemini35FlashGeneratecontentRequest
  property_count: 1
  slug: finova-capital-post-v1-beta-models-gemini35-flash-generatecontent-request
jsonld:
- class_count: 4
  name: Finova Capital Context
  property_count: 16
  slug: finova-capital-context
layout: provider
modified: '2026-12-01'
name: Finova Capital Ltd
nav: Providers
network: true
overview: 'Finova Capital Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Capital, Advisory, and Private-Market.


  The Finova Capital Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finova Capital Ltd''s developer surface includes CLI, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Finova Capital Ltd API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: finova-capital-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 23.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finova Capital Ltd Domain Security
  slug: finova-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finova-capital
tags:
- Company
- Finance
- Capital
- Advisory
- Private-Market
website: https://finovacapital.org/
---
