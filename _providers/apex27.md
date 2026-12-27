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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Apex27 Agentic Access
  operation_count: 129
  slug: apex27-agentic-access
  summary_line: 129 operations · 70 acting
api_count: 2
apis:
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Appointment availability for valuations and viewings.
  name: Apex27 Availability API
  slug: apex27-availability-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Agency branches within the tenant.
  name: Apex27 Branches API
  slug: apex27-branches-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Telephone activity recorded against a contact.
  name: Apex27 Call Logs API
  slug: apex27-call-logs-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Client-portal authentication and sign-in links.
  name: Apex27 Client Portal API
  slug: apex27-client-portal-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Sales completions and progression.
  name: Apex27 Completions API
  slug: apex27-completions-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Orders placed against a contact.
  name: Apex27 Contact Orders API
  slug: apex27-contact-orders-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Referrals raised against a contact (conveyancing, mortgage, survey).
  name: Apex27 Contact Referrals API
  slug: apex27-contact-referrals-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Applicants, vendors, landlords, tenants and buyers held in the CRM.
  name: Apex27 Contacts API
  slug: apex27-contacts-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Documents attached to listings or contacts.
  name: Apex27 Documents API
  slug: apex27-documents-api
- baseURL: https://portal-abcd1234.apex27.co.uk/api
  baseurl_source: contract
  description: Website enquiries and valuation requests.
  name: Apex27 Enquiries API
  slug: apex27-enquiries-api
- baseURL: https://portal-abcd1234.apex27.co.uk/api
  baseurl_source: contract
  description: Saved listings for a portal contact.
  name: Apex27 Favourites API
  slug: apex27-favourites-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Cross-entity search.
  name: Apex27 Global Search API
  slug: apex27-global-search-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Property inspections (lettings management).
  name: Apex27 Inspections API
  slug: apex27-inspections-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Inbound leads and their pipeline status.
  name: Apex27 Leads API
  slug: apex27-leads-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Maintenance issues raised against a listing.
  name: Apex27 Listing Issues API
  slug: apex27-listing-issues-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Key sets held for a listing, including check-out and check-in.
  name: Apex27 Listing Keys API
  slug: apex27-listing-keys-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Virtual tours, videos, EPC reports and brochure links on a listing.
  name: Apex27 Listing Links API
  slug: apex27-listing-links-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Images, EPCs, floorplans, brochures and videos on a listing.
  name: Apex27 Listing Media API
  slug: apex27-listing-media-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Room-by-room detail on a listing.
  name: Apex27 Listing Rooms API
  slug: apex27-listing-rooms-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Saved applicant listing searches used for matching and alerts.
  name: Apex27 Listing Searches API
  slug: apex27-listing-searches-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Sales, lettings, land and commercial property records.
  name: Apex27 Listings API
  slug: apex27-listings-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Free-text notes attached to a contact or a listing.
  name: Apex27 Notes API
  slug: apex27-notes-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: In-app notifications to users, branches, listings or contacts.
  name: Apex27 Notifications API
  slug: apex27-notifications-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Offers made against listings.
  name: Apex27 Offers API
  slug: apex27-offers-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Compliance and onboarding checklists on a listing.
  name: Apex27 Onboarding Checks API
  slug: apex27-onboarding-checks-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Named geographic search regions.
  name: Apex27 Search Regions API
  slug: apex27-search-regions-api
- baseURL: https://portal-abcd1234.apex27.co.uk/api
  baseurl_source: contract
  description: Portal inventory statistics.
  name: Apex27 Statistics API
  slug: apex27-statistics-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Work items assigned to users.
  name: Apex27 Tasks API
  slug: apex27-tasks-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Tenancy agreements and their lifecycle.
  name: Apex27 Tenancies API
  slug: apex27-tenancies-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: CRM users within the tenant.
  name: Apex27 Users API
  slug: apex27-users-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Market appraisals and valuation appointments.
  name: Apex27 Valuations API
  slug: apex27-valuations-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Viewing appointments.
  name: Apex27 Viewings API
  slug: apex27-viewings-api
- baseURL: https://api.apex27.co.uk
  baseurl_source: declared
  description: Webhook subscription management.
  name: Apex27 Webhooks API
  slug: apex27-webhooks-api
artifact_total: 45
asyncapis:
- description: ''
  name: Apex27 Webhooks
  slug: apex27-webhooks
collections:
- collection_type: open
  name: Apex27 CRM API
  slug: open-apex27-crm-api
- collection_type: open
  name: Apex27 Portal API
  slug: open-apex27-portal-api
common:
- group: other
  href: https://artifacts.apis.io/apex27/overlays/apex27-crm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apex27-crm-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apex27/overlays/apex27-portal-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apex27-portal-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apex27/mcp/apex27-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/apex27-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apex27/agentic-access/apex27-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apex27-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apex27/security/apex27-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apex27-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apex27/authentication/apex27-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apex27-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apex27.co.uk/
- group: start
  title: ''
  type: SignUp
  url: https://apex27.co.uk/estate-agent-software-sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://apex27.co.uk/estate-agent-software-pricing
- group: other
  title: ''
  type: Features
  url: https://apex27.co.uk/estate-agent-software-features
- group: build
  title: ''
  type: Integrations
  url: https://apex27.co.uk/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://apex27.co.uk/crm-changelog
- group: company
  title: ''
  type: Blog
  url: https://apex27.co.uk/estate-agency-blog
- group: operate
  title: ''
  type: Support
  url: https://apex27.co.uk/contact-apex27
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apex27.co.uk/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apex27.co.uk/privacy-policy
- group: other
  title: Acceptable Use Policy
  type: AcceptableUsePolicy
  url: https://apex27.co.uk/acceptable-use-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apex27
