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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: ColoringBookify Agentic Access
  operation_count: 34
  slug: coloringbookify-com-agentic-access
  summary_line: 34 operations · 21 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI agents act for a signed-in user to manage characters, books and pages. It uses browser-based OAuth instead of API keys and is available to active Busin
  name: ColoringBookify MCP Server
  slug: coloringbookify-mcp
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Account API from ColoringBookify — 1 operation(s) for account.
  name: ColoringBookify Account API
  slug: coloringbookify-com-account-api
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Books API from ColoringBookify — 7 operation(s) for books.
  name: ColoringBookify Books API
  slug: coloringbookify-com-books-api
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Characters API from ColoringBookify — 5 operation(s) for characters.
  name: ColoringBookify Characters API
  slug: coloringbookify-com-characters-api
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Operations API from ColoringBookify — 2 operation(s) for operations.
  name: ColoringBookify Operations API
  slug: coloringbookify-com-operations-api
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Pages API from ColoringBookify — 8 operation(s) for pages.
  name: ColoringBookify Pages API
  slug: coloringbookify-com-pages-api
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Planning API from ColoringBookify — 1 operation(s) for planning.
  name: ColoringBookify Planning API
  slug: coloringbookify-com-planning-api
- baseURL: https://coloringbookify.com
  baseurl_source: declared
  description: The Print API from ColoringBookify — 2 operation(s) for print.
  name: ColoringBookify Print API
  slug: coloringbookify-com-print-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/coloringbookify-com/capabilities/coloringbookify-com-capability-edges.yml
  title: ColoringBookify Business Capability Map
  type: CapabilityMap
  url: capabilities/coloringbookify-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coloringbookify-com/agentic-access/coloringbookify-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coloringbookify-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coloringbookify-com/rate-limits/coloringbookify-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coloringbookify-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coloringbookify-com/plans/coloringbookify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coloringbookify-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/rules/coloringbookify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coloringbookify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/json-ld/coloringbookify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coloringbookify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/vocabulary/coloringbookify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coloringbookify-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coloringbookify-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/data-model/coloringbookify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coloringbookify-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/conventions/coloringbookify-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coloringbookify-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/conventions/coloringbookify-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coloringbookify-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/lifecycle/coloringbookify-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coloringbookify-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/errors/coloringbookify-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coloringbookify-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coloringbookify-com/conformance/coloringbookify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coloringbookify-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coloringbookify-com/overlays/coloringbookify-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coloringbookify-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coloringbookify-com/llms/coloringbookify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coloringbookify-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coloringbookify-com/mcp/coloringbookify-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coloringbookify-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coloringbookify-com/well-known/coloringbookify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coloringbookify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coloringbookify-com/hosts/coloringbookify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coloringbookify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coloringbookify-com/vendors/coloringbookify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coloringbookify-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coloringbookify-com/authentication/coloringbookify-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coloringbookify-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coloringbookify-com/security/coloringbookify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coloringbookify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coloringbookify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coloringbookify.com/api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://coloringbookify.com/#pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coloringbookify.com/
- group: operate
  title: ''
  type: Support
  url: mailto:contact@coloringbookify.com
- group: start
  title: ''
  type: SignUp
  url: https://coloringbookify.com/registration/new
- group: start
  title: ''
  type: Login
  url: https://coloringbookify.com/session/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coloringbookify.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coloringbookify.com/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://coloringbookify.com/refunds
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coloringbookify
- group: other
  title: ''
  type: Pinterest
  url: https://www.pinterest.com/coloringbookify/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@coloringbookify
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/people/Coloring-Bookify/61575495602114/
- group: commercial
  href: https://artifacts.apis.io/coloringbookify-com/terms/coloringbookify-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coloringbookify-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coloringbookify-com/privacy/coloringbookify-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coloringbookify-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coloringbookify-com/eligibility/coloringbookify-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coloringbookify-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coloringbookify-com/ai-preferences/coloringbookify-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coloringbookify-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coloringbookify-com/data-license/coloringbookify-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coloringbookify-com-data-license.yml
