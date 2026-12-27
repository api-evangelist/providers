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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pain Spotter Agentic Access
  operation_count: 4
  slug: painspotter-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://painspotter.ai
  baseurl_source: declared
  description: The blog API from Pain Spotter — 2 operation(s) for blog.
  name: Pain Spotter Blog API
  slug: painspotter-ai-blog-api
- baseURL: https://painspotter.ai
  baseurl_source: declared
  description: The opportunities API from Pain Spotter — 2 operation(s) for opportunities.
  name: Pain Spotter Opportunities API
  slug: painspotter-ai-opportunities-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/painspotter-ai/capabilities/painspotter-ai-capability-edges.yml
  title: Pain Spotter Business Capability Map
  type: CapabilityMap
  url: capabilities/painspotter-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/painspotter-ai/agentic-access/painspotter-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/painspotter-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/painspotter-ai/plans/painspotter-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/painspotter-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/painspotter-ai/rules/painspotter-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/painspotter-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/painspotter-ai/json-ld/painspotter-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/painspotter-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/painspotter-ai/vocabulary/painspotter-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/painspotter-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/painspotter-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/painspotter-ai/data-model/painspotter-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/painspotter-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/painspotter-ai/errors/painspotter-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/painspotter-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/painspotter-ai/conformance/painspotter-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/painspotter-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/painspotter-ai/llms/painspotter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/painspotter-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/painspotter-ai/hosts/painspotter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/painspotter-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/painspotter-ai/authentication/painspotter-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/painspotter-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/painspotter-ai/security/painspotter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/painspotter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://painspotter.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://painspotter.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://painspotter.ai/api-docs
- group: company
  title: ''
  type: Blog
  url: https://painspotter.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://painspotter.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://painspotter.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://painspotter.ai/terms
created: '2026-11-20'
description: Pain Spotter is an AI‑powered platform that analyzes public online discussions—from Reddit and Hacker News to Product Hunt and Stack Exchange—to surface real user pain points, gauge willingness to pay, and reveal actionable business opportunities across the web. It helps founders, marketers, and product teams discover unmet needs and emerging trends, enabling data‑driven decision making and faster go‑to‑market strategies.
image: https://painspotter.ai/og-image.png
json_schemas:
- name: BlogListResponse
  property_count: 4
  slug: painspotter-ai-blog-list-response
- name: BlogPost
  property_count: 10
  slug: painspotter-ai-blog-post
- name: OpportunityDetail
  property_count: 24
  slug: painspotter-ai-opportunity-detail
- name: OpportunityListResponse
  property_count: 4
  slug: painspotter-ai-opportunity-list-response
jsonld:
- class_count: 6
  name: Painspotter Ai Context
  property_count: 36
  slug: painspotter-ai-context
layout: provider
modified: '2026-11-20'
name: Pain Spotter
nav: Providers
network: true
overview: 'Pain Spotter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Blog API and Opportunities API. Tagged areas include Artificial Intelligence, Analytics, Market Research, Business Intelligence, and Startup Tools.


  The Pain Spotter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pain Spotter''s developer surface includes authentication, API reference, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Pain Spotter Plans Pricing
  plan_count: 3
  slug: painspotter-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Pain Spotter API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: painspotter-ai-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 45.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Pain Spotter Authentication
  slug: painspotter-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pain Spotter Domain Security
  slug: painspotter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-opportunity
  slug: painspotter-ai-get-opportunity
  url: https://artifacts.apis.io/painspotter-ai/skills/painspotter-ai-get-opportunity.md
slug: painspotter-ai
tags:
- Artificial Intelligence
- Analytics
- Market Research
- Business Intelligence
- Startup Tools
website: https://painspotter.ai/
---
