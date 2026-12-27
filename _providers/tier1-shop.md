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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Tier1 Shop Agentic Access
  operation_count: 23
  slug: tier1-shop-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://tier1.shop/wp-json/tier1-api/v1
  baseurl_source: declared
  description: API for Tier1 Shop client operations
  name: Tier1 Shop API
  slug: tier1-shop-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/tier1-shop/agentic-access/tier1-shop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tier1-shop-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/rules/tier1-shop-rules.yml
  title: ''
  type: Spectral
  url: rules/tier1-shop-rules.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/json-ld/tier1-shop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tier1-shop-context.jsonld
- group: design
  href: https://artifacts.apis.io/tier1-shop/vocabulary/tier1-shop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tier1-shop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tier1-shop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/data-model/tier1-shop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tier1-shop-data-model.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/conventions/tier1-shop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tier1-shop-conventions.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/conventions/tier1-shop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tier1-shop-conventions.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/errors/tier1-shop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tier1-shop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tier1-shop/conformance/tier1-shop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tier1-shop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tier1-shop/llms/tier1-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tier1-shop-llms.txt
- group: other
  href: https://artifacts.apis.io/tier1-shop/hosts/tier1-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tier1-shop-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tier1-shop/authentication/tier1-shop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tier1-shop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tier1-shop/security/tier1-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tier1-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tier1.shop/
- group: docs
  title: ''
  type: Documentation
  url: https://tier1.shop/mcp-api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tier1.shop/politika-konfidentsialnosti/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tier1.shop/dogovor-oferta/
created: '2026-11-26'
description: 'tier1-shop is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://tier1.shop/wp-content/uploads/2022/08/tier1-logo-cl-1.png
json_schemas:
- name: CheckoutIntentCreated
  property_count: 5
  slug: tier1-shop-checkout-intent-created
- name: CheckoutIntentStatus
  property_count: 10
  slug: tier1-shop-checkout-intent-status
- name: Profile
  property_count: 2
  slug: tier1-shop-profile
- name: ReplacementAction
  property_count: 5
  slug: tier1-shop-replacement-action
- name: ReplacementOffer
  property_count: 12
  slug: tier1-shop-replacement-offer
- name: Tariffs
  property_count: 3
  slug: tier1-shop-tariffs
jsonld:
- class_count: 20
  name: Tier1 Shop Context
  property_count: 82
  slug: tier1-shop-context
layout: provider
modified: '2026-11-26'
name: Tier1 Shop
nav: Providers
network: true
overview: 'Tier1 Shop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO and PBN.


  The Tier1 Shop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tier1 Shop''s developer surface includes authentication, documentation, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Tier1 Shop API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 5
  slug: tier1-shop-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 29.6
    developer_ergonomics: 22.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tier1 Shop Authentication
  slug: tier1-shop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tier1 Shop Domain Security
  slug: tier1-shop-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: tier1-shop-create-checkout
  slug: tier1-shop-create-checkout
  url: https://artifacts.apis.io/tier1-shop/skills/tier1-shop-create-checkout.md
- name: tier1-shop-onboarding
  slug: tier1-shop-onboarding
  url: https://artifacts.apis.io/tier1-shop/skills/tier1-shop-onboarding.md
- name: tier1-shop-replacements-workflow
  slug: tier1-shop-replacements-workflow
  url: https://artifacts.apis.io/tier1-shop/skills/tier1-shop-replacements-workflow.md
- name: tier1-shop-submit-link-draft
  slug: tier1-shop-submit-link-draft
  url: https://artifacts.apis.io/tier1-shop/skills/tier1-shop-submit-link-draft.md
slug: tier1-shop
tags:
- SEO
- PBN
website: https://tier1.shop/
---