created: '2026-11-04'
description: ColoringBookify is an AI coloring book maker and printable PDF generator that creates complete coloring books from text prompts or photos, including consistent characters across scenes, coloring pages, covers, intro and special pages, and print-ready PDF exports (with a KDP publishing workflow). It offers a versioned REST API (https://coloringbookify.com/api/v1) and an agent-ready MCP server for managing reusable characters, books and standalone pages, available with active Business plans, and is also listed as an app in ChatGPT.
image: https://coloringbookify.com/og-image.jpg
json_schemas:
- name: AccountEnvelope
  property_count: 1
  slug: coloringbookify-com-account-envelope
- name: BookCreateInput
  property_count: 1
  slug: coloringbookify-com-book-create-input
- name: BookPlanEnvelope
  property_count: 1
  slug: coloringbookify-com-book-plan-envelope
- name: BookPlanInput
  property_count: 1
  slug: coloringbookify-com-book-plan-input
- name: CharacterEnvelope
  property_count: 1
  slug: coloringbookify-com-character-envelope
- name: CharacterGenerationInput
  property_count: 1
  slug: coloringbookify-com-character-generation-input
- name: CharacterListEnvelope
  property_count: 2
  slug: coloringbookify-com-character-list-envelope
- name: CharacterUpdateInput
  property_count: 1
  slug: coloringbookify-com-character-update-input
- name: FinishedPageImportInput
  property_count: 1
  slug: coloringbookify-com-finished-page-import-input
- name: OperationEnvelope
  property_count: 1
  slug: coloringbookify-com-operation-envelope
- name: OperationListEnvelope
  property_count: 2
  slug: coloringbookify-com-operation-list-envelope
- name: PageCreateInput
  property_count: 1
  slug: coloringbookify-com-page-create-input
- name: PrintFormatListEnvelope
  property_count: 2
  slug: coloringbookify-com-print-format-list-envelope
jsonld:
- class_count: 28
  name: Coloringbookify Com Context
  property_count: 48
  slug: coloringbookify-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) that lets AI agents plan, generate, organize and download coloring books for a signed-in ColoringBookify account. OAuth (browser sign-in and consent) inste
  name: ColoringBookify MCP Server
  slug: coloringbookify-mcp-server
modified: '2026-11-04'
name: ColoringBookify
nav: Providers
network: true
overview: 'ColoringBookify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Books API, Characters API, and 5 more. Tagged areas include Company, Artificial Intelligence, Coloring Books, Image Generation, and PDF Generation.


  The ColoringBookify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ColoringBookify''s developer surface includes authentication, documentation, pricing, support, signup flow, and 36 more developer resources.'
plans:
- name: ColoringBookify Plans Pricing
  plan_count: 4
  slug: coloringbookify-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: ColoringBookify Rate Limits
  slug: coloringbookify-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ColoringBookify API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 3
  slug: coloringbookify-com-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.09
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ColoringBookify Authentication
  slug: coloringbookify-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ColoringBookify Domain Security
  slug: coloringbookify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-coloring-book
  slug: coloringbookify-com-create-coloring-book
  url: https://artifacts.apis.io/coloringbookify-com/skills/coloringbookify-com-create-coloring-book.md
- name: create-coloring-page
  slug: coloringbookify-com-create-coloring-page
  url: https://artifacts.apis.io/coloringbookify-com/skills/coloringbookify-com-create-coloring-page.md
- name: import-and-arrange-pages
  slug: coloringbookify-com-import-and-arrange-pages
  url: https://artifacts.apis.io/coloringbookify-com/skills/coloringbookify-com-import-and-arrange-pages.md
- name: manage-reusable-characters
  slug: coloringbookify-com-manage-reusable-characters
  url: https://artifacts.apis.io/coloringbookify-com/skills/coloringbookify-com-manage-reusable-characters.md
slug: coloringbookify-com
tags:
- Company
- Artificial Intelligence
- Coloring Books
- Image Generation
- PDF Generation
- Printing
- Publishing
- MCP
website: https://coloringbookify.com/
---
