---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'AI SEO Tracker API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: AI SEO Tracker API
  slug: aiseotracker-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/aiseotracker/capabilities/aiseotracker-capability-edges.yml
  title: AI SEO Tracker Business Capability Map
  type: CapabilityMap
  url: capabilities/aiseotracker-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/aiseotracker/plans/aiseotracker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiseotracker-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiseotracker/rules/aiseotracker-rules.yml
  title: ''
  type: Spectral
  url: rules/aiseotracker-rules.yml
- group: design
  href: https://artifacts.apis.io/aiseotracker/json-ld/aiseotracker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiseotracker-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiseotracker/vocabulary/aiseotracker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiseotracker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aiseotracker/data-model/aiseotracker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiseotracker-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aiseotracker.com/security
- group: auth
  href: https://artifacts.apis.io/aiseotracker/authentication/aiseotracker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiseotracker-authentication.yml
- group: design
  href: https://artifacts.apis.io/aiseotracker/conformance/aiseotracker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiseotracker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiseotracker/llms/aiseotracker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiseotracker-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiseotracker/well-known/aiseotracker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiseotracker-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiseotracker/hosts/aiseotracker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiseotracker-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiseotracker/vendors/aiseotracker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiseotracker-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiseotracker.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aiseotracker.com/help
- group: auth
  title: ''
  type: Security
  url: https://aiseotracker.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiseotracker.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://aiseotracker.com/login
- group: company
  title: ''
  type: Blog
  url: https://aiseotracker.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://aiseotracker.com/docs/setup-skill
- group: auth
  href: https://artifacts.apis.io/aiseotracker/security/aiseotracker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aiseotracker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aiseotracker/security/aiseotracker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiseotracker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiseotracker.com
- group: docs
  title: ''
  type: Documentation
  url: https://aiseotracker.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://aiseotracker.com/pricing
coverage:
  checked: '2026-11-08'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC contracts were found.
  evidence:
  - status: 404
    url: https://aiseotracker.com/openapi.json
  - status: 503
    url: https://api.aiseotracker.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: AI SEO Tracker provides a platform that monitors how brands are ranked across major AI search engines such as ChatGPT, Perplexity, Gemini, Copilot, and Google AI. It offers citation tracking, brand visibility insights, and detailed reports, with options for one‑time scans at $49 or ongoing weekly monitoring.
image: https://aiseotracker.com/_static/ai-seo-tracker-og.jpg
json_schemas:
- name: GetApiAgentV1ProjectsSlugSourcesHistoryResponse
  property_count: 24
  slug: aiseotracker-get-api-agent-v1-projects-slug-sources-history-response
jsonld:
- class_count: 1
  name: Aiseotracker Context
  property_count: 12
  slug: aiseotracker-context
layout: provider
modified: '2026-11-08'
name: AI SEO Tracker
nav: Providers
network: true
overview: 'AI SEO Tracker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI SEO, LLM Rank Tracker, SEO Tools, and AI Visibility.


  The AI SEO Tracker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI SEO Tracker''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, pricing, and 19 more developer resources.'
plans:
- name: AI SEO Tracker Plans Pricing
  plan_count: 3
  slug: aiseotracker-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: AI SEO Tracker API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: aiseotracker-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 37.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.2
    catalog_earned_first_party: 12.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 20.7
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiseotracker/aiseotracker-2026-12-08T092420.png
security:
- kind: authentication
  name: AI SEO Tracker Authentication
  slug: aiseotracker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI SEO Tracker Domain Security
  slug: aiseotracker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AI SEO Tracker Trust Center
  slug: aiseotracker-trust-center
  summary_line: GDPR
slug: aiseotracker
tags:
- AI SEO
- LLM Rank Tracker
- SEO Tools
- AI Visibility
website: https://aiseotracker.com
---
