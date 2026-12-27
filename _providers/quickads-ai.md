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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: QuickAds Agentic Access
  operation_count: 16
  slug: quickads-ai-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- baseURL: https://app.quickads.ai/api/public-docs
  baseurl_source: declared
  description: Read-only, credential-free GET/HEAD API over approved, dated public QuickAds documentation records (product overview, pricing, catalog ads and more), returning source-linked JSON or Markdown with chec
  name: QuickAds Public Documentation API
  slug: public-documentation-api
- baseURL: https://app.quickads.ai/api/public-offers
  baseurl_source: declared
  description: Read-only, credential-free GET/HEAD API over the fixed, dated snapshot of QuickAds published self-serve software plans (Discover, Prime, Scale, Autopilot) with prices, features and source links.
  name: QuickAds Public Software-Plan Catalogue API
  slug: public-software-plan-catalogue-api
- description: 'Remote MCP servers over streamable HTTP with OAuth 2.1 sign-in: QuickAds Discover (ad library research, no credits) and QuickAds (research plus image ads, AI video ads, UGC avatar videos, storyboards '
  name: QuickAds MCP Servers
  slug: quickads-mcp
- description: Credential-free remote MCP server (registry name ai.quickads/docs) that searches and reads the same dated public QuickAds documentation snapshots served by the public documentation REST API.
  name: QuickAds Public Documentation MCP
  slug: public-documentation-mcp
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/quickads-ai/agentic-access/quickads-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quickads-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/quickads-ai/rate-limits/quickads-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quickads-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quickads-ai/plans/quickads-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quickads-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/rules/quickads-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/quickads-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/json-ld/quickads-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quickads-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/quickads-ai/vocabulary/quickads-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quickads-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quickads-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/data-model/quickads-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quickads-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/quickads-ai/changelog/quickads-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quickads-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/conventions/quickads-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quickads-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/quickads-ai/authentication/quickads-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quickads-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quickads-ai/scopes/quickads-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quickads-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://app.quickads.ai/api-policy.md
- group: design
  href: https://artifacts.apis.io/quickads-ai/lifecycle/quickads-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quickads-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/errors/quickads-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/quickads-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/errors/quickads-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quickads-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quickads-ai/conformance/quickads-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quickads-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quickads-ai/llms/quickads-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quickads-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/quickads-ai/mcp/quickads-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/quickads-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/quickads-ai/mcp/quickads-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quickads-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quickads-ai/well-known/quickads-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quickads-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quickads-ai/hosts/quickads-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quickads-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/quickads-ai/integrations/quickads-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quickads-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quickads-ai/vendors/quickads-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quickads-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.quickads.ai/
- group: auth
  href: https://artifacts.apis.io/quickads-ai/security/quickads-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickads-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.quickads.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.quickads.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quickads.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.quickads.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quickads-ai
- group: company
  title: ''
  type: Newsroom
  url: https://www.quickads.ai/media
- group: start
  title: ''
  type: SignUp
  url: https://app.quickads.ai/join-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quickads.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quickads.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.quickads.ai/contact-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.quickads.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.quickads.ai/privacy-policy
created: '2026-12-24'
description: 'QuickAds (quickads.ai, operated by 88 Ventures US, LLC) is an AI ad-creative platform and managed service: an ad library for researching competitor ads across Meta, TikTok, YouTube, Google, LinkedIn, Instagram and Pinterest, AI image and video ad generation, catalog ads, influencer sourcing and campaign management. For developers and AI agents it publishes remote MCP servers (QuickAds Discover for ad research and QuickAds for research plus image and video ad creation, both OAuth over streamable HTTP on api.brandbooster.ai), a public documentation MCP server, and two read-only, credential-free REST APIs with OpenAPI contracts: a public documentation API and a public software-plan catalogue.'
image: https://cdn.prod.website-files.com/64b11f315314a4ef84c12744/6a5717cfc9ebaae68623ba2d_newquickadslogo.png
json_schemas:
- name: DocumentList
  property_count: 6
  slug: quickads-ai-document-list
- name: DocumentResult
  property_count: 3
  slug: quickads-ai-document-result
- name: OfferList
  property_count: 7
  slug: quickads-ai-offer-list
- name: OfferResult
  property_count: 4
  slug: quickads-ai-offer-result
- name: OpenApiDocument
  property_count: 3
  slug: quickads-ai-open-api-document
- name: ServiceIndex
  property_count: 9
  slug: quickads-ai-service-index
jsonld:
- class_count: 18
  name: Quickads Ai Context
  property_count: 33
  slug: quickads-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.brandbooster.ai requiring OAuth; 59 tools listed.
  name: QuickAds MCP servers
  slug: quickads-mcp-servers
modified: '2026-12-24'
name: QuickAds
nav: Providers
network: true
overview: 'QuickAds publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Public Documentation API, Public Software-Plan Catalogue API, and 2 more. Tagged areas include Company, Advertising, Ad Creative, Generative AI, and Marketing.


  The QuickAds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuickAds'' developer surface includes changelog, authentication, documentation, pricing, engineering blog, signup flow, support, and 31 more developer resources.'
plans:
- name: QuickAds Plans Pricing
  plan_count: 14
  slug: quickads-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: QuickAds Rate Limits
  slug: quickads-ai-rate-limits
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
  slug: quickads-ai-rules
scopes:
- name: QuickAds Scopes
  scope_count: 1
  slug: quickads-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 18.4
      score: 35.0
      weight: 0.15
    base: 52.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 39.0
    discoverability: 76.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: QuickAds Authentication
  slug: quickads-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: QuickAds Domain Security
  slug: quickads-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: check-published-plans
  slug: quickads-ai-check-published-plans
  url: https://artifacts.apis.io/quickads-ai/skills/quickads-ai-check-published-plans.md
- name: read-public-docs
  slug: quickads-ai-read-public-docs
  url: https://artifacts.apis.io/quickads-ai/skills/quickads-ai-read-public-docs.md
slug: quickads-ai
tags:
- Company
- Advertising
- Ad Creative
- Generative AI
- Marketing
- MCP
- Video
- Ad Library
website: https://www.quickads.ai/
---
