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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SEOsorted provides an AI‑powered SEO platform with connectors and publishing automation. Documentation is available as markdown at the docs site.
  name: SEOsorted API
  slug: seosorted-api
- baseURL: https://seosorted.ai
  baseurl_source: declared
  description: 'SEOsorted API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: SEOsorted API
  slug: seosorted-ai-api
artifact_total: 13
asyncapis:
- description: ''
  name: Seosorted Ai Webhooks
  slug: seosorted-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/seosorted-ai/capabilities/seosorted-ai-capability-edges.yml
  title: SEOsorted Business Capability Map
  type: CapabilityMap
  url: capabilities/seosorted-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/seosorted-ai/vendors/seosorted-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seosorted-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/seosorted-ai/plans/seosorted-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seosorted-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seosorted-ai/rules/seosorted-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/seosorted-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/seosorted-ai/json-ld/seosorted-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seosorted-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/seosorted-ai/vocabulary/seosorted-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seosorted-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seosorted-ai/asyncapi/seosorted-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/seosorted-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/seosorted-ai/data-model/seosorted-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seosorted-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/seosorted-ai/conformance/seosorted-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seosorted-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seosorted-ai/llms/seosorted-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seosorted-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/seosorted-ai/a2a/seosorted-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seosorted-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seosorted-ai/well-known/seosorted-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seosorted-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/seosorted-ai/hosts/seosorted-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seosorted-ai-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://seosorted.ai/integration/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seosorted.ai/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://seosorted.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seosorted.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://seosorted.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://seosorted.ai/login
- group: company
  title: ''
  type: Blog
  url: https://seosorted.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seosorted.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Seosorted
- group: auth
  href: https://artifacts.apis.io/seosorted-ai/security/seosorted-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seosorted-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seosorted.ai
coverage:
  checked: '2026-11-17'
  detail: Documentation is provided as markdown without any OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.seosorted.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: SEO Sorted is an AI-powered SEO platform that researches, writes, and publishes SEO‑optimized articles directly to WordPress, Webflow, Shopify and other CMSs. It tracks AI visibility, integrates with Google Search Console and Google Analytics, and offers scheduling and automation for content publishing. The service aims to improve organic search rankings by combining SERP research, keyword planning, LLM‑generated content, and performance monitoring, all accessible via a web dashboard.
image: https://seosorted.ai/icons/favicon-512.png
json_schemas:
- name: GetApiV1ContentArticlesSlugResponse
  property_count: 24
  slug: seosorted-ai-get-api-v1-content-articles-slug-response
- name: GetArticlesResponse
  property_count: 4
  slug: seosorted-ai-get-articles-response
- name: GetArticlesSlugResponse
  property_count: 1
  slug: seosorted-ai-get-articles-slug-response
- name: GetCategoriesResponse
  property_count: 1
  slug: seosorted-ai-get-categories-response
- name: GetSitemapResponse
  property_count: 3
  slug: seosorted-ai-get-sitemap-response
- name: GetTagsResponse
  property_count: 1
  slug: seosorted-ai-get-tags-response
jsonld:
- class_count: 7
  name: Seosorted Ai Context
  property_count: 31
  slug: seosorted-ai-context
layout: provider
modified: '2026-11-16'
name: SEOsorted
nav: Providers
network: true
overview: 'SEOsorted is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI SEO, CMS Publishing, SEO Tools, Startup Tools, and Agency Tools.


  The SEOsorted catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SEOsorted''s developer surface includes support, pricing, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: SEOsorted Plans Pricing
  plan_count: 3
  slug: seosorted-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SEOsorted API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: seosorted-ai-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SEOsorted Domain Security
  slug: seosorted-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seosorted-ai
tags:
- AI SEO
- CMS Publishing
- SEO Tools
- Startup Tools
- Agency Tools
website: https://seosorted.ai
---
