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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AI Video Check Agentic Access
  operation_count: 3
  slug: aivideocheck-net-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.aivideocheck.net
  baseurl_source: declared
  description: The account API from AI Video Check returns the authenticated account's credit balance and plan details, authenticated with an HTTP bearer API key (avc_live_...).
  name: AI Video Check Account API
  slug: aivideocheck-net-account-api
- baseURL: https://api.aivideocheck.net
  baseurl_source: declared
  description: The checks API from AI Video Check submits a video file or URL for AI-generation detection and retrieves the check result, authenticated with an HTTP bearer API key (avc_live_...).
  name: AI Video Check Checks API
  slug: aivideocheck-net-checks-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/aivideocheck-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aivideocheck-net/agentic-access/aivideocheck-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aivideocheck-net-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://www.aivideocheck.net/legal/terms
- group: operate
  title: ''
  type: Deprecation
  url: https://www.aivideocheck.net/developers#versioning
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/lifecycle/aivideocheck-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aivideocheck-net-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/aivideocheck-net/llms/aivideocheck-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivideocheck-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/aivideocheck-net/well-known/aivideocheck-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aivideocheck-net-security.txt
- group: auth
  href: https://artifacts.apis.io/aivideocheck-net/well-known/aivideocheck-net-aivideocheck-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aivideocheck-net-aivideocheck-security.txt
- group: agent
  href: https://artifacts.apis.io/aivideocheck-net/well-known/aivideocheck-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivideocheck-net-well-known.yml
- group: build
  href: https://artifacts.apis.io/aivideocheck-net/integrations/aivideocheck-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aivideocheck-net-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/aivideocheck-net/security/aivideocheck-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aivideocheck-net-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/aivideocheck-net/rate-limits/aivideocheck-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aivideocheck-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aivideocheck-net/plans/aivideocheck-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aivideocheck-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/rules/aivideocheck-net-rules.yml
  title: ''
  type: Spectral
  url: rules/aivideocheck-net-rules.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/json-ld/aivideocheck-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aivideocheck-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/vocabulary/aivideocheck-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aivideocheck-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/data-model/aivideocheck-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aivideocheck-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/conventions/aivideocheck-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aivideocheck-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/conventions/aivideocheck-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aivideocheck-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aivideocheck-net/authentication/aivideocheck-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aivideocheck-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/errors/aivideocheck-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aivideocheck-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aivideocheck-net/conformance/aivideocheck-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aivideocheck-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aivideocheck-net/mcp/aivideocheck-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aivideocheck-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/aivideocheck-net/hosts/aivideocheck-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aivideocheck-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivideocheck-net/vendors/aivideocheck-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aivideocheck-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aivideocheck.net/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aivideocheck.net/en/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aivideocheck.net/en/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aivideocheck
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.aivideocheck.net/.well-known/security.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.aivideocheck.net/llms.txt
- group: auth
  href: https://artifacts.apis.io/aivideocheck-net/security/aivideocheck-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivideocheck-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivideocheck.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aivideocheck.net/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.aivideocheck.net/en/business
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aivideocheck.net/en/
- group: operate
  title: ''
  type: Support
  url: https://www.aivideocheck.net/en#faq
- group: company
  title: ''
  type: Blog
  url: https://www.aivideocheck.net/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aivideocheck.net/en/tariffs
- group: commercial
  href: https://artifacts.apis.io/aivideocheck-net/terms/aivideocheck-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aivideocheck-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aivideocheck-net/privacy/aivideocheck-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivideocheck-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aivideocheck-net/eligibility/aivideocheck-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aivideocheck-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aivideocheck-net/ai-preferences/aivideocheck-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aivideocheck-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aivideocheck-net/data-license/aivideocheck-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aivideocheck-net-data-license.yml
created: '2026-11-01'
description: AI Video Check is a Ukrainian‑based service that provides an AI‑powered video detection platform. Users can upload a video file or paste a link, and the system instantly evaluates whether the content was generated by artificial intelligence, offering a probability score and detailed analysis of visual and audio components. The service includes free daily checks, credit‑pack purchases, subscription plans, and a public API that enables developers to integrate AI video verification into their own applications, supporting both file uploads and URL inputs for seamless workflow integration.
image: https://www.aivideocheck.net/logo.png
json_schemas:
- name: Account
  property_count: 3
  slug: aivideocheck-net-account
- name: CheckCreated
  property_count: 4
  slug: aivideocheck-net-check-created
- name: Check
  property_count: 6
  slug: aivideocheck-net-check
- name: GetV1ChecksIdResponse
  property_count: 14
  slug: aivideocheck-net-get-v1-checks-id-response
- name: PostV1ChecksRequest
  property_count: 1
  slug: aivideocheck-net-post-v1-checks-request
- name: PostV1ChecksResponse
  property_count: 4
  slug: aivideocheck-net-post-v1-checks-response
jsonld:
- class_count: 3
  name: Aivideocheck Net Context
  property_count: 15
  slug: aivideocheck-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.aivideocheck.net.
  name: AI Video Check MCP Server
  slug: aivideocheck-net-mcp-yml
modified: '2026-12-06'
name: AI Video Check
nav: Providers
network: true
overview: 'AI Video Check publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Checks API. Tagged areas include Artificial Intelligence, Video, Detection, Ukrainian, and Services.


  The AI Video Check catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Video Check''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: AI Video Check Plans Pricing
  plan_count: 7
  slug: aivideocheck-net-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: AI Video Check Rate Limits
  slug: aivideocheck-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AI Video Check API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: aivideocheck-net-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.14
  coverage:
    artifact_dirs: 37
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aivideocheck-net/aivideocheck-net-2026-12-08T191824.png
security:
- kind: authentication
  name: AI Video Check Authentication
  slug: aivideocheck-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Video Check Domain Security
  slug: aivideocheck-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Video Check Vulnerability Disclosure
  slug: aivideocheck-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: aivideocheck-net-start-check-and-fetch
  slug: aivideocheck-net-start-check-and-fetch
  url: https://artifacts.apis.io/aivideocheck-net/skills/aivideocheck-net-start-check-and-fetch.md
slug: aivideocheck-net
tags:
- Artificial Intelligence
- Video
- Detection
- Ukrainian
- Services
website: https://aivideocheck.net/
---
