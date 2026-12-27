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
  - sandbox
  trial: false
  try_now: false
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
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 1WorldSync Agentic Access
  operation_count: 3
  slug: 1worldsync-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://content1-api.1worldsync.com
  baseurl_source: declared
  description: The FetchProduct API from 1WorldSync — 3 operation(s) for fetchproduct.
  name: 1WorldSync FetchProduct API
  phrasing_intents:
  - id: fetchItemCountByCriteria
    intent: Count products matching search criteria
    question: How many products match a brand name or GTIN?
  - id: fetchItemByCriteria
    intent: Search and list products
    question: How do I search products by GTIN or UPC?
  - id: fetchHierarchiesByCriteria
    intent: Get item hierarchy details
    question: How do I get the hierarchy details of a product?
  phrasing_ops: 3
  slug: 1worldsync-fetchproduct-api
artifact_total: 9
collections:
- collection_type: open
  name: 1WorldSync Content1 FetchProduct API
  slug: open-1worldsync-fetchproduct-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://1worldsync.com/feed/
- group: other
  href: https://artifacts.apis.io/1worldsync/capabilities/1worldsync-capability-edges.yml
  title: 1WorldSync Business Capability Map
  type: CapabilityMap
  url: capabilities/1worldsync-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/1worldsync/overlays/1worldsync-content1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/1worldsync-content1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/1worldsync/agentic-access/1worldsync-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1worldsync-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/1worldsync/security/1worldsync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1worldsync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1worldsync.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.1worldsync.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.1worldsync.com/read-api-2-0-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://content1-api.1worldsync.com/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.1worldsync.com/register
- group: start
  title: ''
  type: SignUp
  url: https://developer.1worldsync.com/register
- group: operate
  title: ''
  type: Support
  url: https://1worldsync.com/resource-center/support/contact-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.1worldsync.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://1worldsync.com/subscription-plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1worldsync.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1worldsync.com/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/9015441/2sB3BDKBGR
- group: auth
  title: ''
  type: Compliance
  url: https://1worldsync.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://1worldsync.com/security/
- group: auth
  href: https://artifacts.apis.io/1worldsync/authentication/1worldsync-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1worldsync-authentication.yml
- group: build
  href: https://artifacts.apis.io/1worldsync/packages/1worldsync-packages.yml
  title: ''
  type: Packages
  url: packages/1worldsync-packages.yml
- group: design
  href: https://artifacts.apis.io/1worldsync/conventions/1worldsync-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1worldsync-conventions.yml
- group: agent
  href: https://artifacts.apis.io/1worldsync/well-known/1worldsync-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1worldsync-well-known.yml
- group: agent
  href: https://artifacts.apis.io/1worldsync/mcp/1worldsync-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/1worldsync-mcp.yml
- group: agent
  href: https://artifacts.apis.io/1worldsync/llms/1worldsync-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1worldsync-llms.txt
- group: design
  href: https://artifacts.apis.io/1worldsync/conformance/1worldsync-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1worldsync-conformance.yml
- group: design
  href: https://artifacts.apis.io/1worldsync/lifecycle/1worldsync-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1worldsync-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/1worldsync/lifecycle/1worldsync-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/1worldsync-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/1worldsync/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/1worldsync/sandbox/1worldsync-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1worldsync-sandbox.yml
- group: design
  href: https://artifacts.apis.io/1worldsync/errors/1worldsync-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/1worldsync-error-codes.yml
- group: design
  href: https://artifacts.apis.io/1worldsync/data-model/1worldsync-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1worldsync-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/1worldsync/terms/1worldsync-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1worldsync-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1worldsync/privacy/1worldsync-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1worldsync-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1worldsync/compliance/1worldsync-compliance.yml
  title: ''
  type: Attestations
  url: compliance/1worldsync-compliance.yml
- group: other
  href: https://artifacts.apis.io/1worldsync/eligibility/1worldsync-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1worldsync-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/1worldsync/ai-preferences/1worldsync-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/1worldsync-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/1worldsync/data-license/1worldsync-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/1worldsync-data-license.yml
created: '2026-07-17'
description: 1WorldSync is the leading product content network and a GS1-certified GDSN data pool, helping consumer goods brands, manufacturers, and retailers create, manage, syndicate, and verify trusted product content across the digital shelf and the physical supply chain. Its Content1 platform exposes REST APIs for product master data — the Content1 Read API (product search, fetch, count, and hierarchy retrieval), the Item Management Inbound API (add, update, delete, and link items and hierarchies), a Digital Asset Management (DAM) API for images and rich media, and a User Management API (UMA) — all authenticated with HMAC-signed requests using an app_id and a secret key. 1WorldSync serves CPG, grocery, healthcare, foodservice, and DIY sectors and is SOC 2 Type 2 and ISO/IEC 27001:2022 certified.
image: https://1worldsync.com/wp-content/uploads/2024/10/Untitled-design-49.png
layout: provider
modified: '2026-10-06'
name: 1WorldSync
nav: Providers
network: true
overview: '1WorldSync publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: FetchProduct API. Tagged areas include Company, Product Content, GDSN, Data Syndication, and Master Data.


  The 1WorldSync catalog on APIs.io includes 1 Spectral governance ruleset.


  1WorldSync''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, pricing, authentication, and 31 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: 1WorldSync API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: 1worldsync-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/1worldsync/1worldsync-2026-07-25T181115.png
security:
- kind: authentication
  name: 1WorldSync Authentication
  slug: 1worldsync-authentication
  summary_line: hmac · 1 scheme
- kind: domain-security
  name: 1WorldSync Domain Security
  slug: 1worldsync-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: 1WorldSync Trust Center
  slug: 1worldsync-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022
skill_count: 2
skills:
- name: Fetch 1WorldSync product hierarchies
  slug: 1worldsync-fetch-hierarchy
  url: https://artifacts.apis.io/1worldsync/skills/1worldsync-fetch-hierarchy.md
- name: Search 1WorldSync products
  slug: 1worldsync-search-products
  url: https://artifacts.apis.io/1worldsync/skills/1worldsync-search-products.md
slug: 1worldsync
tags:
- Company
- Product Content
- GDSN
- Data Syndication
- Master Data
- Digital Shelf
- Product Information Management
- Consumer Packaged Goods
- Retail
- GS1
website: https://1worldsync.com/
---
