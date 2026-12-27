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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at Marcora's documentation site, providing context layer platform features.
  name: Marcora API
  slug: marcora-api
- baseURL: https://api.marcora.ai
  baseurl_source: declared
  description: 'Marcora AI API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Marcora AI API
  slug: marcora-ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/marcora-ai/plans/marcora-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marcora-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marcora-ai/rules/marcora-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/marcora-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/marcora-ai/json-ld/marcora-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marcora-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/marcora-ai/vocabulary/marcora-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marcora-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marcora-ai/data-model/marcora-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marcora-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://marcora.ai/security
- group: design
  href: https://artifacts.apis.io/marcora-ai/conformance/marcora-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marcora-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marcora-ai/llms/marcora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marcora-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/marcora-ai/hosts/marcora-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marcora-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/marcora-ai/vendors/marcora-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marcora-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://marcora.ai/security
- group: start
  title: ''
  type: GettingStarted
  url: https://marcora.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/marcora-ai/security/marcora-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/marcora-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/marcora-ai/security/marcora-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marcora-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marcora-ai/security/marcora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marcora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marcora.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://marcora.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://marcora.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://marcora.ai/pricing
- group: company
  title: ''
  type: About
  url: https://marcora.ai/about-us
- group: operate
  title: ''
  type: Contact
  url: https://marcora.ai/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marcora.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marcora.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://marcora.ai/support
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://marcora.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-18'
  detail: Documentation is public HTML but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.marcora.ai/openapi.json
  - status: 401
    url: https://api.marcora.ai/v1/openapi.json
  - status: 401
    url: https://api.marcora.ai/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Marcora AI provides a context layer platform for go‑to‑market teams, enabling content grounding, context intelligence, and automated content planning. Founded in 2024 by product marketers, the service integrates with AI tools like Claude and ChatGPT, and connects to workplace chat apps such as Slack, Teams, and Google Chat. It helps teams maintain consistent messaging across sales enablement, marketing, and product documentation, offering blueprints, collections, and a reference library that self‑maintains. Marcora AI aims to streamline content creation, reduce duplication, and improve alignment across the GTM stack.
image: https://marcora.ai/og/page/home.png
json_schemas:
- name: PostV1ContextSearchRequest
  property_count: 2
  slug: marcora-ai-post-v1-context-search-request
jsonld:
- class_count: 1
  name: Marcora Ai Context
  property_count: 2
  slug: marcora-ai-context
layout: provider
modified: '2026-11-17'
name: Marcora AI
nav: Providers
network: true
overview: 'Marcora AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content, Marketing, Go-To-Market, and Platform.


  The Marcora AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marcora AI''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: Marcora AI Plans Pricing
  plan_count: 4
  slug: marcora-ai-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Marcora AI API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: marcora-ai-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marcora-ai/marcora-ai-2026-12-08T230101.png
security:
- kind: domain-security
  name: Marcora AI Domain Security
  slug: marcora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Marcora AI Vulnerability Disclosure
  slug: marcora-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Marcora AI Trust Center
  slug: marcora-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018
slug: marcora-ai
tags:
- Artificial Intelligence
- Content
- Marketing
- Go-To-Market
- Platform
website: https://marcora.ai/
---
