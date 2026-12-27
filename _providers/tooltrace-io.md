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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: ToolTrace Agentic Access
  operation_count: 13
  slug: tooltrace-io-agentic-access
  summary_line: 13 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.tooltrace.io
  baseurl_source: declared
  description: Analyze webpage quality and SEO.
  name: ToolTrace Analysis API
  slug: tooltrace-io-analysis-api
- baseURL: https://api.tooltrace.io
  baseurl_source: declared
  description: Extract content and page intelligence.
  name: ToolTrace Extraction API
  slug: tooltrace-io-extraction-api
- baseURL: https://api.tooltrace.io
  baseurl_source: declared
  description: The Verification API from ToolTrace — 5 operation(s) for verification.
  name: ToolTrace Verification API
  slug: tooltrace-io-verification-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/tooltrace-io/capabilities/tooltrace-io-capability-edges.yml
  title: ToolTrace Business Capability Map
  type: CapabilityMap
  url: capabilities/tooltrace-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tooltrace-io/agentic-access/tooltrace-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tooltrace-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tooltrace-io/plans/tooltrace-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tooltrace-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/rules/tooltrace-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tooltrace-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/json-ld/tooltrace-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tooltrace-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tooltrace-io/vocabulary/tooltrace-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tooltrace-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tooltrace-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/data-model/tooltrace-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tooltrace-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/conventions/tooltrace-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tooltrace-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/conventions/tooltrace-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tooltrace-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tooltrace-io/authentication/tooltrace-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tooltrace-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/errors/tooltrace-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tooltrace-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tooltrace-io/conformance/tooltrace-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tooltrace-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tooltrace-io/llms/tooltrace-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tooltrace-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tooltrace-io/well-known/tooltrace-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tooltrace-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tooltrace-io/hosts/tooltrace-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tooltrace-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tooltrace-io/vendors/tooltrace-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tooltrace-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tooltrace-io/packages/tooltrace-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tooltrace-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tooltrace-io/packages/tooltrace-io-packages.yml
  title: ''
  type: Packages
  url: packages/tooltrace-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tooltrace.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tooltrace.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://tooltrace.io/blog/web-scraping-api-quickstart/
- group: auth
  href: https://artifacts.apis.io/tooltrace-io/security/tooltrace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tooltrace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tooltrace.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tooltrace.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tooltrace.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://tooltrace.io/blog
- group: other
  title: ''
  type: SignIn
  url: https://tooltrace.io/signin
- group: start
  title: ''
  type: SignUp
  url: https://tooltrace.io/signup
created: '2026-11-26'
description: ToolTrace provides a suite of APIs for email verification, URL monitoring, web scraping, content extraction, metadata extraction, link extraction, schema extraction, SEO audit, XML sitemap checking, and tech stack detection. Their platform offers high accuracy (e.g., 97.9% email verification) and a range of free tools for developers to validate and enrich web data. The company focuses on delivering reliable, scalable web intelligence services for developers and businesses seeking to improve data quality and SEO performance.
image: https://tooltrace.io/tooltrace-social.jpg
json_schemas:
- name: ExtractRequest
  property_count: 7
  slug: tooltrace-io-extract-request
- name: ExtractResponse
  property_count: 11
  slug: tooltrace-io-extract-response
- name: JobSummary
  property_count: 18
  slug: tooltrace-io-job-summary
- name: NormalizedUrlRequest
  property_count: 6
  slug: tooltrace-io-normalized-url-request
- name: SitemapInspectResponse
  property_count: 11
  slug: tooltrace-io-sitemap-inspect-response
- name: UrlRequest
  property_count: 5
  slug: tooltrace-io-url-request
jsonld:
- class_count: 32
  name: Tooltrace Io Context
  property_count: 148
  slug: tooltrace-io-context
layout: provider
modified: '2026-11-26'
name: ToolTrace
nav: Providers
network: true
overview: 'ToolTrace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Analysis API, Extraction API, and Verification API. Tagged areas include Email Verification, Web Scraping, SEO, Data Enrichment, and API Platform.


  The ToolTrace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToolTrace''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: ToolTrace Plans Pricing
  plan_count: 7
  slug: tooltrace-io-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ToolTrace API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 3
  slug: tooltrace-io-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ToolTrace Authentication
  slug: tooltrace-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ToolTrace Domain Security
  slug: tooltrace-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tooltrace-io-extract-full-page
  slug: tooltrace-io-extract-full-page
  url: https://artifacts.apis.io/tooltrace-io/skills/tooltrace-io-extract-full-page.md
slug: tooltrace-io
tags:
- Email Verification
- Web Scraping
- SEO
- Data Enrichment
- API Platform
- Company
website: https://tooltrace.io/
---
