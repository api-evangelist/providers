---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Midpage Agentic Access
  operation_count: 3
  slug: midpage-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (OAuth-authenticated) that gives AI assistants like Claude, ChatGPT, and Perplexity source-grounded legal research tools - search, findInOpinion, analyzeOpinion, a
  name: Midpage MCP Server
  slug: mcp
- baseURL: https://app.midpage.ai/api/v1
  baseurl_source: declared
  description: The Opinions API from Midpage — 1 operation(s) for opinions.
  name: Midpage Opinions API
  slug: midpage-opinions-api
- baseURL: https://app.midpage.ai/api/v1
  baseurl_source: declared
  description: The Search API from Midpage — 1 operation(s) for search.
  name: Midpage Search API
  slug: midpage-search-api
- baseURL: https://app.midpage.ai/api/v1
  baseurl_source: declared
  description: The User API from Midpage — 1 operation(s) for user.
  name: Midpage User API
  slug: midpage-user-api
artifact_total: 26
asyncapis:
- description: ''
  name: Midpage Webhooks
  slug: midpage-webhooks
collections:
- collection_type: open
  name: Midpage Legal Database Opinions API
  slug: open-midpage-opinions-api
- collection_type: open
  name: Midpage Legal Database Opinions Search API
  slug: open-midpage-search-api
- collection_type: open
  name: Midpage Legal Database Opinions User API
  slug: open-midpage-user-api
- collection_type: open
  name: Midpage Legal Database API
  slug: open-midpage
common:
- group: design
  href: https://artifacts.apis.io/midpage/rules/midpage-rules.yml
  title: ''
  type: Spectral
  url: rules/midpage-rules.yml
- group: design
  href: https://artifacts.apis.io/midpage/json-ld/midpage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/midpage-context.jsonld
- group: design
  href: https://artifacts.apis.io/midpage/vocabulary/midpage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/midpage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/midpage/asyncapi/midpage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/midpage-webhooks.yml
- group: design
  href: https://artifacts.apis.io/midpage/data-model/midpage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/midpage-data-model.yml
- group: operate
  href: https://artifacts.apis.io/midpage/changelog/midpage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/midpage-changelog.yml
- group: design
  href: https://artifacts.apis.io/midpage/conventions/midpage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/midpage-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.midpage.ai/security
- group: design
  href: https://artifacts.apis.io/midpage/errors/midpage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/midpage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/midpage/conformance/midpage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/midpage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/midpage/llms/midpage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/midpage-llms.txt
- group: auth
  href: https://artifacts.apis.io/midpage/well-known/midpage-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/midpage-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/midpage/well-known/midpage-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/midpage-apidocs-security.txt
- group: agent
  href: https://artifacts.apis.io/midpage/well-known/midpage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/midpage-well-known.yml
- group: other
  href: https://artifacts.apis.io/midpage/hosts/midpage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/midpage-hosts.yml
- group: build
  href: https://artifacts.apis.io/midpage/integrations/midpage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/midpage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/midpage/vendors/midpage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/midpage-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.midpage.ai/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.midpage.ai
- group: auth
  title: ''
  type: Security
  url: https://www.midpage.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.midpage.ai/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.midpage.ai/index
- group: docs
  title: ''
  type: APIReference
  url: https://docs.midpage.ai/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/midpage/security/midpage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/midpage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/midpage/security/midpage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/midpage-vulnerability-disclosure.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.midpage.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.midpage.ai/blog
- group: agent
  href: https://artifacts.apis.io/midpage/agentic-access/midpage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/midpage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/midpage/security/midpage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midpage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/midpage/authentication/midpage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/midpage-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/midpage
- group: company
  title: ''
  type: Website
  url: https://www.midpage.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://midpage-docs.apidocumentation.com/
- group: commercial
  href: https://artifacts.apis.io/midpage/plans/midpage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/midpage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/midpage/rate-limits/midpage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/midpage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/midpage/finops/midpage-finops.yml
  title: ''
  type: FinOps
  url: finops/midpage-finops.yml
created: '2026-06-21'
description: Midpage is an AI-powered legal research and drafting platform built on its own US legal database of millions of court opinions, statutes, and regulations spanning federal and state jurisdictions. Its developer products expose this corpus through a REST case-law API (semantic, keyword, and hybrid search; opinion retrieval; citator treatments), a Model Context Protocol (MCP) server for AI agents, and direct SQL read-replica access.
finops:
- has_sources: true
  method: generated
  name: Midpage Finops
  primary_unit: ''
  service_category: Legal Technology
  slug: midpage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/midpage.png
json_schemas:
- name: CitationMatch
  property_count: 2
  slug: midpage-citation-match
- name: CurrentUserResponse
  property_count: 2
  slug: midpage-current-user-response
- name: DocketLookup
  property_count: 3
  slug: midpage-docket-lookup
- name: DocketMatch
  property_count: 4
  slug: midpage-docket-match
- name: OpinionFull
  property_count: 14
  slug: midpage-opinion-full
- name: SearchRequest
  property_count: 6
  slug: midpage-search-request
- name: SearchResponse
  property_count: 4
  slug: midpage-search-response
jsonld:
- class_count: 14
  name: Midpage Context
  property_count: 52
  slug: midpage-context
layout: provider
modified: '2026-10-06'
name: Midpage
nav: Providers
network: true
overview: 'Midpage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Opinions API, Search API, User API, and 1 more. Tagged areas include Legal, Case Law, Legal Research, Search, and Artificial Intelligence.


  The Midpage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Midpage''s developer surface includes changelog, getting-started guide, API reference, pricing, engineering blog, authentication, documentation, and 29 more developer resources.'
plans:
- name: Midpage Plans Pricing
  plan_count: 2
  slug: midpage-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Midpage Rate Limits
  slug: midpage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Midpage API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: midpage-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.93
  coverage:
    artifact_dirs: 31
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 52.4
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/midpage/midpage-2026-08-07T172856.png
security:
- kind: authentication
  name: Midpage Authentication
  slug: midpage-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Midpage Domain Security
  slug: midpage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Midpage Vulnerability Disclosure
  slug: midpage-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Midpage Trust Center
  slug: midpage-trust-center
  summary_line: SOC 2, HIPAA
slug: midpage
tags:
- Legal
- Case Law
- Legal Research
- Search
- Artificial Intelligence
website: https://www.midpage.ai/
---
