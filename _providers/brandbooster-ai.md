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
  - scopes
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
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: QuickAds Agentic Access
  operation_count: 16
  slug: brandbooster-ai-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server that combines QuickAds ad research (search ads by brand or keyword, brand snapshots, competitors, ad details, transcripts and creative analysis) with image ad, AI vid
  name: QuickAds MCP Server
  slug: quickads-mcp
- description: 'Research-only remote MCP server for searching and analysing real ads by brand or idea: ad snapshots, competitors, similar ads, ad details, creative breakdowns and transcripts. Requires OAuth sign-in w'
  name: QuickAds Discover MCP Server
  slug: quickads-discover-mcp
- baseURL: https://app.quickads.ai/api/public-docs
  baseurl_source: declared
  description: The Documents API from QuickAds, for documents.
  name: QuickAds Documents API
  slug: brandbooster-ai-documents-api
- baseURL: https://app.quickads.ai/api/public-offers
  baseurl_source: declared
  description: The Offers API from QuickAds, for offers.
  name: QuickAds Offers API
  slug: brandbooster-ai-offers-api
- baseURL: https://app.quickads.ai/api/public-docs
  baseurl_source: declared
  description: The Public Docs API from QuickAds, for public docs.
  name: QuickAds Public Docs API
  slug: brandbooster-ai-public-docs-api
- baseURL: https://app.quickads.ai/api/public-offers
  baseurl_source: declared
  description: The Public Offers API from QuickAds, for public offers.
  name: QuickAds Public Offers API
  slug: brandbooster-ai-public-offers-api
- baseURL: https://app.quickads.ai/api/public-docs
  baseurl_source: declared
  description: The Openapi.json API from QuickAds, for openapi.json.
  name: QuickAds Openapi.json API
  slug: brandbooster-ai-openapi-json-api
artifact_total: 32
common:
- group: build
  href: https://artifacts.apis.io/brandbooster-ai/integrations/brandbooster-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brandbooster-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/brandbooster-ai/agentic-access/brandbooster-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brandbooster-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/brandbooster-ai/rate-limits/brandbooster-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandbooster-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandbooster-ai/plans/brandbooster-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandbooster-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/rules/brandbooster-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/brandbooster-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/json-ld/brandbooster-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brandbooster-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/vocabulary/brandbooster-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brandbooster-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/brandbooster-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/data-model/brandbooster-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brandbooster-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/brandbooster-ai/cli/brandbooster-ai-cli.yml
  title: ''
  type: CLI
  url: cli/brandbooster-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/conventions/brandbooster-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandbooster-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brandbooster-ai/authentication/brandbooster-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandbooster-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandbooster-ai/scopes/brandbooster-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandbooster-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://app.quickads.ai/api-policy.md
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/lifecycle/brandbooster-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandbooster-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/errors/brandbooster-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandbooster-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/errors/brandbooster-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandbooster-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandbooster-ai/conformance/brandbooster-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandbooster-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brandbooster-ai/llms/brandbooster-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandbooster-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/brandbooster-ai/mcp/brandbooster-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/brandbooster-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/brandbooster-ai/mcp/brandbooster-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandbooster-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandbooster-ai/well-known/brandbooster-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandbooster-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/brandbooster-ai/hosts/brandbooster-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandbooster-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/brandbooster-ai/vendors/brandbooster-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandbooster-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/brandbooster-ai/packages/brandbooster-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/brandbooster-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/brandbooster-ai/packages/brandbooster-ai-packages.yml
  title: ''
  type: Packages
  url: packages/brandbooster-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/brandbooster-ai/security/brandbooster-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandbooster-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandbooster.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.quickads.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.quickads.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quickads.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.quickads.ai/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.quickads.ai/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.quickads.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quickads-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quickads.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quickads.ai/terms-of-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.quickads.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.quickads.ai/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://www.quickads.ai/terms-of-use
