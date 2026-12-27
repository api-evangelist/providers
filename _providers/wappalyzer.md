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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Wappalyzer Agentic Access
  operation_count: 13
  slug: wappalyzer-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 2
apis:
- description: Analyze a single website URL for technology stack detection, returning a detailed breakdown of all identified technologies, frameworks, and platforms.
  name: Wappalyzer Analyze API
  slug: wappalyzer-analyze-api
- description: Deep crawl API that indexes multiple pages of a website to build a comprehensive technology profile, supporting asynchronous callbacks for results delivery.
  name: Wappalyzer Crawl API
  slug: wappalyzer-crawl-api
- description: Bulk access to pre-built technographic datasets covering technology installations across millions of websites, suitable for market research and lead list generation.
  name: Wappalyzer Dataset API
  slug: wappalyzer-dataset-api
- baseURL: https://api.wappalyzer.com/v2
  baseurl_source: declared
  conformant_ops: 3
  description: The four anonymous, unauthenticated technology and category reference endpoints on the v2 host — the technology directory (7,281 entries), a single technology profile, the category directory (106 entr
  name: Wappalyzer Metadata API
  phrasing_intents:
  - id: listTechnologies
    intent: List every technology Wappalyzer can detect
    question: Which technologies can Wappalyzer detect?
  - id: getTechnology
    intent: Get the profile of one technology
    question: How widely adopted is a particular technology, and in which countries?
  - id: listCategories
    intent: List all technology categories
    question: What categories are technologies grouped into?
  - id: getCategory
    intent: Get a category and the technologies in it
    question: Which technologies belong to a specific category?
  phrasing_ops: 4
  slug: wappalyzer-metadata-api
- description: First-party hosted Model Context Protocol server at https://mcp.wappalyzer.com/mcp — remote Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration, exposing three read-only tools and fou
  name: Wappalyzer MCP Server
  slug: wappalyzer-mcp
- baseURL: https://api.wappalyzer.com
  baseurl_source: declared
  description: Shared authentication, billing, and response conventions.
  name: Wappalyzer Basics API
  phrasing_intents:
  - id: getCreditBalance
    intent: Check remaining API credit balance
    question: How many Wappalyzer credits do I have left on my account?
  phrasing_ops: 1
  slug: wappalyzer-basics-api
- baseURL: https://api.wappalyzer.com
  baseurl_source: declared
  description: Lead list creation, pricing, and download lifecycle.
  name: Wappalyzer Lists API
  phrasing_intents:
  - id: listLeadLists
    intent: List the lead lists I have created
    question: Which lead lists have I already created?
  - id: createLeadList
    intent: Build a new lead list of websites by technology
    question: How do I build a list of websites that use a particular technology?
  - id: getLeadList
    intent: Fetch one lead list and its status
    question: Is my lead list ready yet?
  - id: finalizeLeadList
    intent: Spend credits to finalize a ready lead list
    question: How do I pay credits to unlock a lead list once it's ready?
  - id: deleteLeadList
    intent: Delete a lead list
    question: Can I remove a lead list I no longer need?
  phrasing_ops: 5
  slug: wappalyzer-lists-api
- baseURL: https://api.wappalyzer.com
  baseurl_source: declared
  description: Website technology lookup and asynchronous crawl callbacks.
  name: Wappalyzer Lookup API
  phrasing_intents:
  - id: lookupWebsites
    intent: Look up the technologies a website uses
    question: What technologies is a given website built with?
  phrasing_ops: 1
  slug: wappalyzer-lookup-api
- baseURL: https://api.wappalyzer.com
  baseurl_source: declared
  description: Dataset-backed website-serving subdomain discovery.
  name: Wappalyzer Subdomains API
  phrasing_intents:
  - id: lookupSubdomains
    intent: Discover subdomains that serve websites
    question: Which subdomains of a domain are serving websites?
  phrasing_ops: 1
  slug: wappalyzer-subdomains-api
- baseURL: https://api.wappalyzer.com
  baseurl_source: declared
  description: Email verification and deliverability checks.
  name: Wappalyzer Verify API
  phrasing_intents:
  - id: verifyEmail
    intent: Verify an email address
    question: Is this email address valid and deliverable?
  phrasing_ops: 1
  slug: wappalyzer-verify-api
artifact_total: 36
asyncapis:
- description: ''
  name: Wappalyzer Webhooks
  slug: wappalyzer-webhooks
collections:
- collection_type: open
  name: Wappalyzer Public Basics API
  slug: open-wappalyzer-basics-api
- collection_type: open
  name: Wappalyzer Public Basics Lists API
  slug: open-wappalyzer-lists-api
- collection_type: open
  name: Wappalyzer Public Basics Lookup API
  slug: open-wappalyzer-lookup-api
- collection_type: open
  name: Wappalyzer Public Basics Subdomains API
  slug: open-wappalyzer-subdomains-api
- collection_type: open
  name: Wappalyzer Public Basics Verify API
  slug: open-wappalyzer-verify-api
common:
- group: other
  href: https://artifacts.apis.io/wappalyzer/capabilities/wappalyzer-capability-edges.yml
  title: Wappalyzer Business Capability Map
  type: CapabilityMap
  url: capabilities/wappalyzer-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/wappalyzer/mcp/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/wappalyzer/agentic-access/wappalyzer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wappalyzer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wappalyzer/security/wappalyzer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wappalyzer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wappalyzer/authentication/wappalyzer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wappalyzer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wappalyzer/security/wappalyzer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wappalyzer-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://api.wappalyzer.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/wappalyzer/well-known/wappalyzer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wappalyzer-security.txt
- group: agent
  href: https://artifacts.apis.io/wappalyzer/well-known/wappalyzer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wappalyzer-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.wappalyzer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wappalyzer.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wappalyzer.com/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.wappalyzer.com/docs/api/v2/basics/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wappalyzer.com/docs/api/v2/basics/
- group: docs
  title: ''
  type: OpenAPI
  url: https://www.wappalyzer.com/openapi/v2-public.yaml
- group: agent
  href: https://artifacts.apis.io/wappalyzer/mcp/wappalyzer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wappalyzer-mcp.yml
- group: build
  href: https://artifacts.apis.io/wappalyzer/mcp/wappalyzer-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wappalyzer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wappalyzer/llms/wappalyzer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wappalyzer-llms.txt
- group: agent
  href: https://artifacts.apis.io/wappalyzer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/asyncapi/wappalyzer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wappalyzer-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/conventions/wappalyzer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wappalyzer-conventions.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/errors/wappalyzer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wappalyzer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/data-model/wappalyzer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wappalyzer-data-model.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/lifecycle/wappalyzer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wappalyzer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/conformance/wappalyzer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wappalyzer-conformance.yml
- group: build
  href: https://artifacts.apis.io/wappalyzer/packages/wappalyzer-packages.yml
  title: ''
  type: Packages
  url: packages/wappalyzer-packages.yml
- group: other
  href: https://artifacts.apis.io/wappalyzer/overlays/wappalyzer-v2-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wappalyzer-v2-public-overlay.yaml
- group: design
  href: https://artifacts.apis.io/wappalyzer/vocabulary/wappalyzer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wappalyzer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/rules/wappalyzer-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/wappalyzer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wappalyzer/json-ld/wappalyzer-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/wappalyzer-context.jsonld
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wappalyzer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/wappalyzer/mcp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wappalyzer
- group: other
  title: ''
  type: X
  url: https://twitter.com/Wappalyzer
- group: company
  title: ''
  type: Blog
  url: https://www.wappalyzer.com/articles/
- group: operate
  title: ''
  type: Support
  url: https://www.wappalyzer.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.wappalyzer.com/faq/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wappalyzer.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.wappalyzer.com/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wappalyzer.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wappalyzer.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wappalyzer.com/
- group: commercial
  href: https://artifacts.apis.io/wappalyzer/plans/wappalyzer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wappalyzer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wappalyzer/rate-limits/wappalyzer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wappalyzer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wappalyzer/finops/wappalyzer-finops.yml
  title: ''
  type: FinOps
  url: finops/wappalyzer-finops.yml
- group: commercial
  href: https://artifacts.apis.io/wappalyzer/terms/wappalyzer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wappalyzer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wappalyzer/privacy/wappalyzer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wappalyzer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wappalyzer/eligibility/wappalyzer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wappalyzer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wappalyzer/data-license/wappalyzer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wappalyzer-data-license.yml
created: '2026-06-13'
description: Technology detection REST API for identifying software, frameworks, CMS platforms, analytics tools, and other technologies used on any website. Provides programmatic access to technographic data via lookup, analyze, crawl, and dataset endpoints using a credit-based model.
examples:
- key_count: 3
  name: Wappalyzer Create List Example
  slug: wappalyzer-create-list-example
- key_count: 12
  name: Wappalyzer Verify Example
  slug: wappalyzer-verify-example
finops:
- has_sources: true
  method: derived
  name: Wappalyzer Finops
  primary_unit: subscription
  service_category: ''
  slug: wappalyzer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wappalyzer.png
json_schemas:
- name: LookupResponse
  property_count: 0
  slug: wappalyzer-lookup-response
- name: Technology
  property_count: 7
  slug: wappalyzer-technology
- name: VerifyResult
  property_count: 12
  slug: wappalyzer-verify-result
jsonld:
- class_count: 7
  name: Wappalyzer Context
  property_count: 44
  slug: wappalyzer-context
layout: provider
mcp_servers:
- description: 'Wappalyzer ships two first-party MCP servers: a hosted remote Streamable-HTTP server at https://mcp.wappalyzer.com/mcp secured with OAuth 2.1 (the API key is resolved server-side from the signed-in Wa'
  name: Wappalyzer MCP Server
  slug: wappalyzer
modified: '2026-08-14'
name: Wappalyzer
nav: Providers
network: true
overview: 'Wappalyzer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Metadata API, Basics API, Lists API, and 7 more. Tagged areas include Technology Detection, Technographics, Website Analysis, CMS Detection, and Framework Detection.


  The Wappalyzer catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wappalyzer''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 42 more developer resources.'
plans:
- name: Wappalyzer Plans Pricing
  plan_count: 4
  slug: wappalyzer-plans-pricing
- name: Wappalyzer Price Estimates
  plan_count: 0
  slug: wappalyzer-price-estimates
random_paper: 23
rate_limits:
- limit_count: 5
  name: Wappalyzer Rate Limits
  slug: wappalyzer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Wappalyzer — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: wappalyzer-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.37
  coverage:
    artifact_dirs: 40
    catalog_earned: 88.2
    catalog_earned_first_party: 24.0
    catalog_gap: 26.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 28.0
    contract_quality: 81.0
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 59.5
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wappalyzer/wappalyzer-2026-06-20T201222.png
security:
- kind: authentication
  name: Wappalyzer Authentication
  slug: wappalyzer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wappalyzer Domain Security
  slug: wappalyzer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wappalyzer Vulnerability Disclosure
  slug: wappalyzer-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Build and finalize a technographic lead list
  slug: wappalyzer-build-lead-list
  url: https://artifacts.apis.io/wappalyzer/skills/wappalyzer-build-lead-list.md
- name: Profile a domain's subdomains and verify contact emails
  slug: wappalyzer-domain-recon
  url: https://artifacts.apis.io/wappalyzer/skills/wappalyzer-domain-recon.md
- name: Browse the technology and category directory without an API key
  slug: wappalyzer-technology-directory
  url: https://artifacts.apis.io/wappalyzer/skills/wappalyzer-technology-directory.md
- name: Look up the technology stack of a website
  slug: wappalyzer-technology-lookup
  url: https://artifacts.apis.io/wappalyzer/skills/wappalyzer-technology-lookup.md
slug: wappalyzer
tags:
- Technology Detection
- Technographics
- Website Analysis
- CMS Detection
- Framework Detection
- Lead Enrichment
- Sales Intelligence
- Subdomain Discovery
- Email Verification
- Market Research
- Data Enrichment
website: https://www.wappalyzer.com/
---
