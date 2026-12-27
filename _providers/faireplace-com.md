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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 392
  human_in_the_loop: 12
  name: FairePlace Agentic Access
  operation_count: 680
  slug: faireplace-com-agentic-access
  summary_line: 680 operations · 392 acting · 12 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Documents attached to a lease amendment (avenant).
  name: FairePlace Amendment Documents API
  slug: faireplace-com-amendment-documents-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Duration changes carried by an amendment.
  name: FairePlace Amendment Duration Details API
  slug: faireplace-com-amendment-duration-details-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Chronological history of an amendment.
  name: FairePlace Amendment History API
  slug: faireplace-com-amendment-history-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Notifications sent about an amendment.
  name: FairePlace Amendment Notifications API
  slug: faireplace-com-amendment-notifications-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Rent changes carried by an amendment.
  name: FairePlace Amendment Rent Details API
  slug: faireplace-com-amendment-rent-details-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Validation steps an amendment must clear before it takes effect.
  name: FairePlace Amendment Validations API
  slug: faireplace-com-amendment-validations-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Default charge configuration carried by a lease type.
  name: FairePlace Charge Configuration API
  slug: faireplace-com-charge-configuration-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Rental charge management including freeze periods, distribution references, notifications, regulations, reviews, audit logs, and meter associations. ## Key features - **Freeze Periods**: Legislative f'
  name: FairePlace Charges API
  slug: faireplace-com-charges-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'État des lieux: entry and exit inspections, room by room, with the condition of each element and its electronic signature.'
  name: FairePlace Condition Reports API
  slug: faireplace-com-condition-reports-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Contact management
  name: FairePlace Contacts API
  slug: faireplace-com-contacts-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Country reference data (ISO codes, lookups).
  name: FairePlace Countries API
  slug: faireplace-com-countries-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Coupon validation and redemption (free-signature / discount codes).
  name: FairePlace Coupons API
  slug: faireplace-com-coupons-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Credit system management. Credits allow owners to pay for platform services (e.g., lease signing) without having to enter their payment information each time. ## Features - Purchase credits via Stripe'
  name: FairePlace Credits API
  slug: faireplace-com-credits-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Documents attached to a lease.
  name: FairePlace Documents API
  slug: faireplace-com-documents-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Energy performance diagnostics (DPE)
  name: FairePlace Energy Diagnosis API
  slug: faireplace-com-energy-diagnosis-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Equipment management
  name: FairePlace Equipment API
  slug: faireplace-com-equipment-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Estate diagnostic documents management (lead, asbestos, electrical, gas, risk assessment, co-ownership rules). Diagnostics are attached to a property (estate) and can be automatically linked to lease '
  name: FairePlace Estate Diagnostics API
  slug: faireplace-com-estate-diagnostics-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Real estate unit (lot) management
  name: FairePlace Estates API
  slug: faireplace-com-estates-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Public token-based guest signature flow (no login): view the session, download the PDF, request an OTP, and sign. The guest token is carried in the URL path.'
  name: FairePlace Guest Signature API
  slug: faireplace-com-guest-signature-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: API health check endpoints
  name: FairePlace Health API
  slug: faireplace-com-health-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Inventory management
  name: FairePlace Inventory API
  slug: faireplace-com-inventory-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Key management
  name: FairePlace Keys API
  slug: faireplace-com-keys-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Management of regulatory and supplementary lease annexes. Annexes are the mandatory and optional documents that accompany a rental contract in compliance with French legislation (ALUR Law, Decrees 87-
  name: FairePlace Lease Annexes API
  slug: faireplace-com-lease-annexes-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Notice periods and congés (notice given by either party).
  name: FairePlace Lease Notices API
  slug: faireplace-com-lease-notices-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Ending a lease: termination record, forced termination, and effects on the property.'
  name: FairePlace Lease Termination API
  slug: faireplace-com-lease-termination-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Lease types and their configurations
  name: FairePlace Lease Types API
  slug: faireplace-com-lease-types-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Lease management
  name: FairePlace Leases API
  slug: faireplace-com-leases-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Tenant management. ## Dedicated tenant endpoints The endpoints under `/lessee/leases` are specifically designed to allow tenants to: - View their own leases - Sign their leases electronically - Downlo'
  name: FairePlace Lessees API
  slug: faireplace-com-lessees-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Management mandates (mandats de gestion) between a principal (owner/lessee) and a mandataire: create, attach a document, activate, and revoke.'
  name: FairePlace Mandates API
  slug: faireplace-com-mandates-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Media management (photos, PDF documents)
  name: FairePlace Media API
  slug: faireplace-com-media-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Meter (compteur) management for tracking consumption in properties. ## Key features - **Meter CRUD**: Create and manage physical meters (electricity, gas, water, heating, cooling) - **Sub-meter hierar'
  name: FairePlace Meters API
  slug: faireplace-com-meters-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Owner-claim flow: public token-based claim view, claim confirmation, and the authenticated start of an owner claim.'
  name: FairePlace Owner Claim API
  slug: faireplace-com-owner-claim-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Owner management
  name: FairePlace Owners API
  slug: faireplace-com-owners-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Checkout sessions, payment status, and payment confirmation.
  name: FairePlace Payments API
  slug: faireplace-com-payments-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Generation and retrieval of lease PDFs.
  name: FairePlace PDF API
  slug: faireplace-com-pdf-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Building/residence management
  name: FairePlace Places API
  slug: faireplace-com-places-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: The Public API from FairePlace — 6 operation(s) for public.
  name: FairePlace Public API
  slug: faireplace-com-public-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Unauthenticated free-tool widgets (no API key) powering the SEO calculators and document generators on faireplace.com. JSON endpoints return DTOs; the `/generate` and `/bordereau` endpoints stream a P
  name: FairePlace Public Tools API
  slug: faireplace-com-public-tools-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Recording and reading the rent payments of a lease.
  name: FairePlace Rent Payments API
  slug: faireplace-com-rent-payments-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Rent receipt (quittance de loyer) generation and management. Per Art. 21 of Loi 89-462, the landlord must provide a rent receipt free of charge upon tenant request. The receipt must clearly separate r
  name: FairePlace Rent Receipts API
  slug: faireplace-com-rent-receipts-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Country references, rent regulation checks, and rent control compliance
  name: FairePlace Rent Regulation & Rent Control API
  slug: faireplace-com-rent-regulation-rent-control-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Reminders sent to the landlord at the rent due date.
  name: FairePlace Rent Reminders API
  slug: faireplace-com-rent-reminders-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Lease rent revision (IRL indexation): simulate, record, list, and apply annual rent revisions on a lease.'
  name: FairePlace Rent Revisions API
  slug: faireplace-com-rent-revisions-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Room management
  name: FairePlace Rooms API
  slug: faireplace-com-rooms-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Security deposit (dépôt de garantie) management. Per Art. 22 of Loi 89-462: - Restitution within 1 month (conformity) or 2 months (non-conformity) after lease end - Maximum 20% retention for co-owners'
  name: FairePlace Security Deposits API
  slug: faireplace-com-security-deposits-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Building-related services
  name: FairePlace Services API
  slug: faireplace-com-services-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Electronic lease signing. These endpoints allow you to: - Initiate a signature process for a lease - List contracts pending signature - Request a signature (send OTP) - Validate an OTP and apply the s'
  name: FairePlace Signatures API
  slug: faireplace-com-signatures-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Stripe-facing endpoints (webhooks and checkout plumbing).
  name: FairePlace Stripe API
  slug: faireplace-com-stripe-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Allocation of a syndic fund call across the leases of a property.
  name: FairePlace Syndic Fund Allocations API
  slug: faireplace-com-syndic-fund-allocations-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Fund calls (appels de fonds) issued by a syndic.
  name: FairePlace Syndic Fund Calls API
  slug: faireplace-com-syndic-fund-calls-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Building management companies (syndics) and their relationship to a property.
  name: FairePlace Syndic Management API
  slug: faireplace-com-syndic-management-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Document templates attached to a lease type.
  name: FairePlace Templates API
  slug: faireplace-com-templates-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Property, room, and equipment types
  name: FairePlace Types API
  slug: faireplace-com-types-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: Subscription plan usage and limits (consumption summary).
  name: FairePlace Usage API
  slug: faireplace-com-usage-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Endpoints for receiving webhooks from external services. ## Stripe Webhooks The `/webhooks/stripe` endpoint receives Stripe events to: - Automatically credit accounts after successful purchase - Log i'
  name: FairePlace Webhooks API
  slug: faireplace-com-webhooks-api
- baseURL: https://api.faireplace.com/api
  baseurl_source: declared
  description: 'Endpoints reserved for Cloudflare workers (signature-orchestrator, etc.). These endpoints use API key authentication (`X-API-Key`) instead of Bearer API keys. They allow workers to: - Update individua'
  name: FairePlace Workers API
  slug: faireplace-com-workers-api
artifact_total: 68
asyncapis:
- description: ''
  name: Faireplace Com Webhooks
  slug: faireplace-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/faireplace-com/capabilities/faireplace-com-capability-edges.yml
  title: FairePlace Business Capability Map
  type: CapabilityMap
  url: capabilities/faireplace-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/faireplace-com/agentic-access/faireplace-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/faireplace-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/rules/faireplace-com-rules.yml
  title: ''
  type: Spectral
  url: rules/faireplace-com-rules.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/json-ld/faireplace-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faireplace-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/faireplace-com/vocabulary/faireplace-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faireplace-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/faireplace-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/asyncapi/faireplace-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/faireplace-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/data-model/faireplace-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faireplace-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/conventions/faireplace-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/faireplace-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/faireplace-com/authentication/faireplace-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faireplace-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/errors/faireplace-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faireplace-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/faireplace-com/conformance/faireplace-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faireplace-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faireplace-com/llms/faireplace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faireplace-com-llms.txt
- group: build
  href: https://artifacts.apis.io/faireplace-com/mcp/faireplace-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/faireplace-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/faireplace-com/mcp/faireplace-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/faireplace-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/faireplace-com/well-known/faireplace-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faireplace-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faireplace-com/hosts/faireplace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faireplace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faireplace-com/vendors/faireplace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faireplace-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.faireplace.com/home
- group: company
  title: ''
  type: Blog
  url: https://faireplace.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.faireplace.com/quickstart/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.faireplace.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.faireplace.com/api
- group: auth
  href: https://artifacts.apis.io/faireplace-com/security/faireplace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faireplace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faireplace.com/
created: '2026-11-07'
description: FairePlace is a French SaaS platform offering subscription‑free property‑management software for private landlords, SCI, agencies and fintechs. It provides compliant lease contracts, electronic eIDAS signatures, automated rent receipts, move‑in/out checklists, and a comprehensive REST API with over 500 operations for integration with third‑party services. The service is hosted in France on sovereign infrastructure and supports multiple pricing plans from free up to enterprise.
image: https://faireplace.com/og-default.png
jsonld:
- class_count: 120
  name: Faireplace Com Context
  property_count: 289
  slug: faireplace-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.faireplace.com.
  name: FairePlace MCP Server
  slug: faireplace-com-mcp-yml
modified: '2026-11-07'
name: FairePlace
nav: Providers
network: true
overview: 'FairePlace publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Amendment Documents API, Amendment Duration Details API, Amendment History API, and 53 more. Tagged areas include Property Management, Software-as-a-Service, French, and Real Estate.


  The FairePlace catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FairePlace''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: FairePlace API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 7
    warn: 16
  slug: faireplace-com-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 39.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 52.9
    discoverability: 66.7
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 56
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: FairePlace Authentication
  slug: faireplace-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FairePlace Domain Security
  slug: faireplace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: faireplace-com-manage-contact
  slug: faireplace-com-manage-contact
  url: https://artifacts.apis.io/faireplace-com/skills/faireplace-com-manage-contact.md
- name: faireplace-com-manage-owner
  slug: faireplace-com-manage-owner
  url: https://artifacts.apis.io/faireplace-com/skills/faireplace-com-manage-owner.md
- name: faireplace-com-purchase-credits
  slug: faireplace-com-purchase-credits
  url: https://artifacts.apis.io/faireplace-com/skills/faireplace-com-purchase-credits.md
- name: faireplace-com-record-rent-payment
  slug: faireplace-com-record-rent-payment
  url: https://artifacts.apis.io/faireplace-com/skills/faireplace-com-record-rent-payment.md
- name: faireplace-com-send-rent-receipt
  slug: faireplace-com-send-rent-receipt
  url: https://artifacts.apis.io/faireplace-com/skills/faireplace-com-send-rent-receipt.md
slug: faireplace-com
tags:
- Property Management
- Software-as-a-Service
- French
- Real Estate
website: https://faireplace.com/
---
