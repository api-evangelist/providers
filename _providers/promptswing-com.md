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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PromptSwing Agentic Access
  operation_count: 4
  slug: promptswing-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.promptswing.com
  baseurl_source: declared
  description: The Assess API from PromptSwing — 1 operation(s) for assess.
  name: PromptSwing Assess API
  slug: promptswing-com-assess-api
- baseURL: https://api.promptswing.com
  baseurl_source: declared
  description: The Buy API from PromptSwing — 2 operation(s) for buy.
  name: PromptSwing Buy API
  slug: promptswing-com-buy-api
- baseURL: https://api.promptswing.com
  baseurl_source: declared
  description: The Shelf API from PromptSwing — 1 operation(s) for shelf.
  name: PromptSwing Shelf API
  slug: promptswing-com-shelf-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/promptswing-com/capabilities/promptswing-com-capability-edges.yml
  title: PromptSwing Business Capability Map
  type: CapabilityMap
  url: capabilities/promptswing-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/promptswing-com/agentic-access/promptswing-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptswing-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/promptswing-com/plans/promptswing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptswing-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptswing-com/rules/promptswing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/promptswing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/promptswing-com/json-ld/promptswing-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptswing-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptswing-com/vocabulary/promptswing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptswing-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptswing-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptswing-com/data-model/promptswing-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptswing-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/promptswing-com/errors/promptswing-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptswing-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptswing-com/conformance/promptswing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptswing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptswing-com/llms/promptswing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptswing-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptswing-com/well-known/promptswing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptswing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptswing-com/hosts/promptswing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptswing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptswing-com/vendors/promptswing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptswing-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.promptswing.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PromptSwing
- group: auth
  href: https://artifacts.apis.io/promptswing-com/security/promptswing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptswing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptswing.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptswing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptswing.com/privacy
created: '2026-11-22'
description: PromptSwing provides an AI-powered website builder, hosting, and business assistant platform. Users can create and manage websites with the Captain AI, which builds sites through conversational interaction, hosts them, and offers tools for e‑commerce, bookings, memberships, and more. The service includes subscription plans, consulting, and an Intelligence Suite for advanced AI capabilities, targeting small to medium businesses seeking automated online presence and operations.
image: https://www.promptswing.com/images/og.png
json_schemas:
- name: AssessRequest
  property_count: 1
  slug: promptswing-com-assess-request
- name: AssessResult
  property_count: 6
  slug: promptswing-com-assess-result
- name: CompleteRequest
  property_count: 0
  slug: promptswing-com-complete-request
- name: QuoteRequest
  property_count: 0
  slug: promptswing-com-quote-request
- name: Quote
  property_count: 0
  slug: promptswing-com-quote
- name: ShelfResult
  property_count: 8
  slug: promptswing-com-shelf-result
jsonld:
- class_count: 3
  name: Promptswing Com Context
  property_count: 15
  slug: promptswing-com-context
layout: provider
modified: '2026-11-22'
name: PromptSwing
nav: Providers
network: true
overview: 'PromptSwing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Assess API, Buy API, and Shelf API. Tagged areas include Artificial Intelligence, Website Builder, Hosting, Business Assistant, and E-Commerce.


  The PromptSwing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: PromptSwing Plans Pricing
  plan_count: 3
  slug: promptswing-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: PromptSwing API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: promptswing-com-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 6.3
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PromptSwing Domain Security
  slug: promptswing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: promptswing-com
tags:
- Artificial Intelligence
- Website Builder
- Hosting
- Business Assistant
- E-Commerce
website: https://promptswing.com/
---
