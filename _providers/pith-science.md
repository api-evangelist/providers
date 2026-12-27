---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pith Agentic Access
  operation_count: 2
  slug: pith-science-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Pith machine review API providing paper reviews via JSON and HTML.
  name: Pith Machine Review API
  slug: pith-machine-review-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/pith-science/agentic-access/pith-science-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pith-science-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pith-science/rules/pith-science-rules.yml
  title: ''
  type: Spectral
  url: rules/pith-science-rules.yml
- group: design
  href: https://artifacts.apis.io/pith-science/json-ld/pith-science-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pith-science-context.jsonld
- group: design
  href: https://artifacts.apis.io/pith-science/vocabulary/pith-science-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pith-science-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pith-science/data-model/pith-science-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pith-science-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pith-science/authentication/pith-science-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pith-science-authentication.yml
- group: design
  href: https://artifacts.apis.io/pith-science/errors/pith-science-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pith-science-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pith-science/conformance/pith-science-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pith-science-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pith-science/llms/pith-science-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pith-science-llms.txt
- group: other
  href: https://artifacts.apis.io/pith-science/hosts/pith-science-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pith-science-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://pith.science/press
- group: start
  title: ''
  type: Login
  url: https://pith.science/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pith.science/developers
- group: auth
  href: https://artifacts.apis.io/pith-science/security/pith-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pith-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pith.science/
- group: docs
  title: ''
  type: Documentation
  url: https://pith.science/about
- group: docs
  title: ''
  type: APIReference
  url: https://pith.science/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pith.science/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pith.science/about/privacy
- group: operate
  title: ''
  type: Support
  url: https://pith.science/support
created: '2026-11-21'
description: Pith is a platform that provides machine-generated reviews of new research papers across multiple scientific fields. Using large language models, each paper is analyzed and a signed, versioned review is published publicly, with the ability for the community to challenge and discuss the findings. The service is a project of the Recognition Physics Research Institute, a Texas not‑for‑profit organization, and aims to make scientific literature more accessible and critically examined through AI.
image: https://pith.science/static/og-default.png?v=20260709-logo
jsonld:
- class_count: 1
  name: Pith Science Context
  property_count: 6
  slug: pith-science-context
layout: provider
modified: '2026-11-21'
name: Pith
nav: Providers
network: true
overview: 'Pith is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Science, Research, Reviews, and Open Source.


  The Pith catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pith''s developer surface includes authentication, documentation, API reference, support, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Pith API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: pith-science-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pith Authentication
  slug: pith-science-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Pith Domain Security
  slug: pith-science-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pith-science
tags:
- Artificial Intelligence
- Science
- Research
- Reviews
- Open Source
website: https://pith.science/
---
