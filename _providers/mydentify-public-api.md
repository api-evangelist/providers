---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Mydentify Public API Agentic Access
  operation_count: 14
  slug: mydentify-public-api-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://mydentify.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Directories API from Mydentify Public API — 2 operation(s) for directories.
  name: Mydentify Public API Directories API
  phrasing_intents:
  - id: getApiDirectoriesBySlugJson
    intent: Get structured data for a directory
    question: Can I fetch the structured JSON record behind a directory slug?
  - id: getDirectoriesBySlugLlmsTxt
    intent: Get the concise Markdown of a directory
    question: Can I get a concise Markdown summary of a directory record?
  phrasing_ops: 2
  slug: mydentify-public-api-directories-api
- baseURL: https://mydentify.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Directories.json API from Mydentify Public API — 1 operation(s) for directories.json.
  name: Mydentify Public API Directories.json API
  phrasing_intents:
  - id: getDirectoriesJson
    intent: Get the public product directory catalog
    question: Where is the full catalog of public product directories?
  phrasing_ops: 1
  slug: mydentify-public-api-directories-json-api
- baseURL: https://mydentify.com
  baseurl_source: spec
  description: The Imports API from Mydentify Public API — 8 operation(s) for imports.
  name: Mydentify Public API Imports API
  phrasing_intents:
  - id: postApiImportsDryRun
    intent: Inspect a product URL for identity and duplicates
    question: How do I check whether a URL already has a product without creating one?
  - id: postApiImports
    intent: Create or reuse a product import
    question: How do I import a product from a URL and reuse an existing product if it matches?
  - id: getApiImportsById
    intent: Get an import's state and duplicate resolution
    question: What state is my product import in, and which evidence candidates were found?
  - id: getApiImportsByIdEvents
    intent: Stream events for a product import
    question: How do I stream the event history of a product import?
  - id: postApiImportsByIdRetry
    intent: Retry a failed product import
    question: How do I retry a product import that failed?
  - id: postApiImportsByIdManualReview
    intent: Send a failed import to editorial review
    question: How do I send a failed product import to editorial review?
  - id: postApiImportsByIdGoals
    intent: Confirm intents and choose a publication path
    question: How do I confirm the evidence-backed intents for a product import?
  - id: postApiImportsByIdVerifyBadge
    intent: Verify the free-product backlink and publish
    question: How do I recheck the required backlink for a free product and publish it?
  phrasing_ops: 8
  slug: mydentify-public-api-imports-api
- baseURL: https://mydentify.com
  baseurl_source: spec
  description: The Leaderboards API from Mydentify Public API — 1 operation(s) for leaderboards.
  name: Mydentify Public API Leaderboards API
  phrasing_intents:
  - id: getApiLeaderboardsBySlugJson
    intent: Get a weekly leaderboard record
    question: What does a weekly leaderboard record contain?
  phrasing_ops: 1
  slug: mydentify-public-api-leaderboards-api
- baseURL: https://mydentify.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Leaderboards.json API from Mydentify Public API — 1 operation(s) for leaderboards.json.
  name: Mydentify Public API Leaderboards.json API
  phrasing_intents:
  - id: getLeaderboardsJson
    intent: Get the current product leaderboard
    question: Which products are leading in real activity and completed results this week?
  phrasing_ops: 1
  slug: mydentify-public-api-leaderboards-json-api
- baseURL: https://mydentify.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Product Categories.json API from Mydentify Public API — 1 operation(s) for product categories.json.
  name: Mydentify Public API Product Categories.json API
  phrasing_intents:
  - id: getProductCategoriesJson
    intent: Get the product category taxonomy
    question: What product categories and directory mappings does Mydentify use?
  phrasing_ops: 1
  slug: mydentify-public-api-product-categories-json-api
artifact_total: 27
collections:
- collection_type: open
  name: Mydentify Public Directories API
  slug: open-mydentify-public-api-directories-api
- collection_type: open
  name: Mydentify Public Directories.json API
  slug: open-mydentify-public-api-directories-json-api
- collection_type: open
  name: Mydentify Public Imports API
  slug: open-mydentify-public-api-imports-api
- collection_type: open
  name: Mydentify Public Leaderboards API
  slug: open-mydentify-public-api-leaderboards-api
- collection_type: open
  name: Mydentify Public Leaderboards.json API
  slug: open-mydentify-public-api-leaderboards-json-api
- collection_type: open
  name: Mydentify Public Product Categories.json API
  slug: open-mydentify-public-api-product-categories-json-api
common:
- group: commercial
  href: https://artifacts.apis.io/mydentify-public-api/plans/mydentify-public-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mydentify-public-api-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mydentify-public-api/mcp/mydentify-public-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mydentify-public-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/mydentify-public-api/overlays/mydentify-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mydentify-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mydentify-public-api/agentic-access/mydentify-public-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mydentify-public-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mydentify-public-api/security/mydentify-public-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydentify-public-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydentify.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mydentify.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mydentify.com/submit.md
- group: start
  title: ''
  type: GettingStarted
  url: https://mydentify.com/submit.md
- group: operate
  title: ''
  type: StatusPage
  url: https://mydentify.com/api/health
- group: commercial
  title: ''
  type: Pricing
  url: https://mydentify.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mydentify.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mydentify.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydentify.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@mydentify.com
