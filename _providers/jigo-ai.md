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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developers-staging.jigo.ai
  baseurl_source: declared
  description: Jigo AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: Jigo AI API
  slug: jigo-ai-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/jigo-ai/plans/jigo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jigo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jigo-ai/rules/jigo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/jigo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/jigo-ai/json-ld/jigo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jigo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/jigo-ai/vocabulary/jigo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jigo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jigo-ai/data-model/jigo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jigo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/jigo-ai/conformance/jigo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jigo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jigo-ai/llms/jigo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jigo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/jigo-ai/hosts/jigo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jigo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jigo-ai/vendors/jigo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jigo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jigo.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jigo.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jigo.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.jigo.ai/demo
- group: company
  title: ''
  type: Blog
  url: https://jigo.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.jigo.ai/
- group: auth
  href: https://artifacts.apis.io/jigo-ai/security/jigo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jigo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jigo.ai
created: '2026-12-04'
description: Jigo AI provides an AI‑driven real estate service for startups, handling tasks such as private office searches, lease renewals, and US market entry. Customers submit requests via the website, Slack, or email, and Jigo coordinates market research, option organization, and licensed broker representation. The service supports direct leases, subleases, and coworking spaces, and adapts to changing headcount and flexible terms.
image: https://jigo.ai/logo.png
json_schemas:
- name: PostPartnersMcpRequest
  property_count: 4
  slug: jigo-ai-post-partners-mcp-request
- name: PostPartnersV0McpRequest
  property_count: 3
  slug: jigo-ai-post-partners-v0-mcp-request
- name: PostPartnersV0McpResponse
  property_count: 4
  slug: jigo-ai-post-partners-v0-mcp-response
jsonld:
- class_count: 3
  name: Jigo Ai Context
  property_count: 8
  slug: jigo-ai-context
layout: provider
modified: '2026-12-04'
name: Jigo AI
nav: Providers
network: true
overview: 'Jigo AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Office Leasing, Startup Services, Artificial Intelligence, and US expansion.


  The Jigo AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jigo AI''s developer surface includes pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Jigo AI Plans Pricing
  plan_count: 2
  slug: jigo-ai-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Jigo AI API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: jigo-ai-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jigo-ai/jigo-ai-2026-12-08T221814.png
security:
- kind: domain-security
  name: Jigo AI Domain Security
  slug: jigo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jigo-ai
tags:
- Real Estate
- Office Leasing
- Startup Services
- Artificial Intelligence
- US expansion
- broker coordination
website: https://jigo.ai
---
