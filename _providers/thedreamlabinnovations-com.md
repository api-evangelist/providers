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
    cli: three_quarters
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RBAi platform API providing semantic search, AI‑assisted analysis, and educational resources for biomedical literature.
  name: RBAi API
  slug: rbai-api
- baseURL: https://rbai.thedreamlabinnovations.com
  baseurl_source: declared
  description: The Dream Lab Innovations API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: The Dream Lab Innovations API
  slug: thedreamlabinnovations-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/thedreamlabinnovations-com/plans/thedreamlabinnovations-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thedreamlabinnovations-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thedreamlabinnovations-com/rules/thedreamlabinnovations-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thedreamlabinnovations-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thedreamlabinnovations-com/json-ld/thedreamlabinnovations-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thedreamlabinnovations-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thedreamlabinnovations-com/vocabulary/thedreamlabinnovations-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thedreamlabinnovations-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thedreamlabinnovations-com/data-model/thedreamlabinnovations-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thedreamlabinnovations-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/thedreamlabinnovations-com/cli/thedreamlabinnovations-com-cli.yml
  title: ''
  type: CLI
  url: cli/thedreamlabinnovations-com-cli.yml
- group: design
  href: https://artifacts.apis.io/thedreamlabinnovations-com/conformance/thedreamlabinnovations-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thedreamlabinnovations-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thedreamlabinnovations-com/llms/thedreamlabinnovations-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thedreamlabinnovations-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thedreamlabinnovations-com/hosts/thedreamlabinnovations-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thedreamlabinnovations-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thedreamlabinnovations-com/vendors/thedreamlabinnovations-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thedreamlabinnovations-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://rbai.thedreamlabinnovations.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://rbai.thedreamlabinnovations.com/docs/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://rbai.thedreamlabinnovations.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/thedreamlabinnovations-com/security/thedreamlabinnovations-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thedreamlabinnovations-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thedreamlabinnovations.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rbai.thedreamlabinnovations.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thedreamlabinnovations.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thedreamlabinnovations.com/privacy-policy
created: '2026-11-25'
description: The Dream Lab Innovations is a research‑driven company building AI tools for biology. It develops the RBAi platform that offers semantic search of biomedical literature, AI‑assisted analysis, and educational resources, aiming to accelerate life‑science discovery and education.
image: https://thedreamlabinnovations.com/brand/og-share-card.png
json_schemas:
- name: PostApiV1CorpusRequestOtpRequest
  property_count: 1
  slug: thedreamlabinnovations-com-post-api-v1-corpus-request-otp-request
- name: PostApiV1CorpusSearchRequest
  property_count: 3
  slug: thedreamlabinnovations-com-post-api-v1-corpus-search-request
- name: PostApiV1CorpusVerifyOtpRequest
  property_count: 2
  slug: thedreamlabinnovations-com-post-api-v1-corpus-verify-otp-request
- name: PostProjectsRequest
  property_count: 3
  slug: thedreamlabinnovations-com-post-projects-request
jsonld:
- class_count: 4
  name: Thedreamlabinnovations Com Context
  property_count: 8
  slug: thedreamlabinnovations-com-context
layout: provider
modified: '2026-11-25'
name: The Dream Lab Innovations
nav: Providers
network: true
overview: 'The Dream Lab Innovations is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biology, Research, and Life Sciences.


  The The Dream Lab Innovations catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Dream Lab Innovations'' developer surface includes CLI, changelog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: The Dream Lab Innovations Plans Pricing
  plan_count: 4
  slug: thedreamlabinnovations-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: The Dream Lab Innovations API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: thedreamlabinnovations-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 33.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Dream Lab Innovations Domain Security
  slug: thedreamlabinnovations-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thedreamlabinnovations-com
tags:
- Company
- Artificial Intelligence
- Biology
- Research
- Life Sciences
website: https://thedreamlabinnovations.com/
---
