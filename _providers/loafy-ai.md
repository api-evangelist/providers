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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
  score: 33.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Loafy AI providing baking calculators, guided journeys, and community features.
  name: Loafy API
  slug: loafy-api
- description: 'Loafy API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Loafy API
  slug: loafy-ai-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/loafy-ai/rules/loafy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/loafy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/loafy-ai/json-ld/loafy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loafy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/loafy-ai/vocabulary/loafy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loafy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loafy-ai/data-model/loafy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loafy-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/loafy-ai/conformance/loafy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loafy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loafy-ai/llms/loafy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loafy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/loafy-ai/well-known/loafy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loafy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/loafy-ai/hosts/loafy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loafy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/loafy-ai/vendors/loafy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loafy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loafy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loafy.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hendricius
- group: start
  title: ''
  type: DeveloperPortal
  url: https://loafy.ai/developers
- group: auth
  href: https://artifacts.apis.io/loafy-ai/security/loafy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loafy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loafy.ai/
- group: auth
  href: https://artifacts.apis.io/loafy-ai/security/loafy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loafy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loafy.ai/
created: '2026-11-17'
description: Loafy AI provides an AI‑powered sourdough companion that answers baking questions, offers guided journeys, calculators, and a community hub. Users can interact via chat, explore starter recipes, track fermentation, and access video tutorials. The service integrates with The Sourdough Framework book and offers iPhone app support, aiming to make sourdough baking accessible to beginners and enthusiasts alike.
image: https://loafy.ai/og/home-en.jpg?v=166df7bf
json_schemas:
- name: PostApiV1ToolsCalculateBreadDoughRequest
  property_count: 2
  slug: loafy-ai-post-api-v1-tools-calculate-bread-dough-request
- name: PostApiV1ToolsSearchSourdoughBookRequest
  property_count: 2
  slug: loafy-ai-post-api-v1-tools-search-sourdough-book-request
jsonld:
- class_count: 2
  name: Loafy Ai Context
  property_count: 4
  slug: loafy-ai-context
layout: provider
modified: '2026-11-17'
name: Loafy
nav: Providers
network: true
overview: 'Loafy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Baking, Artificial Intelligence, Community, Recipes, and Education.


  The Loafy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Loafy API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: loafy-ai-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 18.4
      score: 18.4
      weight: 0.15
    base: 20.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 20.6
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loafy-ai/loafy-ai-2026-12-08T225054.png
security:
- kind: domain-security
  name: Loafy Domain Security
  slug: loafy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loafy-ai
tags:
- Baking
- Artificial Intelligence
- Community
- Recipes
- Education
website: https://loafy.ai/
---
