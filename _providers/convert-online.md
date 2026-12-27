---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Convert.Online Agentic Access
  operation_count: 9
  slug: convert-online-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.convert.online
  baseurl_source: declared
  description: What we convert, and what each conversion accepts
  name: Convert.Online Catalogue API
  slug: convert-online-catalogue-api
- baseURL: https://api.convert.online
  baseurl_source: declared
  description: Collecting the converted file
  name: Convert.Online Downloads API
  slug: convert-online-downloads-api
- baseURL: https://api.convert.online
  baseurl_source: declared
  description: Getting a local file to the server
  name: Convert.Online Imports API
  slug: convert-online-imports-api
- baseURL: https://api.convert.online
  baseurl_source: declared
  description: Create, start and follow conversion jobs
  name: Convert.Online Jobs API
  slug: convert-online-jobs-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/convert-online/agentic-access/convert-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convert-online-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/convert-online/rate-limits/convert-online-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convert-online-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convert-online/plans/convert-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convert-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convert-online/rules/convert-online-rules.yml
  title: ''
  type: Spectral
  url: rules/convert-online-rules.yml
- group: design
  href: https://artifacts.apis.io/convert-online/json-ld/convert-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convert-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/convert-online/vocabulary/convert-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convert-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/convert-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convert-online/data-model/convert-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/convert-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/convert-online/conventions/convert-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convert-online-conventions.yml
- group: start
  href: https://artifacts.apis.io/convert-online/sandbox/convert-online-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/convert-online-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/convert-online/lifecycle/convert-online-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/convert-online-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convert-online/lifecycle/convert-online-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convert-online-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convert-online/errors/convert-online-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/convert-online-error-codes.yml
- group: design
  href: https://artifacts.apis.io/convert-online/errors/convert-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convert-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/convert-online/conformance/convert-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convert-online-conformance.yml
- group: other
  href: https://artifacts.apis.io/convert-online/overlays/convert-online-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/convert-online-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/convert-online/llms/convert-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convert-online-llms.txt
- group: build
  href: https://artifacts.apis.io/convert-online/mcp/convert-online-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/convert-online-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/convert-online/well-known/convert-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convert-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/convert-online/hosts/convert-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convert-online-hosts.yml
- group: build
  href: https://artifacts.apis.io/convert-online/integrations/convert-online-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convert-online-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convert-online/vendors/convert-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convert-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convert-online/authentication/convert-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convert-online-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convert-online/security/convert-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convert-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convert.online/
- group: docs
  title: ''
  type: Documentation
  url: https://convert.online/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://convert.online/api-docs
- group: agent
  title: ''
  type: MCPServer
  url: https://convert.online/mcp-server
- group: build
  title: ''
  type: Tools
  url: https://convert.online/api-job-builder
- group: company
  title: ''
  type: Blog
  url: https://convert.online/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://convert.online/plans
- group: start
  title: ''
  type: SignUp
  url: https://convert.online/signup
- group: operate
  title: ''
  type: Support
  url: https://convert.online/contact
- group: company
  title: ''
  type: AboutUs
  url: https://convert.online/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convert.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convert.online/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/convertonline/
- group: commercial
  href: https://artifacts.apis.io/convert-online/terms/convert-online-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convert-online-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convert-online/privacy/convert-online-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convert-online-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convert-online/eligibility/convert-online-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convert-online-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/convert-online/data-license/convert-online-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convert-online-data-license.yml
created: '2026-11-04'
description: Convert.Online is a SaaS file conversion and compression platform owned and operated by Kefalica DOO, a Serbian software company based in Novi Sad. It converts between 400+ file types (37,000+ format combinations) across images, video, audio, documents, vectors, ebooks, fonts, CAD, archives and OCR in the cloud, auto-deleting files after 24 hours. Developers can use the asynchronous jobs REST API (import, convert, export tasks with webhooks and server-sent events), an API Job Builder, and an MCP server.
image: https://convert.online/images/logo/Logo_192x192.png
json_schemas:
- name: CreateJobRequest
  property_count: 4
  slug: convert-online-create-job-request
- name: Error
  property_count: 2
  slug: convert-online-error
- name: FormatList
  property_count: 4
  slug: convert-online-format-list
- name: Import
  property_count: 2
  slug: convert-online-import
- name: Job
  property_count: 11
  slug: convert-online-job
- name: OptionList
  property_count: 5
  slug: convert-online-option-list
jsonld:
- class_count: 9
  name: Convert Online Context
  property_count: 35
  slug: convert-online-context
layout: provider
mcp_servers:
- description: ''
  name: Convert.Online MCP Server
  slug: mcp-server
modified: '2026-11-04'
name: Convert.Online
nav: Providers
network: true
overview: 'Convert.Online publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalogue API, Downloads API, Imports API, and 1 more. Tagged areas include Company, File Conversion, Document Conversion, Image Conversion, and Video Conversion.


  The Convert.Online catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Convert.Online''s developer surface includes sandbox, authentication, documentation, API reference, tooling, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Convert.Online Plans Pricing
  plan_count: 5
  slug: convert-online-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Convert.Online Rate Limits
  slug: convert-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Convert.Online API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 1
  slug: convert-online-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.24
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Convert.Online Authentication
  slug: convert-online-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Convert.Online Domain Security
  slug: convert-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: convert-online-convert-file-from-url
  slug: convert-online-convert-file-from-url
  url: https://artifacts.apis.io/convert-online/skills/convert-online-convert-file-from-url.md
- name: convert-online-convert-local-file
  slug: convert-online-convert-local-file
  url: https://artifacts.apis.io/convert-online/skills/convert-online-convert-local-file.md
slug: convert-online
tags:
- Company
- File Conversion
- Document Conversion
- Image Conversion
- Video Conversion
- Audio Conversion
- OCR
- MCP
website: https://convert.online/
---