- group: build
  href: https://artifacts.apis.io/apex27/packages/apex27-packages.yml
  title: Client libraries published by Apex27
  type: Packages
  url: packages/apex27-packages.yml
- group: agent
  href: https://artifacts.apis.io/apex27/llms/apex27-llms.txt
  title: llms.txt for Apex27
  type: LLMsTxt
  url: llms/apex27-llms.txt
- group: design
  href: https://artifacts.apis.io/apex27/conformance/apex27-conformance.yml
  title: Standards conformance assessment
  type: Conformance
  url: conformance/apex27-conformance.yml
- group: design
  href: https://artifacts.apis.io/apex27/errors/apex27-problem-types.yml
  title: Observed error catalog
  type: ErrorCatalog
  url: errors/apex27-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apex27/lifecycle/apex27-lifecycle.yml
  title: Versioning, deprecation, SLA and status posture
  type: Lifecycle
  url: lifecycle/apex27-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apex27/conventions/apex27-conventions.yml
  title: Cross-cutting API conventions
  type: Conventions
  url: conventions/apex27-conventions.yml
- group: operate
  href: https://artifacts.apis.io/apex27/changelog/apex27-changelog.yml
  title: Structured CRM changelog
  type: ChangeLog
  url: changelog/apex27-changelog.yml
- group: design
  href: https://artifacts.apis.io/apex27/data-model/apex27-data-model.yml
  title: Derived entity-relationship model
  type: DataModel
  url: data-model/apex27-data-model.yml
- group: design
  href: https://artifacts.apis.io/apex27/vocabulary/apex27-vocabulary.yml
  title: Controlled vocabularies accepted on the wire
  type: Vocabulary
  url: vocabulary/apex27-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apex27/asyncapi/apex27-webhooks.yml
  title: Webhook subscription surface
  type: Webhooks
  url: asyncapi/apex27-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/apex27/skills/_index.yml
  title: Packaged agent skills for the marquee Apex27 flows
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/apex27/terms/apex27-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apex27-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apex27/privacy/apex27-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apex27-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apex27/eligibility/apex27-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apex27-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apex27/ai-preferences/apex27-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apex27-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apex27/data-license/apex27-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apex27-data-license.yml
created: '2026-07-26'
description: Apex27 Limited is a United Kingdom estate agency CRM vendor, founded in 2019 and headquartered in the UK, selling cloud software to sales, lettings and commercial agents for £35 per user per month. It sits in the middle of the UK residential value chain — between the agent and the portals — capturing leads, applicants, listings, viewings, valuations, offers, sales progression and tenancies, then syndicating listings out to Rightmove, Zoopla, OnTheMarket and others. Because the UK has no MLS and no cooperative listing database, that CRM seat is the only practical route a listing takes to market, and Apex27 is one of the private gatekeepers of it. Apex27 does operate two real HTTP APIs — the Apex27 CRM API at api.apex27.co.uk and a per-tenant Portal API that powers agency websites — but neither has a public developer portal. The documentation URL that Apex27's own published n8n node points at, docs.apex27.co.uk, returns 404, and every CRM endpoint returns 401 Unauthorised without
  a key issued inside a paid tenant. Access is customer-only, not self-serve. RESO does not apply — no RESO Web API or Data Dictionary certification exists for Apex27 or for the UK market at all, since RESO is a NAR/MLS construct with no UK counterpart. Apex27 publishes no open data; the UK's open property layer belongs to HM Land Registry and Ordnance Survey, not to the CRM vendors.
image: https://apex27.co.uk/img/icon.png
layout: provider
modified: '2026-07-26'
name: Apex27
nav: Providers
network: true
overview: 'Apex27 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Availability API, Branches API, Call Logs API, and 30 more. Tagged areas include Real Estate, United Kingdom, PropTech, Property Listings, and CRM.


  The Apex27 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Apex27''s developer surface includes authentication, signup flow, pricing, changelog, engineering blog, support, and 28 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Apex27 API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 9
  slug: apex27-rules
score:
  band: thin
  composite: 35.5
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
    base: 35.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.53
  coverage:
    artifact_dirs: 31
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.5
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 33
      marker_coverage: 100.0
      total: 33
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
screenshot: https://apis.io/screenshots/apex27/apex27-2026-08-07T161440.png
security:
- kind: authentication
  name: Apex27 Authentication
  slug: apex27-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Apex27 Domain Security
  slug: apex27-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 5
skills:
- name: Capture a lead and book a viewing in Apex27
  slug: apex27-capture-lead-and-book-viewing
  url: https://artifacts.apis.io/apex27/skills/apex27-capture-lead-and-book-viewing.md
- name: Run Apex27 lettings management — tenancies, inspections, issues and keys
  slug: apex27-manage-tenancies-and-issues
  url: https://artifacts.apis.io/apex27/skills/apex27-manage-tenancies-and-issues.md
- name: Search an Apex27 agency website and submit an enquiry
  slug: apex27-portal-search-and-enquiry
  url: https://artifacts.apis.io/apex27/skills/apex27-portal-search-and-enquiry.md
- name: Manage Apex27 webhook subscriptions
  slug: apex27-subscribe-to-webhooks
  url: https://artifacts.apis.io/apex27/skills/apex27-subscribe-to-webhooks.md
- name: Sync Apex27 listings into an external system
  slug: apex27-sync-listings
  url: https://artifacts.apis.io/apex27/skills/apex27-sync-listings.md
slug: apex27
tags:
- Real Estate
- United Kingdom
- PropTech
- Property Listings
- CRM
- Estate Agency
- Lettings
- Rentals
- Property Management
- Valuation
- Tenancy
- Conveyancing
website: https://apex27.co.uk/
---
