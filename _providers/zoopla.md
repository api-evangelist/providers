---
access_model:
  confidence: high
  label: Paid · Zoopla membership required · credentials issued by Member Services
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - documentation
  - authentication
  - terms-of-use
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Zoopla Agentic Access
  operation_count: 9
  slug: zoopla-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 3
apis:
- baseURL: https://services.zoopla.co.uk
  baseurl_source: declared
  description: The Products API from Zoopla — 4 operation(s) for products.
  name: Zoopla Products API
  slug: zoopla-products-api
- baseURL: https://services.zoopla.co.uk
  baseurl_source: declared
  description: The REST Endpoints API from Zoopla — 2 operation(s) for rest endpoints.
  name: Zoopla REST Endpoints API
  slug: zoopla-rest-endpoints-api
artifact_total: 35
asyncapis:
- description: API Evangelist derivation of Zoopla's Lead Push Service. Zoopla publishes no AsyncAPI document; this document is derived from the published push-service documentation at https://developers.zoopla.co.u
  name: Zoopla Lead Push Service
  slug: zoopla-leads-push-asyncapi
- description: ''
  name: Zoopla Leads Webhooks
  slug: zoopla-leads-webhooks
collections:
- collection_type: postman
  name: 01. Products API
  slug: postman-zoopla-products-api
- collection_type: open
  name: Leads API
  slug: open-zoopla-leads-api
- collection_type: open
  name: Premium Listing activations
  slug: open-zoopla-premium-listing-activations
- collection_type: open
  name: Weekly Featured Property (WFP) Activations
  slug: open-zoopla-weekly-featured-property-activations
common:
- group: other
  href: https://artifacts.apis.io/zoopla/capabilities/zoopla-capability-edges.yml
  title: Zoopla Business Capability Map
  type: CapabilityMap
  url: capabilities/zoopla-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zoopla/overlays/zoopla-leads-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoopla-leads-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zoopla/overlays/zoopla-premium-listing-activations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoopla-premium-listing-activations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zoopla/overlays/zoopla-weekly-featured-property-activations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoopla-weekly-featured-property-activations-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zoopla/agentic-access/zoopla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoopla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoopla/security/zoopla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoopla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoopla/security/zoopla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoopla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoopla/scopes/zoopla-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoopla-scopes.yml
- group: auth
  href: https://artifacts.apis.io/zoopla/authentication/zoopla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoopla-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoopla.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zoopla.co.uk/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.zoopla.co.uk/pages/authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.zoopla.co.uk/pages/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://business.zoopla.co.uk/contact-us
- group: operate
  title: ''
  type: Support
  url: https://support.zoopla.co.uk/hc/en-gb
- group: other
  title: ''
  type: Business
  url: https://business.zoopla.co.uk/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.houseful.co.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoopla-eng
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zoopla
- group: start
  title: Zoopla Developer Docs
  type: DeveloperPortal
  url: https://developers.zoopla.co.uk/
- group: start
  title: Getting Started with Zoopla
  type: GettingStarted
  url: https://developers.zoopla.co.uk/
- group: docs
  title: Zoopla APIs index
  type: APIReference
  url: https://developers.zoopla.co.uk/pages/zoopla-apis
- group: auth
  title: Vulnerability disclosure
  type: Security
  url: https://www.zoopla.co.uk/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/zoopla/well-known/zoopla-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoopla-security.txt
- group: agent
  href: https://artifacts.apis.io/zoopla/well-known/zoopla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoopla-well-known.yml
- group: build
  href: https://artifacts.apis.io/zoopla/packages/zoopla-packages.yml
  title: ''
  type: Packages
  url: packages/zoopla-packages.yml
- group: build
  title: Official "01. Products API" Postman collection
  type: Postman
  url: https://support.zoopla.co.uk/hc/en-gb/article_attachments/360016811117/Products-API.json
- group: build
  href: https://artifacts.apis.io/zoopla/postman/zoopla-products-api.postman_collection.json
  title: Archived copy of the official Postman collection
  type: Postman
  url: postman/zoopla-products-api.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/zoopla/mcp/zoopla-mcp.yml
  title: Candidate MCP tool surface (no hosted server published)
  type: X-MCPServerCandidate
  url: mcp/zoopla-mcp.yml
