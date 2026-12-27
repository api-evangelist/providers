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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CUBBY HOUSE by ML-NIGHTWORX Agentic Access
  operation_count: 5
  slug: ml-nightworx-io-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- baseURL: https://dome.ml-nightworx.io
  baseurl_source: declared
  description: The Health API from CUBBY HOUSE by ML-NIGHTWORX, for health.
  name: CUBBY HOUSE by ML-NIGHTWORX Health API
  slug: ml-nightworx-io-health-api
- baseURL: https://dome.ml-nightworx.io
  baseurl_source: declared
  description: The Products API from CUBBY HOUSE by ML-NIGHTWORX, for products.
  name: CUBBY HOUSE by ML-NIGHTWORX Products API
  slug: ml-nightworx-io-products-api
- baseURL: https://dome.ml-nightworx.io
  baseurl_source: declared
  description: The Products.jsonld API from CUBBY HOUSE by ML-NIGHTWORX, for products.jsonld.
  name: CUBBY HOUSE by ML-NIGHTWORX Products.jsonld API
  slug: ml-nightworx-io-products-jsonld-api
- baseURL: https://dome.ml-nightworx.io
  baseurl_source: declared
  description: The Retailers API from CUBBY HOUSE by ML-NIGHTWORX, for retailers.
  name: CUBBY HOUSE by ML-NIGHTWORX Retailers API
  slug: ml-nightworx-io-retailers-api
- baseURL: https://dome.ml-nightworx.io
  baseurl_source: declared
  description: The Search API from CUBBY HOUSE by ML-NIGHTWORX, for search.
  name: CUBBY HOUSE by ML-NIGHTWORX Search API
  slug: ml-nightworx-io-search-api
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/ml-nightworx-io/integrations/ml-nightworx-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ml-nightworx-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ml-nightworx-io/agentic-access/ml-nightworx-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ml-nightworx-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ml-nightworx-io/rate-limits/ml-nightworx-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ml-nightworx-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ml-nightworx-io/plans/ml-nightworx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ml-nightworx-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ml-nightworx-io/rules/ml-nightworx-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ml-nightworx-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/ml-nightworx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ml-nightworx-io/conventions/ml-nightworx-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ml-nightworx-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ml-nightworx-io/authentication/ml-nightworx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ml-nightworx-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ml-nightworx-io/conformance/ml-nightworx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ml-nightworx-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ml-nightworx-io/overlays/ml-nightworx-io-dome-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ml-nightworx-io-dome-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ml-nightworx-io/llms/ml-nightworx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ml-nightworx-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ml-nightworx-io/a2a/ml-nightworx-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ml-nightworx-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/ml-nightworx-io/mcp/ml-nightworx-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ml-nightworx-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ml-nightworx-io/mcp/ml-nightworx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ml-nightworx-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ml-nightworx-io/well-known/ml-nightworx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ml-nightworx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ml-nightworx-io/hosts/ml-nightworx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ml-nightworx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ml-nightworx-io/vendors/ml-nightworx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ml-nightworx-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ml-nightworx-io/security/ml-nightworx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ml-nightworx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dome.ml-nightworx.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dome.ml-nightworx.io/developers
- group: company
  title: ''
  type: About
  url: https://dome.ml-nightworx.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dome.ml-nightworx.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dome.ml-nightworx.io/privacy
- group: auth
  title: ''
  type: AffiliateDisclosure
  url: https://dome.ml-nightworx.io/affiliate-disclosure
- group: docs
  title: ''
  type: Guides
  url: https://dome.ml-nightworx.io/guides
created: '2026-12-24'
description: CUBBY HOUSE is an independent AI-powered mattress comparison platform for Australia, built by ML-NIGHTWORX, the trading name of MRL Design Company Pty Ltd (ACN 651 504 737), an AI automation company registered in New South Wales. Its AI sleep concierge, Claire, runs on The DOME product discovery engine and matches a shopper's sleep position, firmness preference and budget against mattresses indexed from Australian retailers such as Nick Scali, Forty Winks, Snooze, Ecosa and Harvey Norman. DOME publishes a public, no-key REST API for product search, retailers and a schema.org JSON-LD catalog, plus agent-facing discovery documents, and earns referral commissions on retailer click-throughs.
image: https://dome.ml-nightworx.io/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at dome.ml-nightworx.io; 4 tools listed.
  name: CUBBY HOUSE by ML-NIGHTWORX MCP Server
  slug: cubby-house-marketplace
modified: '2026-12-24'
name: CUBBY HOUSE by ML-NIGHTWORX
nav: Providers
network: true
overview: 'CUBBY HOUSE by ML-NIGHTWORX publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Products API, Products.jsonld API, and 2 more. Tagged areas include Company, Mattresses, E-Commerce, Product Comparison, and Artificial Intelligence.


  The CUBBY HOUSE by ML-NIGHTWORX catalog on APIs.io includes 1 Spectral governance ruleset.


  CUBBY HOUSE by ML-NIGHTWORX''s developer surface includes authentication and 24 more developer resources.'
plans:
- name: CUBBY HOUSE by ML-NIGHTWORX Plans Pricing
  plan_count: 3
  slug: ml-nightworx-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: CUBBY HOUSE by ML-NIGHTWORX Rate Limits
  slug: ml-nightworx-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: CUBBY HOUSE by ML-NIGHTWORX API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: ml-nightworx-io-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 40.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 44.0
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CUBBY HOUSE by ML-NIGHTWORX Authentication
  slug: ml-nightworx-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CUBBY HOUSE by ML-NIGHTWORX Domain Security
  slug: ml-nightworx-io-domain-security
  summary_line: DMARC
skill_count: 2
skills:
- name: export-the-product-catalog
  slug: ml-nightworx-io-export-the-product-catalog
  url: https://artifacts.apis.io/ml-nightworx-io/skills/ml-nightworx-io-export-the-product-catalog.md
- name: search-and-compare-mattresses
  slug: ml-nightworx-io-search-and-compare-mattresses
  url: https://artifacts.apis.io/ml-nightworx-io/skills/ml-nightworx-io-search-and-compare-mattresses.md
slug: ml-nightworx-io
tags:
- Company
- Mattresses
- E-Commerce
- Product Comparison
- Artificial Intelligence
- AI Agents
- Retail
- Australia
- Sleep
website: https://dome.ml-nightworx.io/
---
