---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://costsegsmart.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Cost Seg Smart API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Cost Seg Smart API
  slug: costsegsmart-com-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/costsegsmart-com/rate-limits/costsegsmart-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/costsegsmart-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/costsegsmart-com/plans/costsegsmart-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/costsegsmart-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/rules/costsegsmart-com-rules.yml
  title: ''
  type: Spectral
  url: rules/costsegsmart-com-rules.yml
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/json-ld/costsegsmart-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/costsegsmart-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/vocabulary/costsegsmart-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/costsegsmart-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/costsegsmart-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/data-model/costsegsmart-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/costsegsmart-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/conventions/costsegsmart-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/costsegsmart-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/costsegsmart-com/authentication/costsegsmart-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/costsegsmart-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/lifecycle/costsegsmart-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/costsegsmart-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costsegsmart-com/conformance/costsegsmart-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/costsegsmart-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/costsegsmart-com/overlays/costsegsmart-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/costsegsmart-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/costsegsmart-com/llms/costsegsmart-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/costsegsmart-com-llms.txt
- group: build
  href: https://artifacts.apis.io/costsegsmart-com/mcp/costsegsmart-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/costsegsmart-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/costsegsmart-com/mcp/costsegsmart-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/costsegsmart-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/costsegsmart-com/well-known/costsegsmart-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/costsegsmart-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/costsegsmart-com/hosts/costsegsmart-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/costsegsmart-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/costsegsmart-com/integrations/costsegsmart-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/costsegsmart-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/costsegsmart-com/vendors/costsegsmart-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/costsegsmart-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/costsegsmart-com/security/costsegsmart-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/costsegsmart-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://costsegsmart.com/
- group: company
  title: ''
  type: Blog
  url: https://costsegsmart.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://costsegsmart.com/press/
- group: commercial
  title: ''
  type: Pricing
  url: https://costsegsmart.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://costsegsmart.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://costsegsmart.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://costsegsmart.com/contact/
- group: company
  title: ''
  type: About
  url: https://costsegsmart.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://costsegsmart.com/llms-commerce.txt
- group: other
  title: ''
  type: X
  url: https://x.com/costsegsmart
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@costsegsmart
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/costsegsmart/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/113022528/
- group: commercial
  href: https://artifacts.apis.io/costsegsmart-com/terms/costsegsmart-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/costsegsmart-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/costsegsmart-com/privacy/costsegsmart-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/costsegsmart-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/costsegsmart-com/eligibility/costsegsmart-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/costsegsmart-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/costsegsmart-com/ai-preferences/costsegsmart-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/costsegsmart-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/costsegsmart-com/data-license/costsegsmart-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/costsegsmart-com-data-license.yml
created: '2026-11-04'
description: Cost Seg Smart (Cost Seg Smart LLC) sells online, CPA-ready engineered cost segregation studies that reclassify a building's components into faster IRS depreciation lives, starting at $495, with most residential studies delivered in 1-2 business days. It covers short-term and single-family rentals, multifamily, and commercial property types, and publishes an agent-commerce integration (llms-commerce.txt), a product feed, a UCP profile, and a remote MCP server at costsegsmart.com/mcp exposing quote and payment-link tools.
image: https://costsegsmart.com/og-image.png
json_schemas:
- name: GetApiProductFeedJsonResponse
  property_count: 13
  slug: costsegsmart-com-get-api-product-feed-json-response
- name: PostApiPaymentLinkResponse
  property_count: 13
  slug: costsegsmart-com-post-api-payment-link-response
- name: PostApiQuoteResponse
  property_count: 12
  slug: costsegsmart-com-post-api-quote-response
jsonld:
- class_count: 3
  name: Costsegsmart Com Context
  property_count: 17
  slug: costsegsmart-com-context
layout: provider
mcp_servers:
- description: Self-hosted remote MCP server (streamable HTTP) documented in llms-commerce.txt. initialize and tools/list were called on 2026-11-04 (both HTTP 200); no tools were invoked.
  name: Cost Seg Smart MCP Server
  slug: cost-seg-smart-mcp-server
modified: '2026-11-04'
name: Cost Seg Smart
nav: Providers
network: true
overview: 'Cost Seg Smart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cost Segregation, Tax, Depreciation, and Real Estate.


  The Cost Seg Smart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cost Seg Smart''s developer surface includes authentication, engineering blog, pricing, support, documentation, YouTube channel, and 32 more developer resources.'
plans:
- name: Cost Seg Smart Plans Pricing
  plan_count: 7
  slug: costsegsmart-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Cost Seg Smart Rate Limits
  slug: costsegsmart-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Cost Seg Smart API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: costsegsmart-com-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 39.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.24
  coverage:
    artifact_dirs: 32
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 40.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cost Seg Smart Authentication
  slug: costsegsmart-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cost Seg Smart Domain Security
  slug: costsegsmart-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: quote-and-purchase-study
  slug: costsegsmart-com-quote-and-purchase-study
  url: https://artifacts.apis.io/costsegsmart-com/skills/costsegsmart-com-quote-and-purchase-study.md
slug: costsegsmart-com
tags:
- Company
- Cost Segregation
- Tax
- Depreciation
- Real Estate
- Accounting
- MCP
- Agentic Commerce
website: https://costsegsmart.com/
---
