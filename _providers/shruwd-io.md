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
    openapi_examples: partial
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
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Shruwd Agentic Access
  operation_count: 33
  slug: shruwd-io-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
apis:
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: A brand is the thing measured — a name, a domain, and its competitors.
  name: Shruwd Brands API
  slug: shruwd-io-brands-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: First-party data sources.
  name: Shruwd Connections API
  slug: shruwd-io-connections-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: This document.
  name: Shruwd Discovery API
  slug: shruwd-io-discovery-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: The brand itself and its competitors, with the exact aliases that count as a mention.
  name: Shruwd Entities API
  slug: shruwd-io-entities-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: Diagnoses with a specific recommended fix, and the recheck that proves movement.
  name: Shruwd Findings API
  slug: shruwd-io-findings-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: Cycles, visibility metrics, crawler activity.
  name: Shruwd Measurement API
  slug: shruwd-io-measurement-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: The fixed questions asked of each engine every cycle.
  name: Shruwd Prompts API
  slug: shruwd-io-prompts-api
- baseURL: https://shruwd.io/api/v1
  baseurl_source: declared
  description: Plan, entitlements, usage.
  name: Shruwd Workspace API
  slug: shruwd-io-workspace-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/shruwd-io/capabilities/shruwd-io-capability-edges.yml
  title: Shruwd Business Capability Map
  type: CapabilityMap
  url: capabilities/shruwd-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shruwd-io/agentic-access/shruwd-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shruwd-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shruwd-io/plans/shruwd-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shruwd-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shruwd-io/rules/shruwd-io-rules.yml
  title: ''
  type: Spectral
  url: rules/shruwd-io-rules.yml
- group: design
  href: https://artifacts.apis.io/shruwd-io/json-ld/shruwd-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shruwd-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/shruwd-io/vocabulary/shruwd-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shruwd-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shruwd-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shruwd-io/data-model/shruwd-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shruwd-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/shruwd-io/security/shruwd-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shruwd-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shruwd-io/authentication/shruwd-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shruwd-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/shruwd-io/errors/shruwd-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shruwd-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shruwd-io/conformance/shruwd-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shruwd-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shruwd-io/llms/shruwd-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shruwd-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/shruwd-io/well-known/shruwd-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shruwd-io-security.txt
- group: agent
  href: https://artifacts.apis.io/shruwd-io/well-known/shruwd-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shruwd-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/shruwd-io/hosts/shruwd-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shruwd-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/shruwd-io/vendors/shruwd-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shruwd-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shruwd-io/security/shruwd-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shruwd-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shruwd-io/security/shruwd-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shruwd-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shruwd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://shruwd.io/docs/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://shruwd.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://shruwd.io/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shruwd.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shruwd.io/terms
- group: company
  title: ''
  type: Blog
  url: https://shruwd.io/blog
- group: operate
  title: ''
  type: Changelog
  url: https://shruwd.io/changelog
created: '2026-11-24'
description: Shruwd is an AI search visibility tool that measures how AI answers describe your brand, diagnoses why they are omitted, and provides actionable fixes. It tracks AI crawlers across Google AI Overviews, Gemini, ChatGPT, Perplexity, and reads your server logs to show which AI agents reach your pages. The platform offers free scanning, pricing plans, and an MCP server for integration with Claude, ChatGPT, and Grok. Founded by Devin D., Shruwd helps B2B SaaS, dev tools, and agencies improve AI-driven discovery and customer acquisition.
image: https://shruwd.io/og-image.png
json_schemas:
- name: Crawlers
  property_count: 7
  slug: shruwd-io-crawlers
- name: IngestToken
  property_count: 6
  slug: shruwd-io-ingest-token
- name: VisibilityAcrossEngines
  property_count: 11
  slug: shruwd-io-visibility-across-engines
- name: VisibilitySeriesAcrossEngines
  property_count: 10
  slug: shruwd-io-visibility-series-across-engines
- name: VisibilitySeries
  property_count: 8
  slug: shruwd-io-visibility-series
- name: Workspace
  property_count: 8
  slug: shruwd-io-workspace
jsonld:
- class_count: 62
  name: Shruwd Io Context
  property_count: 222
  slug: shruwd-io-context
layout: provider
modified: '2026-11-24'
name: Shruwd
nav: Providers
network: true
overview: 'Shruwd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Brands API, Connections API, Discovery API, and 5 more. Tagged areas include Artificial Intelligence, Search Visibility, Marketing, Analytics, and B2B.


  The Shruwd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shruwd''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, changelog, and 21 more developer resources.'
plans:
- name: Shruwd Plans Pricing
  plan_count: 3
  slug: shruwd-io-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Shruwd API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 8
  slug: shruwd-io-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.3
    developer_ergonomics: 25.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shruwd Authentication
  slug: shruwd-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shruwd Domain Security
  slug: shruwd-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shruwd Vulnerability Disclosure
  slug: shruwd-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: shruwd-io-create-brand-and-get-setup-suggestions
  slug: shruwd-io-create-brand-and-get-setup-suggestions
  url: https://artifacts.apis.io/shruwd-io/skills/shruwd-io-create-brand-and-get-setup-suggestions.md
- name: shruwd-io-findings-workflow
  slug: shruwd-io-findings-workflow
  url: https://artifacts.apis.io/shruwd-io/skills/shruwd-io-findings-workflow.md
- name: shruwd-io-manage-entities
  slug: shruwd-io-manage-entities
  url: https://artifacts.apis.io/shruwd-io/skills/shruwd-io-manage-entities.md
- name: shruwd-io-run-measurement-and-list-cycles
  slug: shruwd-io-run-measurement-and-list-cycles
  url: https://artifacts.apis.io/shruwd-io/skills/shruwd-io-run-measurement-and-list-cycles.md
slug: shruwd-io
tags:
- Artificial Intelligence
- Search Visibility
- Marketing
- Analytics
- B2B
website: https://shruwd.io/
---
