---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cofactr Agentic Access
  operation_count: 3
  slug: cofactr-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: 'REST API for the Cofactr platform: BOMs, purchase orders, kits, invoices, and inventory, scoped per organization via org_id, with outbound webhooks for created/updated events.'
  name: Cofactr Platform API
  slug: cofactr-platform-api
- baseURL: https://graph.cofactr.com
  baseurl_source: declared
  description: Execute multiple product queries in a single request. Each batch member is an operation against the products API expressed as a relative URL; members are fulfilled concurrently and returned in order.
  name: Cofactr Batch API
  phrasing_intents:
  - id: batchProducts
    intent: Run several product queries in one request
    question: Can I send many product queries in a single request?
  phrasing_ops: 1
  slug: cofactr-batch-api
- baseURL: https://graph.cofactr.com
  baseurl_source: declared
  description: Search, view, and autocomplete electronic component products. Every product is a unique combination of manufacturer (`mfr`) and manufacturer part number (`mpn`), identified by a Cofactr ID (CPID). Pro
  name: Cofactr Products API
  phrasing_intents:
  - id: listProducts
    intent: Search electronic component products
    question: How do I find a chip by its manufacturer part number?
  - id: getProduct
    intent: View one product
    question: How do I look up a single product by its ID?
  phrasing_ops: 2
  slug: cofactr-products-api
arazzos:
- description: Search the Cofactr Knowledge Graph for a part, then view its full detail.
  name: Cofactr — search and view a component
  slug: cofactr-search-and-view-product
artifact_total: 15
asyncapis:
- description: ''
  name: Cofactr Platform Webhooks
  slug: cofactr-platform-webhooks
collections:
- collection_type: open
  name: Cofactr Knowledge Graph batch API
  slug: open-cofactr-batch-api
- collection_type: open
  name: Cofactr Knowledge Graph batch products API
  slug: open-cofactr-products-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.cofactr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cofactr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.cofactr.com/collections/5590442793-developer_resources
- group: docs
  title: ''
  type: APIReference
  url: https://graph.cofactr.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://support.cofactr.com/articles/8047618750-developer-center
- group: operate
  title: ''
  type: Support
  url: https://support.cofactr.com/
- group: start
  title: ''
  type: SignUp
  url: https://platform.cofactr.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cofactr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cofactr.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cofactr
- group: auth
  href: https://artifacts.apis.io/cofactr/authentication/cofactr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cofactr-authentication.yml
- group: other
  href: https://artifacts.apis.io/cofactr/overlays/cofactr-knowledge-graph-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cofactr-knowledge-graph-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cofactr/packages/cofactr-packages.yml
  title: ''
  type: Packages
  url: packages/cofactr-packages.yml
- group: build
  href: https://artifacts.apis.io/cofactr/packages/cofactr-packages.yml
  title: ''
  type: SDKs
  url: packages/cofactr-packages.yml
- group: design
  href: https://artifacts.apis.io/cofactr/asyncapi/cofactr-platform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cofactr-platform-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cofactr/mcp/cofactr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cofactr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cofactr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cofactr/llms/cofactr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cofactr-llms.txt
- group: design
  href: https://artifacts.apis.io/cofactr/errors/cofactr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cofactr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cofactr/conventions/cofactr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cofactr-conventions.yml
- group: design
  href: https://artifacts.apis.io/cofactr/lifecycle/cofactr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cofactr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cofactr/rate-limits/cofactr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cofactr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cofactr/conformance/cofactr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cofactr-conformance.yml
- group: design
  href: https://artifacts.apis.io/cofactr/data-model/cofactr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cofactr-data-model.yml
- group: start
  href: https://artifacts.apis.io/cofactr/sandbox/cofactr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cofactr-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cofactr/arazzo/cofactr-search-and-view-product.yml
  title: Cofactr — search and view a component
  type: Arazzo
  url: arazzo/cofactr-search-and-view-product.yml
- group: agent
  href: https://artifacts.apis.io/cofactr/agentic-access/cofactr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cofactr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cofactr/security/cofactr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofactr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cofactr/security/cofactr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cofactr-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cofactr.com/cofactrs-bug-bounty
- group: commercial
  href: https://artifacts.apis.io/cofactr/terms/cofactr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cofactr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cofactr/privacy/cofactr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cofactr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cofactr/eligibility/cofactr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cofactr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cofactr/ai-preferences/cofactr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cofactr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cofactr/data-license/cofactr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cofactr-data-license.yml
created: '2026-07-17'
description: 'Cofactr provides electronics supply chain infrastructure for hardware manufacturers — component intelligence, procurement execution, and ITAR-registered warehousing and kitting — so teams avoid shortages and production delays with full traceability. Its developer surface exposes two REST APIs: the Knowledge Graph (Component Cloud) API for searching parts, offers, pricing, and specs, and the Platform API for BOMs, purchase orders, kits, invoices, and inventory, plus outbound webhooks and integrations with NetSuite, SAP, Arena, Altium 365, QuickBooks, and more.'
image: https://cdn.sanity.io/images/fdrwu6gi/production/4ecf7716c98de655cbae16fedb06c8142e446975-600x592.jpg?w=1200&fm=webp
layout: provider
modified: '2026-07-18'
name: Cofactr
nav: Providers
network: true
overview: 'Cofactr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Batch API, Products API, and 1 more. Tagged areas include Company, Physical AI, Component Intelligence, Electronics, and Supply Chain.


  The Cofactr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cofactr''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, sandbox, and 28 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 0
  name: Cofactr Rate Limits
  slug: cofactr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Cofactr API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 2
  slug: cofactr-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.3
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 68.5
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cofactr/cofactr-2026-07-25T205951.png
security:
- kind: authentication
  name: Cofactr Authentication
  slug: cofactr-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Cofactr Domain Security
  slug: cofactr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cofactr Vulnerability Disclosure
  slug: cofactr-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: Batch-resolve a BOM against Cofactr
  slug: cofactr-batch-part-lookup
  url: https://artifacts.apis.io/cofactr/skills/cofactr-batch-part-lookup.md
- name: Find an electronic component with Cofactr
  slug: cofactr-find-component
  url: https://artifacts.apis.io/cofactr/skills/cofactr-find-component.md
slug: cofactr
tags:
- Company
- Physical AI
- Component Intelligence
- Electronics
- Supply Chain
- Procurement
- Manufacturing
- Hardware
- Bill of Materials
website: https://www.cofactr.com/
---
