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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.partner.example.com/v1
  baseurl_source: declared
  description: Order previews, creation, tracking, address updates, and cancellation.
  name: CopThis Orders API
  slug: copthis-orders-api
- baseURL: https://api.partner.example.com/v1
  baseurl_source: declared
  description: Partner stores (typically one per artist) and their merchandise.
  name: CopThis Stores API
  slug: copthis-stores-api
artifact_total: 10
collections:
- collection_type: open
  name: Merchbar Partner Orders API
  slug: open-copthis-orders-api
- collection_type: open
  name: Merchbar Partner Orders Stores API
  slug: open-copthis-stores-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.merchbar.com/blog
- group: other
  href: https://artifacts.apis.io/copthis/capabilities/copthis-capability-edges.yml
  title: CopThis Business Capability Map
  type: CapabilityMap
  url: capabilities/copthis-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/copthis/security/copthis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copthis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merchbar.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/CopThis/partner-api/blob/master/partner_api.md
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/CopThis/partner-api/blob/master/partner_api.md#api-endpoints
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CopThis
- group: auth
  href: https://artifacts.apis.io/copthis/authentication/copthis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copthis-authentication.yml
- group: design
  href: https://artifacts.apis.io/copthis/errors/copthis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/copthis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/copthis/conventions/copthis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/copthis-conventions.yml
- group: design
  href: https://artifacts.apis.io/copthis/data-model/copthis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/copthis-data-model.yml
- group: design
  href: https://artifacts.apis.io/copthis/lifecycle/copthis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/copthis-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/copthis/lifecycle/copthis-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/copthis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/copthis/conformance/copthis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/copthis-conformance.yml
- group: other
  href: https://artifacts.apis.io/copthis/overlays/copthis-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/copthis-partner-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/copthis/mcp/copthis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/copthis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/copthis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/copthis/llms/copthis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copthis-llms.txt
created: '2026-07-17'
description: CopThis is the company behind Merchbar, the official online merchandise retailer for musicians and artists, selling authenticated band and artist merch (vinyl, apparel, accessories) across thousands of artist stores. CopThis operates the Merchbar Partner API — a REST contract that merchandise and fulfillment partners implement so Merchbar can list a partner's stores and merchandise and place, track, update, and cancel orders on behalf of Merchbar customers. The API uses HTTP Basic authentication over HTTPS, a JSON envelope with a top-level data key and pagination for collections, URI-path versioning (v1), and an error envelope for 4xx/5xx responses. CopThis is a portfolio company of 500 Global.
image: https://merchbar.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: CopThis
nav: Providers
network: true
overview: 'CopThis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Orders API and Stores API. Tagged areas include Company, Music, Merchandise, E-Commerce, and Retail.


  The CopThis catalog on APIs.io includes 1 Spectral governance ruleset.


  CopThis'' developer surface includes engineering blog, documentation, API reference, authentication, and 14 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: CopThis API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: copthis-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.17
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/copthis/copthis-2026-07-25T210411.png
security:
- kind: authentication
  name: CopThis Authentication
  slug: copthis-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CopThis Domain Security
  slug: copthis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Track, update, and cancel an order
  slug: copthis-manage-order
  url: https://artifacts.apis.io/copthis/skills/copthis-manage-order.md
- name: Preview and place an order
  slug: copthis-place-order
  url: https://artifacts.apis.io/copthis/skills/copthis-place-order.md
- name: Sync a partner's stores and merchandise
  slug: copthis-sync-catalog
  url: https://artifacts.apis.io/copthis/skills/copthis-sync-catalog.md
slug: copthis
tags:
- Company
- Music
- Merchandise
- E-Commerce
- Retail
- Order
- Fulfillment
- Partner API
- Marketplace
website: https://merchbar.com
---
