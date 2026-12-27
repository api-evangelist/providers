---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: igli.app Agentic Access
  operation_count: 5
  slug: igli-app-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.igli.app/api/v1
  baseurl_source: declared
  description: Convert carousel posts, one at a time or in batches, and read the results.
  name: igli.app Conversions API
  slug: igli-app-conversions-api
- baseURL: https://www.igli.app/api/v1
  baseurl_source: declared
  description: 'Team-plan betas for whole profiles. Not open yet: both answer 501 BETA_NOT_LIVE.'
  name: igli.app Profiles API
  slug: igli-app-profiles-api
- baseURL: https://www.igli.app/api/v1
  baseurl_source: declared
  description: Events igli sends to your webhook_url.
  name: igli.app Webhooks API
  slug: igli-app-webhooks-api
- description: First-party remote MCP server (Streamable HTTP) that lets agents extract slide text, make PDFs and read conversion results from public Instagram carousels, authenticated with the igli API key as a Bea
  name: igli MCP Server
  slug: igli-app-mcp-server
artifact_total: 17
asyncapis:
- description: ''
  name: Igli App Webhooks
  slug: igli-app-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/igli-app/agentic-access/igli-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/igli-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/igli-app/rules/igli-app-rules.yml
  title: ''
  type: Spectral
  url: rules/igli-app-rules.yml
- group: design
  href: https://artifacts.apis.io/igli-app/json-ld/igli-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/igli-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/igli-app/vocabulary/igli-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/igli-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/igli-app/asyncapi/igli-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/igli-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/igli-app/data-model/igli-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/igli-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/igli-app/errors/igli-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/igli-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/igli-app/conformance/igli-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/igli-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/igli-app/llms/igli-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igli-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/igli-app/well-known/igli-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/igli-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/igli-app/hosts/igli-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/igli-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/igli-app/vendors/igli-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/igli-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.igli.app/blog/instagram-carousel-mcp-server-setup
- group: auth
  href: https://artifacts.apis.io/igli-app/authentication/igli-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/igli-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/igli-app/security/igli-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igli-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.igli.app
- group: docs
  title: ''
  type: Documentation
  url: https://www.igli.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.igli.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.igli.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.igli.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.igli.app/terms
- group: operate
  title: ''
  type: Support
  url: https://www.igli.app/faq
created: '2026-12-16'
description: igli.app provides a free tool that converts Instagram carousel posts into LinkedIn‑ready PDFs. Users paste a public Instagram carousel URL, and the service extracts slide text, captions, and post metadata, optionally generating a PDF of the carousel. It targets creators, coaches, and consultants who want to repurpose Instagram content for LinkedIn without manual re‑formatting. The platform operates without requiring sign‑up or accounts, offering a freemium model with optional paid features for higher usage.
image: https://www.igli.app/opengraph-image
json_schemas:
- name: BatchAccepted
  property_count: 1
  slug: igli-app-batch-accepted
- name: CarouselResult
  property_count: 8
  slug: igli-app-carousel-result
- name: Conversion
  property_count: 6
  slug: igli-app-conversion
- name: CreateBatchRequest
  property_count: 4
  slug: igli-app-create-batch-request
- name: CreateConversionRequest
  property_count: 4
  slug: igli-app-create-conversion-request
- name: ProfileExtractionRequest
  property_count: 2
  slug: igli-app-profile-extraction-request
jsonld:
- class_count: 24
  name: Igli App Context
  property_count: 31
  slug: igli-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.igli.app requiring an API key; 7 tools listed.
  name: igli MCP server
  slug: igli-mcp-server
modified: '2026-12-21'
name: igli.app
nav: Providers
network: true
overview: 'igli.app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Conversions API, Profiles API, Webhooks API, and 1 more. Tagged areas include Content Conversion, Instagram, and LinkedIn.


  The igli.app catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  igli.app''s developer surface includes getting-started guide, authentication, documentation, pricing, engineering blog, support, and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: igli.app API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 2
  slug: igli-app-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.56
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: igli.app Authentication
  slug: igli-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: igli.app Domain Security
  slug: igli-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: igli-app
tags:
- Content Conversion
- Instagram
- LinkedIn
website: https://www.igli.app
---