- group: build
  href: https://artifacts.apis.io/zoopla/mcp/zoopla-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zoopla-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zoopla/llms/zoopla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoopla-llms.txt
- group: design
  href: https://artifacts.apis.io/zoopla/conformance/zoopla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoopla-conformance.yml
- group: design
  href: https://artifacts.apis.io/zoopla/errors/zoopla-error-codes.yml
  title: Published numeric error registers
  type: ErrorCatalog
  url: errors/zoopla-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoopla/errors/zoopla-problem-types.yml
  title: Error responses derived from the specs
  type: ErrorCatalog
  url: errors/zoopla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoopla/lifecycle/zoopla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoopla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoopla/conventions/zoopla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoopla-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoopla/data-model/zoopla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoopla-data-model.yml
- group: docs
  href: https://artifacts.apis.io/zoopla/asyncapi/zoopla-leads-push-asyncapi.yml
  title: Lead Push Service (derived AsyncAPI 3.0.0)
  type: AsyncAPI
  url: asyncapi/zoopla-leads-push-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/zoopla/asyncapi/zoopla-leads-webhooks.yml
  title: Lead Push Service webhook catalog
  type: Webhooks
  url: asyncapi/zoopla-leads-webhooks.yml
- group: build
  href: https://artifacts.apis.io/zoopla/examples/_index.yml
  title: Example payloads published in the Zoopla docs
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/zoopla/skills/_index.yml
  title: Zoopla agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zoopla/skills/zoopla-poll-leads.md
  title: Poll Zoopla for new applicant and appraisal leads
  type: AgentSkill
  url: skills/zoopla-poll-leads.md
- group: agent
  href: https://artifacts.apis.io/zoopla/skills/zoopla-receive-lead-push.md
  title: Receive Zoopla leads in real time over the Push Service
  type: AgentSkill
  url: skills/zoopla-receive-lead-push.md
- group: agent
  href: https://artifacts.apis.io/zoopla/skills/zoopla-activate-premium-listing.md
  title: Activate a Zoopla Premium Listing from a CRM
  type: AgentSkill
  url: skills/zoopla-activate-premium-listing.md
- group: agent
  href: https://artifacts.apis.io/zoopla/skills/zoopla-activate-weekly-featured-property.md
  title: Activate a Zoopla Weekly Featured Property from a CRM
  type: AgentSkill
  url: skills/zoopla-activate-weekly-featured-property.md
- group: commercial
  href: https://artifacts.apis.io/zoopla/terms/zoopla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zoopla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zoopla/eligibility/zoopla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zoopla-eligibility.yml
created: '2026-07-26'
description: 'Zoopla Limited is one of the two dominant residential property portals in the United Kingdom, operating zoopla.co.uk alongside PrimeLocation under the Houseful group (formerly ZPG), which also owns the Alto/Jupix estate-agency CRM software and the Hometrack valuation and mortgage-risk business. In a market with no MLS and no cooperative listing standard, Zoopla sits at the demand end of the value chain — consumers search on the portal, and listings reach it from agency CRM systems rather than from a shared data pool. Its API posture reflects that position honestly: the old public Zoopla listings API on the Mashery-hosted developer.zoopla.co.uk portal has been retired and the site no longer serves a valid certificate, and the current developer documentation at developers.zoopla.co.uk states plainly that "the Zoopla listings API is no longer publicly available." What remains public is a small, real, machine-readable surface aimed at member estate agents and their CRM vendors
  — a Leads API for polling applicant and appraisal enquiries, a real-time lead Push service, and two product-activation APIs for Premium Listings and Weekly Featured Properties. The documentation and three Swagger/OpenAPI contracts are openly readable with no login, but credentials are not self-serve: you must already be a Zoopla member on a listings package, and client_id/client_secret are issued by Member Services after you send them a GPG public key. There is no RESO Web API or Data Dictionary certification, no OData $metadata document, and no Universal Property Identifier anywhere in Zoopla''s stack — RESO is a North American construct and the UK has not adopted it. Zoopla publishes no open data; the open property layer in the UK belongs to the public sector (HM Land Registry Price Paid and Ordnance Survey), not to the portals.'
