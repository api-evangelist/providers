---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: legal.ge Public APIs Agentic Access
  operation_count: 9
  slug: legal-ge-public-apis-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://legal.ge
  baseurl_source: spec
  description: Look up services, practice areas and verified specialists on legal.ge.
  name: legal.ge Public APIs Directory API
  phrasing_intents:
  - id: searchServicesAndCategories
    intent: Search the legal service and category taxonomy
    question: Which legal services and categories are published in Georgia?
  - id: searchSpecialistsByName
    intent: Look up legal specialists by name
    question: How do I find a Georgian lawyer by name?
  - id: revealSpecialistContact
    intent: Reveal a specialist's phone or email
    question: How do I get a lawyer's phone number or email?
  phrasing_ops: 3
  slug: legal-ge-public-apis-directory-api
- baseURL: https://legal.ge
  baseurl_source: spec
  description: Map a free-text legal question to practice areas, and optionally to ranked verified specialists.
  name: legal.ge Public APIs Matching API
  phrasing_intents:
  - id: askMatchSpecialists
    intent: Classify a legal question and find matching lawyers
    question: How do I find a verified lawyer who handles family law in a city I name?
  - id: askMatchSpecialistsGet
    intent: Find lawyers who match a legal question
    question: Which lawyers in Tbilisi can answer my question about a contract dispute?
  - id: classifyLegalIntent
    intent: Classify legal text into practice areas
    question: Which legal practice areas does a given text match?
  phrasing_ops: 3
  slug: legal-ge-public-apis-matching-api
- baseURL: https://legal.ge
  baseurl_source: spec
  description: The Law API from legal.ge Public APIs — 3 operation(s) for law.
  name: legal.ge Public APIs Law API
  phrasing_intents:
  - id: searchLaw
    intent: Search the text of Georgian laws
    question: How do I find articles in Georgian laws by keyword?
  - id: getLawArticle
    intent: Read one article of a Georgian law
    question: What does article 5 of a Georgian law say?
  - id: getLawTerm
    intent: Look up a legal term defined in Georgian law
    question: What does a specific legal term mean in Georgian legislation?
  phrasing_ops: 3
  slug: legal-ge-public-apis-law-api
artifact_total: 17
collections:
- collection_type: open
  name: legal.ge Public Directory API
  slug: open-legal-ge-public-apis-directory-api
- collection_type: open
  name: legal.ge Public Matching API
  slug: open-legal-ge-public-apis-matching-api
common:
- group: agent
  href: https://artifacts.apis.io/legal-ge-public-apis/mcp/legal-ge-public-apis-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/legal-ge-public-apis-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/legal-ge-public-apis/plans/legal-ge-public-apis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/legal-ge-public-apis-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.legal.ge/
- group: auth
  href: https://artifacts.apis.io/legal-ge-public-apis/security/legal-ge-public-apis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legal-ge-public-apis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/legal-ge-public-apis/agentic-access/legal-ge-public-apis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/legal-ge-public-apis-agentic-access.yml
- group: docs
  title: llms.txt agent contract
  type: Documentation
  url: https://legal.ge/llms.txt
- group: docs
  title: OpenAPI 3.1 specification
  type: APIReference
  url: https://legal.ge/api/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infolegalge
- group: operate
  title: ''
  type: Support
  url: https://legal.ge/en/contact
- group: company
  title: Legal and economic news
  type: Blog
  url: https://legal.ge/en/news
- group: commercial
  title: Platform pricing (the API itself is free and keyless)
  type: Pricing
  url: https://legal.ge/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://legal.ge/en/register
- group: start
  title: ''
  type: Login
  url: https://legal.ge/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.ge/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.ge/privacy
- group: agent
  href: https://artifacts.apis.io/legal-ge-public-apis/llms/legal-ge-public-apis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legal-ge-public-apis-llms.txt
- group: agent
  href: https://artifacts.apis.io/legal-ge-public-apis/mcp/legal-ge-public-apis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/legal-ge-public-apis-mcp.yml
- group: build
  href: https://artifacts.apis.io/legal-ge-public-apis/mcp/legal-ge-public-apis-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/legal-ge-public-apis-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/legal-ge-public-apis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/legal-ge-public-apis/authentication/legal-ge-public-apis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/legal-ge-public-apis-authentication.yml
- group: design
  href: https://artifacts.apis.io/legal-ge-public-apis/conventions/legal-ge-public-apis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/legal-ge-public-apis-conventions.yml
- group: design
  href: https://artifacts.apis.io/legal-ge-public-apis/errors/legal-ge-public-apis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/legal-ge-public-apis-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/legal-ge-public-apis/rate-limits/legal-ge-public-apis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/legal-ge-public-apis-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/legal-ge-public-apis/data-model/legal-ge-public-apis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/legal-ge-public-apis-data-model.yml
