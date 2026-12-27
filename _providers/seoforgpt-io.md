---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Glim AI Agentic Access
  operation_count: 43
  slug: seoforgpt-io-agentic-access
  summary_line: 43 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Agent-safe visibility and agency helper routes
  name: Glim AI Agent Tools API
  slug: seoforgpt-io-agent-tools-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Visibility runs
  name: Glim AI Analyze API
  slug: seoforgpt-io-analyze-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Generated content
  name: Glim AI Content API
  slug: seoforgpt-io-content-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: User API keys (JWT only)
  name: Glim AI Keys API
  slug: seoforgpt-io-keys-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: User projects
  name: Glim AI Projects API
  slug: seoforgpt-io-projects-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Prompt suggestions
  name: Glim AI Prompts API
  slug: seoforgpt-io-prompts-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Website LLM readiness
  name: Glim AI Readiness API
  slug: seoforgpt-io-readiness-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Reports and latest run
  name: Glim AI Reports API
  slug: seoforgpt-io-reports-api
- baseURL: https://tryglim.ai/api
  baseurl_source: declared
  description: Stored AI Shopping results
  name: Glim AI Shopping API
  slug: seoforgpt-io-shopping-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/seoforgpt-io/capabilities/seoforgpt-io-capability-edges.yml
  title: Glim AI Business Capability Map
  type: CapabilityMap
  url: capabilities/seoforgpt-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/seoforgpt-io/agentic-access/seoforgpt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seoforgpt-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seoforgpt-io/plans/seoforgpt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoforgpt-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/rules/seoforgpt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/seoforgpt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/json-ld/seoforgpt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seoforgpt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/vocabulary/seoforgpt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seoforgpt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/seoforgpt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/data-model/seoforgpt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seoforgpt-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/seoforgpt-io/lifecycle/seoforgpt-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/seoforgpt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/lifecycle/seoforgpt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seoforgpt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/errors/seoforgpt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seoforgpt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seoforgpt-io/conformance/seoforgpt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seoforgpt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seoforgpt-io/llms/seoforgpt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoforgpt-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/seoforgpt-io/well-known/seoforgpt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seoforgpt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/seoforgpt-io/hosts/seoforgpt-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoforgpt-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoforgpt-io/vendors/seoforgpt-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoforgpt-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryglim.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryglim.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tryglim.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://tryglim.ai/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://tryglim.ai/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tryglim.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tryglim.ai/docs/api/
- group: auth
  href: https://artifacts.apis.io/seoforgpt-io/authentication/seoforgpt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seoforgpt-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/seoforgpt-io/security/seoforgpt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoforgpt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryglim.ai/
created: '2026-11-24'
description: Glim AI is an AI visibility platform designed for digital agencies and SEO consultants. It monitors brand mentions, competitor activity, and citation sources across AI systems like ChatGPT, Claude, Perplexity, and Gemini, providing real‑time insights and automated content publishing to improve agency client outcomes.
image: https://tryglim.ai/social-image.png
json_schemas:
- name: SavedReadinessResponse
  property_count: 2
  slug: seoforgpt-io-saved-readiness-response
- name: ShoppingClaimsResponse
  property_count: 2
  slug: seoforgpt-io-shopping-claims-response
- name: ShoppingCompetitorsResponse
  property_count: 2
  slug: seoforgpt-io-shopping-competitors-response
- name: ShoppingObservationResponse
  property_count: 2
  slug: seoforgpt-io-shopping-observation-response
- name: ShoppingObservationsResponse
  property_count: 2
  slug: seoforgpt-io-shopping-observations-response
- name: SitemapInventoryResponse
  property_count: 2
  slug: seoforgpt-io-sitemap-inventory-response
jsonld:
- class_count: 28
  name: Seoforgpt Io Context
  property_count: 33
  slug: seoforgpt-io-context
layout: provider
modified: '2026-11-24'
name: Glim AI
nav: Providers
network: true
overview: 'Glim AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent Tools API, Analyze API, Content API, and 6 more. Tagged areas include Artificial Intelligence, Marketing, SEO, Digital Agencies, and Visibility.


  The Glim AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Glim AI''s developer surface includes pricing, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: Glim AI Plans Pricing
  plan_count: 8
  slug: seoforgpt-io-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Glim AI API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: seoforgpt-io-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Glim AI Authentication
  slug: seoforgpt-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Glim AI Domain Security
  slug: seoforgpt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: seoforgpt-io-generate-and-save-content
  slug: seoforgpt-io-generate-and-save-content
  url: https://artifacts.apis.io/seoforgpt-io/skills/seoforgpt-io-generate-and-save-content.md
- name: seoforgpt-io-publish-report
  slug: seoforgpt-io-publish-report
  url: https://artifacts.apis.io/seoforgpt-io/skills/seoforgpt-io-publish-report.md
- name: seoforgpt-io-readiness-check
  slug: seoforgpt-io-readiness-check
  url: https://artifacts.apis.io/seoforgpt-io/skills/seoforgpt-io-readiness-check.md
slug: seoforgpt-io
tags:
- Artificial Intelligence
- Marketing
- SEO
- Digital Agencies
- Visibility
website: https://tryglim.ai/
---