created: '2026-12-24'
description: QuickAds (quickads.ai) is an AI ad-creative platform and managed creative service run by 88 Ventures US, LLC (Brandbooster Pte Ltd, Singapore), the same company behind the BrandBooster lead-generation agency at brandbooster.ai. It lets marketers research competitor ads across Meta, TikTok, YouTube, Google, LinkedIn and Pinterest and generate image ads, AI video ads, UGC-style avatar videos and storyboards. For developers and AI agents it runs remote MCP servers (QuickAds and QuickAds Discover) on api.brandbooster.ai, which QuickAds describes as its API domain, secured with OAuth 2.1, plus an anonymous documentation MCP and two read-only public REST namespaces on app.quickads.ai (public documentation and the public software-plan catalogue), each with a published OpenAPI 3.1 contract.
image: https://cdn.prod.website-files.com/64b11f315314a4ef84c12744/6a5717cfc9ebaae68623ba2d_newquickadslogo.png
json_schemas:
- name: DocumentList
  property_count: 6
  slug: brandbooster-ai-document-list
- name: DocumentResult
  property_count: 3
  slug: brandbooster-ai-document-result
- name: OfferList
  property_count: 7
  slug: brandbooster-ai-offer-list
- name: OfferResult
  property_count: 4
  slug: brandbooster-ai-offer-result
- name: OpenApiDocument
  property_count: 3
  slug: brandbooster-ai-open-api-document
- name: ServiceIndex
  property_count: 9
  slug: brandbooster-ai-service-index
jsonld:
- class_count: 18
  name: Brandbooster Ai Context
  property_count: 33
  slug: brandbooster-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.brandbooster.ai over streamable HTTP requiring OAuth; 57 tools listed.
  name: QuickAds MCP Server
  slug: quickads
modified: '2026-12-24'
name: QuickAds
nav: Providers
network: true
overview: 'QuickAds publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Documents API, Offers API, Public Docs API, and 4 more. Tagged areas include Company, Advertising, Ad Creative, Generative AI, and Video Ads.


  The QuickAds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuickAds'' developer surface includes CLI, authentication, documentation, pricing, engineering blog, support, and 34 more developer resources.'
plans:
- name: QuickAds Plans Pricing
  plan_count: 12
  slug: brandbooster-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: QuickAds Rate Limits
  slug: brandbooster-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: QuickAds API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 5
  slug: brandbooster-ai-rules
scopes:
- name: QuickAds Scopes
  scope_count: 1
  slug: brandbooster-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    base: 55.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: QuickAds Authentication
  slug: brandbooster-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: QuickAds Domain Security
  slug: brandbooster-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 10
skills:
- name: ad-from-reference-ad
  slug: brandbooster-ai-ad-from-reference-ad
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-ad-from-reference-ad.md
- name: competitor-ad-teardown
  slug: brandbooster-ai-competitor-ad-teardown
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-competitor-ad-teardown.md
- name: image-ad-variations
  slug: brandbooster-ai-image-ad-variations
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-image-ad-variations.md
- name: image-ads-from-product-url
  slug: brandbooster-ai-image-ads-from-product-url
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-image-ads-from-product-url.md
- name: quickads-ad-research
  slug: brandbooster-ai-quickads-ad-research
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-quickads-ad-research.md
- name: quickads-ads-from-product-url
  slug: brandbooster-ai-quickads-ads-from-product-url
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-quickads-ads-from-product-url.md
- name: quickads-weekly-winners
  slug: brandbooster-ai-quickads-weekly-winners
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-quickads-weekly-winners.md
- name: ugc-video-ad
  slug: brandbooster-ai-ugc-video-ad
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-ugc-video-ad.md
- name: video-ad-from-script
  slug: brandbooster-ai-video-ad-from-script
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-video-ad-from-script.md
- name: video-ad-hooks
  slug: brandbooster-ai-video-ad-hooks
  url: https://artifacts.apis.io/brandbooster-ai/skills/brandbooster-ai-video-ad-hooks.md
slug: brandbooster-ai
tags:
- Company
- Advertising
- Ad Creative
- Generative AI
- Video Ads
- Marketing
- MCP
- Ad Intelligence
website: https://brandbooster.ai/
---