- group: company
  title: ''
  type: Blog
  url: https://mydentify.com/articles
- group: company
  title: ''
  type: BlogFeeds
  url: https://mydentify.com/articles/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mitdralla
- group: agent
  href: https://artifacts.apis.io/mydentify-public-api/well-known/mydentify-public-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mydentify-public-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/mydentify-public-api/well-known/mydentify-public-api-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/mydentify-public-api-api-catalog.json
- group: other
  title: ''
  type: ContentSignal
  url: https://mydentify.com/robots.txt
- group: other
  href: https://artifacts.apis.io/mydentify-public-api/well-known/mydentify-public-api-ai.txt
  title: ''
  type: AcceptableUsePolicy
  url: well-known/mydentify-public-api-ai.txt
- group: other
  title: ''
  type: APIsJson
  url: https://mydentify.com/apis.json
- group: agent
  href: https://artifacts.apis.io/mydentify-public-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mydentify-public-api/lifecycle/mydentify-public-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mydentify-public-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mydentify-public-api/conformance/mydentify-public-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mydentify-public-api-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/mydentify-public-api/terms/mydentify-public-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mydentify-public-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mydentify-public-api/privacy/mydentify-public-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mydentify-public-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mydentify-public-api/eligibility/mydentify-public-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mydentify-public-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mydentify-public-api/ai-preferences/mydentify-public-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mydentify-public-api-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mydentify.com/.well-known/agent-skills/index.json
created: '2026-07-27'
description: 'Public, keyless REST API for Mydentify — a permanent product directory with weekly community-signaled product leaderboards. The OpenAPI 3.1 contract covers intent-based product discovery, the curated startup/SaaS/AI directory catalog with Directory Score and link-type metadata, a portable product-category taxonomy mapped to G2/Capterra/Product Hunt, and a diagnostic-first product submission workflow: a non-destructive dry run, an idempotency-keyed durable import with a resumable SSE event stream, an AI-readiness rubric report, duplicate resolution, editorial manual review and backlink-verified publication. Mydentify also ships an unusually complete agent-native discovery surface — an APIs.json index, an RFC 9727 API Catalog, site-wide and per-resource llms.txt, an ai.txt usage policy, robots.txt Content Signals, and three published agentskills.io skills.'
examples:
- key_count: 17
  name: Mydentify Public API Directories Response
  slug: mydentify-public-api-directories-response
- key_count: 5
  name: Mydentify Public API Health Response
  slug: mydentify-public-api-health-response
- key_count: 7
  name: Mydentify Public API Imports Dry Run Response
  slug: mydentify-public-api-imports-dry-run-response
- key_count: 3
  name: Mydentify Public API Product Categories Response
  slug: mydentify-public-api-product-categories-response
finops:
- has_sources: true
  method: derived
  name: Mydentify Public API Finops
  primary_unit: product listing
  service_category: ''
  slug: mydentify-public-api-finops
  template: false
image: https://mydentify.com/favicon.svg
layout: provider
modified: '2026-08-09'
name: Mydentify Public API
nav: Providers
network: true
overview: 'Mydentify Public API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Directories API, Directories.json API, Imports API, and 3 more. Tagged areas include Product Discovery, Startup Directories, Leaderboards, Research, and Software-as-a-Service.


  The Mydentify Public API catalog on APIs.io includes 1 Spectral governance ruleset.


  Mydentify Public API''s developer surface includes documentation, getting-started guide, pricing, signup flow, support, engineering blog, and 25 more developer resources.'
plans:
- name: Mydentify Public API Plans Pricing
  plan_count: 6
  slug: mydentify-public-api-plans-pricing
- name: Mydentify Public API Price Estimates
  plan_count: 0
  slug: mydentify-public-api-price-estimates
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Mydentify Public API API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: mydentify-public-api-rules
score:
  band: developing
  composite: 52.5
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
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.5
  coverage:
    artifact_dirs: 34
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 54.4
    developer_ergonomics: 62.8
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: first-party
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
screenshot: https://apis.io/screenshots/mydentify-public-api/mydentify-public-api-2026-09-02T150703.png
security:
- kind: authentication
  name: Mydentify Public API Authentication
  slug: mydentify-public-api-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Mydentify Public API Domain Security
  slug: mydentify-public-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: submit-to-mydentify
  slug: mydentify-public-api-diagnostic-first
  url: https://artifacts.apis.io/mydentify-public-api/skills/mydentify-public-api-diagnostic-first.md
- name: find-products-by-intent
  slug: mydentify-public-api-find-products-by-intent
  url: https://artifacts.apis.io/mydentify-public-api/skills/mydentify-public-api-find-products-by-intent.md
- name: research-product-directories
  slug: mydentify-public-api-research-product-directories
  url: https://artifacts.apis.io/mydentify-public-api/skills/mydentify-public-api-research-product-directories.md
- name: submit-to-mydentify
  slug: mydentify-public-api-submit-to-mydentify
  url: https://artifacts.apis.io/mydentify-public-api/skills/mydentify-public-api-submit-to-mydentify.md
slug: mydentify-public-api
tags:
- Product Discovery
- Startup Directories
- Leaderboards
- Research
- Software-as-a-Service
- Developer Tools
- Agent-Native
- llms.txt
- Agent Skills
- Directories
website: https://mydentify.com
---
