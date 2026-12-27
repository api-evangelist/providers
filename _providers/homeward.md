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
  band: agent-aware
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
    error_semantics: derived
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Homeward Agentic Access
  operation_count: 5
  slug: homeward-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 3
apis:
- baseURL: https://api.homeward.com
  baseurl_source: declared
  description: Property eligibility checks
  name: Homeward Buybox API
  slug: homeward-buybox-api
- baseURL: https://api.homeward.com
  baseurl_source: declared
  description: Finalize a lead in the Homeward application
  name: Homeward Finalization API
  slug: homeward-finalization-api
- baseURL: https://api.homeward.com
  baseurl_source: declared
  description: Create, read, and update partner offer requests
  name: Homeward Offer Requests API
  slug: homeward-offer-requests-api
arazzos:
- description: Screen a property, request a Homeward Offer Estimate, and fetch the full offer breakdown.
  name: Homeward cash offer — buybox to finalized estimate
  slug: homeward-cash-offer
artifact_total: 13
collections:
- collection_type: open
  name: Homeward Offer Estimate Buybox API
  slug: open-homeward-buybox-api
- collection_type: open
  name: Homeward Offer Estimate Buybox Finalization API
  slug: open-homeward-finalization-api
- collection_type: open
  name: Homeward Offer Estimate Buybox Offer Requests API
  slug: open-homeward-offer-requests-api
common:
- group: other
  href: https://artifacts.apis.io/homeward/capabilities/homeward-capability-edges.yml
  title: Homeward Business Capability Map
  type: CapabilityMap
  url: capabilities/homeward-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/homeward/overlays/homeward-offer-estimate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/homeward-offer-estimate-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.homeward.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.homeward.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.homeward.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.homeward.com/
- group: company
  title: ''
  type: Blog
  url: https://www.homeward.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.homeward.com/help-centers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homeward.com/legalese/terms-conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homeward.com/legalese/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://api-docs.homeward.com/
- group: auth
  href: https://artifacts.apis.io/homeward/authentication/homeward-authentication.yml
  title: ''
  type: Authentication
  url: authentication/homeward-authentication.yml
- group: auth
  href: https://artifacts.apis.io/homeward/security/homeward-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homeward-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/homeward/agentic-access/homeward-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/homeward-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/homeward/well-known/homeward-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homeward-well-known.yml
- group: agent
  href: https://artifacts.apis.io/homeward/mcp/homeward-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/homeward-mcp.yml
- group: agent
  href: https://artifacts.apis.io/homeward/llms/homeward-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homeward-llms.txt
- group: design
  href: https://artifacts.apis.io/homeward/conformance/homeward-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homeward-conformance.yml
- group: design
  href: https://artifacts.apis.io/homeward/errors/homeward-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/homeward-problem-types.yml
- group: design
  href: https://artifacts.apis.io/homeward/lifecycle/homeward-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/homeward-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/homeward/conventions/homeward-conventions.yml
  title: ''
  type: Conventions
  url: conventions/homeward-conventions.yml
- group: design
  href: https://artifacts.apis.io/homeward/data-model/homeward-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homeward-data-model.yml
- group: agent
  href: https://artifacts.apis.io/homeward/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/homeward/arazzo/homeward-cash-offer.yml
  title: Homeward cash offer — buybox to finalized estimate
  type: Arazzo
  url: arazzo/homeward-cash-offer.yml
- group: commercial
  href: https://artifacts.apis.io/homeward/terms/homeward-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homeward-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homeward/privacy/homeward-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homeward-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homeward/eligibility/homeward-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homeward-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/homeward/data-license/homeward-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/homeward-data-license.yml
created: '2026-07-17'
description: 'Homeward is a modern home-finance company founded in 2018 and headquartered in Austin, Texas, that partners with real estate agents to turn any homebuyer into a cash buyer. Its cash-offer products let buyers make competitive, contingency-free offers and buy a new home before selling their current one, bundled with affiliates Homeward Mortgage and Homeward Title. For its cash-offer digital partners, Homeward exposes the Offer Estimate API: partners submit seller leads (property, customer, and agent details) and receive a Homeward Offer Estimate — an offer amount, an opinion-of-value range, an Offer Estimate PDF, and a finalization link — plus a public buybox eligibility check. Homeward is backed by Norwest Venture Partners, Blackstone, Breyer Capital, Live Oak Venture Partners, Javelin Venture Partners, Adams Street, and others.'
image: https://www.homeward.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Homeward
nav: Providers
network: true
overview: 'Homeward is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Buybox API, Finalization API, and Offer Requests API. Tagged areas include Company, Real Estate, Home Finance, Mortgage, and PropTech.


  The Homeward catalog on APIs.io includes 1 Spectral governance ruleset.


  Homeward''s developer surface includes documentation, API reference, engineering blog, support, authentication, and 23 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Homeward API Rules
  rule_count: 58
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 1
  slug: homeward-rules
score:
  band: thin
  composite: 30.2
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
    base: 30.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.2
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 16.3
    developer_ergonomics: 50.6
    discoverability: 78.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/homeward/homeward-2026-07-25T221350.png
security:
- kind: authentication
  name: Homeward Authentication
  slug: homeward-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Homeward Domain Security
  slug: homeward-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Check whether a property is in Homeward's buybox
  slug: homeward-check-buybox
  url: https://artifacts.apis.io/homeward/skills/homeward-check-buybox.md
- name: Request a Homeward cash offer for a seller lead
  slug: homeward-request-cash-offer
  url: https://artifacts.apis.io/homeward/skills/homeward-request-cash-offer.md
slug: homeward
tags:
- Company
- Real Estate
- Home Finance
- Mortgage
- PropTech
- Cash Offer
- Title
- Lending
website: https://www.homeward.com
---