examples:
- key_count: 6
  name: Zoopla Premium Listing Accepted 202
  slug: zoopla-premium-listing-accepted-202
- key_count: 6
  name: Zoopla Premium Listing Activated
  slug: zoopla-premium-listing-activated
- key_count: 1
  name: Zoopla Premium Listing Create Request
  slug: zoopla-premium-listing-create-request
- key_count: 2
  name: Zoopla Premium Listing Create With Highlights Request
  slug: zoopla-premium-listing-create-with-highlights-request
- key_count: 1
  name: Zoopla Premium Listing Duplicate Pending Error
  slug: zoopla-premium-listing-duplicate-pending-error
- key_count: 5
  name: Zoopla Premium Listing Error
  slug: zoopla-premium-listing-error
- key_count: 1
  name: Zoopla Premium Listing Highlights Patch Request
  slug: zoopla-premium-listing-highlights-patch-request
- key_count: 5
  name: Zoopla Premium Listing Pending
  slug: zoopla-premium-listing-pending
- key_count: 1
  name: Zoopla Push Applicant Lead
  slug: zoopla-push-applicant-lead
- key_count: 1
  name: Zoopla Push Appraisal Lead
  slug: zoopla-push-appraisal-lead
- key_count: 8
  name: Zoopla Wfp Accepted 202
  slug: zoopla-wfp-accepted-202
- key_count: 7
  name: Zoopla Wfp Activated
  slug: zoopla-wfp-activated
- key_count: 1
  name: Zoopla Wfp Create Request
  slug: zoopla-wfp-create-request
- key_count: 2
  name: Zoopla Wfp Create With Custom Details Request
  slug: zoopla-wfp-create-with-custom-details-request
- key_count: 1
  name: Zoopla Wfp Duplicate Pending Error
  slug: zoopla-wfp-duplicate-pending-error
- key_count: 6
  name: Zoopla Wfp Error
  slug: zoopla-wfp-error
- key_count: 6
  name: Zoopla Wfp Pending
  slug: zoopla-wfp-pending
layout: provider
modified: '2026-07-26'
name: Zoopla
nav: Providers
network: true
overview: 'Zoopla publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Products API and REST Endpoints API. Tagged areas include Real Estate, United Kingdom, Property Listings, Property Portal, and PropTech.


  The Zoopla catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Zoopla''s developer surface includes authentication, documentation, signup flow, support, getting-started guide, API reference, code examples, and 40 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Zoopla API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: zoopla-rules
scopes:
- name: Zoopla Scopes
  scope_count: 3
  slug: zoopla-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.23
  coverage:
    artifact_dirs: 28
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 41.3
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoopla/zoopla-2026-08-17T083116.png
security:
- kind: authentication
  name: Zoopla Authentication
  slug: zoopla-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoopla Domain Security
  slug: zoopla-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zoopla Vulnerability Disclosure
  slug: zoopla-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Activate a Zoopla Premium Listing from a CRM
  slug: zoopla-activate-premium-listing
  url: https://artifacts.apis.io/zoopla/skills/zoopla-activate-premium-listing.md
- name: Activate a Zoopla Weekly Featured Property from a CRM
  slug: zoopla-activate-weekly-featured-property
  url: https://artifacts.apis.io/zoopla/skills/zoopla-activate-weekly-featured-property.md
- name: Poll Zoopla for new applicant and appraisal leads
  slug: zoopla-poll-leads
  url: https://artifacts.apis.io/zoopla/skills/zoopla-poll-leads.md
- name: Receive Zoopla leads in real time over the Push Service
  slug: zoopla-receive-lead-push
  url: https://artifacts.apis.io/zoopla/skills/zoopla-receive-lead-push.md
slug: zoopla
tags:
- Real Estate
- United Kingdom
- Property Listings
- Property Portal
- PropTech
- Rentals
- Estate Agents
- Leads
- CRM Integration
website: https://www.zoopla.co.uk/
---
