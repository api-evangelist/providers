---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: ShootProof Agentic Access
  operation_count: 67
  slug: shootproof-agentic-access
  summary_line: 67 operations · 37 acting
api_count: 1
apis:
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Contacts (clients) attached to a brand.
  name: ShootProof Clients API
  slug: shootproof-clients-api
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Client contracts, contract templates, and contract email delivery.
  name: ShootProof Contracts API
  slug: shootproof-contracts-api
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Client events (galleries/shoots), albums, categories, digital rules, and QR codes.
  name: ShootProof Events & Galleries API
  slug: shootproof-events-galleries-api
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Print/product orders, order items, lab shipments, and payments (beta).
  name: ShootProof Orders API
  slug: shootproof-orders-api
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Photos uploaded to an event, upload policies, originals, and zip bundles.
  name: ShootProof Photos API
  slug: shootproof-photos-api
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Root hypermedia entry point for the API.
  name: ShootProof Service Description API
  slug: shootproof-service-description-api
- baseURL: https://api.shootproof.com/studio
  baseurl_source: declared
  description: Brands, brand themes, homepage settings, watermarks, and summary reports.
  name: ShootProof Studios API
  slug: shootproof-studios-api
artifact_total: 24
collections:
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients API
  slug: open-shootproof-clients-api
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients Contracts API
  slug: open-shootproof-contracts-api
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients Events & Galleries API
  slug: open-shootproof-events-galleries-api
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients Orders API
  slug: open-shootproof-orders-api
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients Photos API
  slug: open-shootproof-photos-api
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients Service Description API
  slug: open-shootproof-service-description-api
- collection_type: open
  name: ShootProof Studio API (Curated Subset) Clients Studios API
  slug: open-shootproof-studios-api
- collection_type: open
  name: ShootProof Studio API
  slug: open-shootproof
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shootproof.com/plans/
- group: other
  href: https://artifacts.apis.io/shootproof/capabilities/shootproof-capability-edges.yml
  title: ShootProof Business Capability Map
  type: CapabilityMap
  url: capabilities/shootproof-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shootproof/agentic-access/shootproof-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shootproof-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shootproof/security/shootproof-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shootproof-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shootproof/authentication/shootproof-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shootproof-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shootproof/scopes/shootproof-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shootproof-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShootProof
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shootproof
- group: company
  title: ''
  type: Website
  url: https://www.shootproof.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shootproof.com/
- group: commercial
  href: https://artifacts.apis.io/shootproof/plans/shootproof-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shootproof-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shootproof/rate-limits/shootproof-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shootproof-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shootproof/finops/shootproof-finops.yml
  title: ''
  type: FinOps
  url: finops/shootproof-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shootproof.com/blog/feed/
created: '2026-07-04'
description: ShootProof is a SaaS platform for professional photographers that handles client galleries, proofing, digital download rules, watermarking, contracts, invoicing, and print/product e-commerce fulfilled through partner labs. The ShootProof Studio API is a RESTful, hypermedia (HAL-style links) API secured with three-legged OAuth 2.0, published with a downloadable OpenAPI 3.0 document (oas/studio.json) at developer.shootproof.com. It exposes a studio's Brands, Events (client galleries) and Albums, Photos, Contacts (clients), Contracts, Orders, Invoices, Price Sheets, and Email automation as linked resources under a single https://api.shootproof.com/studio base URL. API access is included free with a ShootProof account; a client ID is issued by ShootProof support on request. A separate legacy REST API also remains documented for older integrations.
finops:
- has_sources: true
  method: generated
  name: ShootProof Finops
  primary_unit: ''
  service_category: Photography SaaS and E-Commerce
  slug: shootproof-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shootproof.png
layout: provider
modified: '2026-07-04'
name: ShootProof
nav: Providers
network: true
overview: 'ShootProof publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Clients API, Contracts API, Events & Galleries API, and 4 more. Tagged areas include Photography, Client Galleries, Proofing, Digital Downloads, and Photo Studio Management.


  The ShootProof catalog on APIs.io includes 1 Spectral governance ruleset.


  ShootProof''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: ShootProof Plans Pricing
  plan_count: 6
  slug: shootproof-plans-pricing
- name: ShootProof Price Estimates
  plan_count: 0
  slug: shootproof-price-estimates
random_paper: 27
rate_limits:
- limit_count: 4
  name: ShootProof Rate Limits
  slug: shootproof-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ShootProof API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 5
  slug: shootproof-rules
scopes:
- name: ShootProof Scopes
  scope_count: 5
  slug: shootproof-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shootproof/shootproof-2026-09-02T155253.png
security:
- kind: authentication
  name: ShootProof Authentication
  slug: shootproof-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ShootProof Domain Security
  slug: shootproof-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: shootproof
tags:
- Photography
- Client Galleries
- Proofing
- Digital Downloads
- Photo Studio Management
- E-Commerce
- Software-as-a-Service
website: https://www.shootproof.com
---