- group: build
  href: https://artifacts.apis.io/legal-ge-public-apis/examples/legal-ge-public-apis-examples.yml
  title: ''
  type: Examples
  url: examples/legal-ge-public-apis-examples.yml
- group: design
  href: https://artifacts.apis.io/legal-ge-public-apis/lifecycle/legal-ge-public-apis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/legal-ge-public-apis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/legal-ge-public-apis/conformance/legal-ge-public-apis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legal-ge-public-apis-conformance.yml
- group: build
  href: https://artifacts.apis.io/legal-ge-public-apis/packages/legal-ge-public-apis-packages.yml
  title: ''
  type: Packages
  url: packages/legal-ge-public-apis-packages.yml
- group: other
  href: https://artifacts.apis.io/legal-ge-public-apis/overlays/legal-ge-public-apis-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/legal-ge-public-apis-openapi-overlay.yaml
- group: other
  title: Provider-published APIs.json 0.19 index
  type: APIsJSON
  url: https://legal.ge/apis.json
- group: commercial
  href: https://artifacts.apis.io/legal-ge-public-apis/terms/legal-ge-public-apis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/legal-ge-public-apis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/legal-ge-public-apis/privacy/legal-ge-public-apis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/legal-ge-public-apis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/legal-ge-public-apis/eligibility/legal-ge-public-apis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/legal-ge-public-apis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/legal-ge-public-apis/ai-preferences/legal-ge-public-apis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/legal-ge-public-apis-ai-preferences.yml
created: '2026-08-09'
description: 'Georgia''s (the country''s) legal marketplace, exposing a public, keyless, read-only REST API that turns a natural-language description of a legal problem into matched practice areas and a ranked list of verified specialists — lawyers, law firms, accountants, tax consultants, mediators and enforcement agents — each with a canonical, locale-prefixed profile URL. The surface is deliberately agent-first: an OpenAPI 3.1 contract at /api/openapi.json, an APIs.json 0.19 index at /apis.json, an llms.txt trust contract at /llms.txt, a robots.txt that names and allows eleven AI crawlers on the public API paths, and an installable MCP server (@legalge/mcp, MIT) exposing find_legal_specialists and classify_legal_intent to Claude Desktop, Cursor and any MCP-aware client. Trilingual across Georgian, English and Russian; every specialist returned is verification-checked, and contact details are opt-in only.'
examples:
- key_count: 4
  name: legal.ge Public APIs Classify Response
  slug: legal-ge-public-apis-classify-response
finops:
- has_sources: true
  method: derived
  name: legal.ge Public APIs Finops
  primary_unit: profile
  service_category: ''
  slug: legal-ge-public-apis-finops
  template: false
image: https://legal.ge/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 2 tools listed.
  name: legal.ge Public APIs MCP Server
  slug: legalge-mcp
modified: '2026-08-09'
name: legal.ge Public APIs
nav: Providers
network: true
overview: 'legal.ge Public APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Directory API, Matching API, and Law API. Tagged areas include Legal, Law, Legal Services, Directory, and Georgia.


  The legal.ge Public APIs catalog on APIs.io includes 1 Spectral governance ruleset.


  legal.ge Public APIs'' developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: legal.ge Public APIs Plans Pricing
  plan_count: 10
  slug: legal-ge-public-apis-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: legal.ge Public APIs Rate Limits
  slug: legal-ge-public-apis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: legal.ge Public APIs API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 1
  slug: legal-ge-public-apis-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 36
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 36.6
    discoverability: 73.3
    operational_transparency: 33.3
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/legal-ge-public-apis/legal-ge-public-apis-2026-08-17T081028.png
security:
- kind: authentication
  name: legal.ge Public APIs Authentication
  slug: legal-ge-public-apis-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: legal.ge Public APIs Domain Security
  slug: legal-ge-public-apis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Classify a legal question into Georgian practice areas
  slug: legal-ge-public-apis-classify-a-legal-question
  url: https://artifacts.apis.io/legal-ge-public-apis/skills/legal-ge-public-apis-classify-a-legal-question.md
- name: Find a verified legal specialist in Georgia
  slug: legal-ge-public-apis-find-a-verified-specialist
  url: https://artifacts.apis.io/legal-ge-public-apis/skills/legal-ge-public-apis-find-a-verified-specialist.md
- name: Look up a specialist by name and reveal a contact field
  slug: legal-ge-public-apis-look-up-a-specialist-by-name
  url: https://artifacts.apis.io/legal-ge-public-apis/skills/legal-ge-public-apis-look-up-a-specialist-by-name.md
slug: legal-ge-public-apis
tags:
- Legal
- Law
- Legal Services
- Directory
- Georgia
- AI Agents
- MCP
- Specialists
- Professional Services
- Marketplace
- Multilingual
- Legal Tech
website: https://www.legal.ge/
---
