---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: SkySlope Agentic Access
  operation_count: 38
  slug: skyslope-agentic-access
  summary_line: 38 operations · 19 acting
api_count: 3
apis:
- description: SkySlope's broader enterprise Transaction Management API, positioned for brokerages to query, extract, and build on top of their SkySlope transaction data for reporting tools, dashboards, and enterpri
  name: SkySlope Transaction Management API (BETA)
  slug: skyslope-transaction-management-api
- baseURL: https://offers.skyslope.com/offers-api
  baseurl_source: contract
  description: The Agents, Listings API from SkySlope — 1 operation(s) for agents, listings.
  name: SkySlope Agents, Listings API
  slug: skyslope-agents-listings-api
- baseURL: https://offers.skyslope.com/offers-api
  baseurl_source: contract
  description: The Auth API from SkySlope — 1 operation(s) for auth.
  name: SkySlope Auth API
  slug: skyslope-auth-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Buyer Agreements API from SkySlope — 1 operation(s) for buyer agreements.
  name: SkySlope Buyer Agreements API
  slug: skyslope-buyer-agreements-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Contacts API from SkySlope — 4 operation(s) for contacts.
  name: SkySlope Contacts API
  slug: skyslope-contacts-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Documents API from SkySlope — 5 operation(s) for documents.
  name: SkySlope Documents API
  slug: skyslope-documents-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Envelopes API from SkySlope — 1 operation(s) for envelopes.
  name: SkySlope Envelopes API
  slug: skyslope-envelopes-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Files API from SkySlope — 14 operation(s) for files.
  name: SkySlope Files API
  slug: skyslope-files-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Forms API from SkySlope — 1 operation(s) for forms.
  name: SkySlope Forms API
  slug: skyslope-forms-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Libraries API from SkySlope — 3 operation(s) for libraries.
  name: SkySlope Libraries API
  slug: skyslope-libraries-api
- baseURL: https://offers.skyslope.com/offers-api
  baseurl_source: contract
  description: The Offers API from SkySlope — 2 operation(s) for offers.
  name: SkySlope Offers API
  slug: skyslope-offers-api
- baseURL: https://offers.skyslope.com/offers-api
  baseurl_source: contract
  description: The Report API from SkySlope — 1 operation(s) for report.
  name: SkySlope Report API
  slug: skyslope-report-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Templates API from SkySlope — 1 operation(s) for templates.
  name: SkySlope Templates API
  slug: skyslope-templates-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Users API from SkySlope — 4 operation(s) for users.
  name: SkySlope Users API
  slug: skyslope-users-api
- baseURL: https://forms.skyslope.com/partner/api
  baseurl_source: declared
  description: The Webhooks API from SkySlope — 1 operation(s) for webhooks.
  name: SkySlope Webhooks API
  slug: skyslope-webhooks-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: '## Overview The Bulk Export endpoint provides high-performance streaming access to all sales and listings data. Unlike standard endpoints that return paginated results, this endpoint streams items to '
  name: SkySlope Bulk Export API
  slug: skyslope-bulk-export-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: The checklist type determines which fields are available. A checklist type belongs to an office and can only be used for a sale or a listing - not both. There's a separate endpoint for single office b
  name: SkySlope Checklists API
  slug: skyslope-checklists-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale can have earnest money deposit associated with it.
  name: SkySlope Earnest money deposit API
  slug: skyslope-earnest-money-deposit-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Each listing has one and only one primary agent assigned to it. If you want to assign co agents, look at **Listing Co Agents**.
  name: SkySlope Listing Agents API
  slug: skyslope-listing-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing must have one checklist type. The checklist type determines which fields are available. The listing's office determines which checklist types are available. You can not update a listing with
  name: SkySlope Listing Checklist Types API
  slug: skyslope-listing-checklist-types-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing can have from zero up to 5 co agents assigned. If you want to update the primary agent assigned, see **Listing Agents**.
  name: SkySlope Listing Co Agents API
  slug: skyslope-listing-co-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing can have commission referral data associated to it.
  name: SkySlope Listing Commission Referral API
  slug: skyslope-listing-commission-referral-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing can have commission data associated to it. Be sure to get the `addCommissionsToListingForm` before adding and the `updateListingCommissionsForm` before updating commission data since some fi
  name: SkySlope Listing Commissions API
  slug: skyslope-listing-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: 'A listing can have several different contacts associated with it: up to 5 seller contacts, one home warranty contact, and one miscellaneous contact. Be sure to get the `addContactsToListingForm` befor'
  name: SkySlope Listing Contacts API
  slug: skyslope-listing-contacts-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Custom fields for a listing.
  name: SkySlope Listing custom fields API
  slug: skyslope-listing-custom-fields-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Documents can be associated with a listing.
  name: SkySlope Listing Documents API
  slug: skyslope-listing-documents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing can belong to an office or the ALL office if not assigned to an office. The office determines which checklist types are available to it and which auditors can see it. This endpoint is only f
  name: SkySlope Listing Offices API
  slug: skyslope-listing-offices-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: 'Each listing has a property with the address and other data related to the physical property that is being listed. Be sure to get the `updateListingPropertyForm` before updating since some fields can '
  name: SkySlope Listing Properties API
  slug: skyslope-listing-properties-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing can have one referring agent.
  name: SkySlope Listing Referring Agents API
  slug: skyslope-listing-referring-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A listing can have a stage specified
  name: SkySlope Listing Stage API
  slug: skyslope-listing-stage-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Tiered (two-tier) commission endpoints for listings. Tiered and flat commissions are mutually exclusive. `isTieredCommission` is true when the listing has any commission tiers configured.
  name: SkySlope Listing Tiered Commissions API
  slug: skyslope-listing-tiered-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Manage transaction coordinators assigned to a listing.
  name: SkySlope Listing Transaction Coordinators API
  slug: skyslope-listing-transaction-coordinators-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: '## Overview A Listing represents a property being sold by the owner (seller side), before entering into contract with a buyer. Listings are the foundation of real estate transactions in SkySlope. ## K'
  name: SkySlope Listings API
  slug: skyslope-listings-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Every listing or sale belongs to an office. Offices determine which checklist types can be used for a sale or listing. Not all offices are available to all users. This only returns offices the given u
  name: SkySlope Offices API
  slug: skyslope-offices-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale can have additional commission information data associated to it.
  name: SkySlope Sale Additional Commissions Information Log API
  slug: skyslope-sale-additional-commissions-information-log-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Each sale has one and only one primary agent assigned to it. If you want to assign co agents, look at **Sale Co Agents**.
  name: SkySlope Sale Agents API
  slug: skyslope-sale-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: CDA (Commission Disbursement Authorization) document data for a Sale.
  name: SkySlope Sale CDA document data API
  slug: skyslope-sale-cda-document-data-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale must have one checklist type. The checklist type determines which fields are available. The sale's office determines which checklist types are available. You can not update a sale with a "Comme
  name: SkySlope Sale Checklist Types API
  slug: skyslope-sale-checklist-types-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale can have from zero up to 5 co agents assigned. If you want to update the primary agent assigned, see **Sale Agents**.
  name: SkySlope Sale Co Agents API
  slug: skyslope-sale-co-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Sale Commission Breakdowns describe how the commissions on a Sale are broken down. This may include payments to 3rd parties such as Transaction Coordinators, consultants, or other personnel. See the f
  name: SkySlope Sale Commission Breakdowns API
  slug: skyslope-sale-commission-breakdowns-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale can have commission referral data associated to it. Be sure to get the `commissionReferralForm` before adding or patching commission referral data since some fields can be configured to be requ
  name: SkySlope Sale Commission Referral API
  slug: skyslope-sale-commission-referral-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Sale Commission Splits describe how the Sales Commission is broken down between the primary Agent on the Sale and the Co-Agents on the sale.
  name: SkySlope Sale Commission Splits API
  slug: skyslope-sale-commission-splits-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: 'A sale can have commission data associated to it. Be sure to get the `addCommissionsToSaleForm` before adding and the `updateSaleCommissionsForm` before updating commission data since some fields can '
  name: SkySlope Sale Commissions API
  slug: skyslope-sale-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale can have several different contacts associated with it. Be sure to get the `updateSaleContactForm` before updating a contact since some fields can be configured to be required or not and that c
  name: SkySlope Sale Contacts API
  slug: skyslope-sale-contacts-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Custom fields for a sale.
  name: SkySlope Sale custom fields API
  slug: skyslope-sale-custom-fields-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Documents can be associated with a sale.
  name: SkySlope Sale Documents API
  slug: skyslope-sale-documents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: 'A sale can belong to an office or the ALL office if not assigned to an office. The office determines which checklist types are available to it and which auditors can see it. This endpoint is only for '
  name: SkySlope Sale Offices API
  slug: skyslope-sale-offices-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Each sale has a property with the address and other data related to the physical property that is being listed. Be sure to get the `updateSalePropertyForm` before updating since some fields can be con
  name: SkySlope Sale Properties API
  slug: skyslope-sale-properties-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A Sale can have one referring agent.
  name: SkySlope Sale Referring Agents API
  slug: skyslope-sale-referring-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: A sale can have a stage specified
  name: SkySlope Sale Stage API
  slug: skyslope-sale-stage-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Tiered (two-tier) commission endpoints for sales. Tiered and flat commissions are mutually exclusive. The response includes the stored `officeGrossCommission` (read from tblTransaction.OfficeGrossComm
  name: SkySlope Sale Tiered Commissions API
  slug: skyslope-sale-tiered-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Manage transaction coordinators assigned to a sale.
  name: SkySlope Sale Transaction Coordinators API
  slug: skyslope-sale-transaction-coordinators-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: '## Overview A Sale represents a real estate transaction that is under contract or completed. Sales can represent either buyer-side or seller-side transactions, or both sides in a double-ended deal. ##'
  name: SkySlope Sales API
  slug: skyslope-sales-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Stage determines the phase of sale or a listing
  name: SkySlope Stages API
  slug: skyslope-stages-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: 'Subscriber resources include the users and transaction types that are available to a broker. WARNING: This endpoint is deprecated. Please use the **Users** endpoint to get users.'
  name: SkySlope Subscriber Resources API
  slug: skyslope-subscriber-resources-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: Machine-readable terminology reference. Returns the stable code -> display label mapping for your resolved context so you can render the correct terms (US by default, Canadian when opted in) without h
  name: SkySlope Terminology API
  slug: skyslope-terminology-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 listing commission endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Listing Commissions API
  slug: skyslope-v2-listing-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 listing contact endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Listing Contacts API
  slug: skyslope-v2-listing-contacts-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 listing property endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Listing Properties API
  slug: skyslope-v2-listing-properties-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 listing referring agent endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Listing Referring Agents API
  slug: skyslope-v2-listing-referring-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 tiered (two-tier) commission endpoints for listings.
  name: SkySlope V2 Listing Tiered Commissions API
  slug: skyslope-v2-listing-tiered-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 listing endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Listings API
  slug: skyslope-v2-listings-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 sale commission endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Sale Commissions API
  slug: skyslope-v2-sale-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 sale contact endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Sale Contacts API
  slug: skyslope-v2-sale-contacts-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 sale property endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Sale Properties API
  slug: skyslope-v2-sale-properties-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 sale referring agent endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Sale Referring Agents API
  slug: skyslope-v2-sale-referring-agents-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 tiered (two-tier) commission endpoints for sales.
  name: SkySlope V2 Sale Tiered Commissions API
  slug: skyslope-v2-sale-tiered-commissions-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: V2 sale endpoints using MongoDB-backed managed fields.
  name: SkySlope V2 Sales API
  slug: skyslope-v2-sales-api
- baseURL: https://api.skyslope.com
  baseurl_source: declared
  description: The property type indicates the type of property (residential, commerical, etc.). Subtype indicates a specific type of property type. There are separate endpoints for getting property types and proper
  name: SkySlope Property Types API
  slug: skyslope-property-types-api
artifact_total: 97
collections:
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings API
  slug: open-skyslope-agents-listings-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Auth API
  slug: open-skyslope-auth-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Buyer Agreements API
  slug: open-skyslope-buyer-agreements-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Contacts API
  slug: open-skyslope-contacts-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Documents API
  slug: open-skyslope-documents-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Envelopes API
  slug: open-skyslope-envelopes-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Files API
  slug: open-skyslope-files-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Forms API
  slug: open-skyslope-forms-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Libraries API
  slug: open-skyslope-libraries-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Offers API
  slug: open-skyslope-offers-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Report API
  slug: open-skyslope-report-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Templates API
  slug: open-skyslope-templates-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Users API
  slug: open-skyslope-users-api
- collection_type: open
  name: SkySlope Partnership API Reference Agents, Listings Webhooks API
  slug: open-skyslope-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/skyslope/rules/skyslope-rules.yml
  title: ''
  type: Spectral
  url: rules/skyslope-rules.yml
- group: design
  href: https://artifacts.apis.io/skyslope/json-ld/skyslope-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skyslope-context.jsonld
- group: design
  href: https://artifacts.apis.io/skyslope/vocabulary/skyslope-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skyslope-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skyslope/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skyslope/data-model/skyslope-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skyslope-data-model.yml
- group: design
  href: https://artifacts.apis.io/skyslope/errors/skyslope-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skyslope-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skyslope/conformance/skyslope-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skyslope-conformance.yml
- group: other
  href: https://artifacts.apis.io/skyslope/overlays/skyslope-agents-listings-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skyslope-agents-listings-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skyslope/llms/skyslope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyslope-llms.txt
- group: other
  href: https://artifacts.apis.io/skyslope/hosts/skyslope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skyslope-hosts.yml
- group: build
  href: https://artifacts.apis.io/skyslope/integrations/skyslope-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skyslope-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skyslope/vendors/skyslope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skyslope-vendors.yml
- group: build
  href: https://artifacts.apis.io/skyslope/packages/skyslope-packages.yml
  title: ''
  type: SDKs
  url: packages/skyslope-packages.yml
- group: build
  href: https://artifacts.apis.io/skyslope/packages/skyslope-packages.yml
  title: ''
  type: Packages
  url: packages/skyslope-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skyslope.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.skyslope.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skyslope.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://skyslope.com/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://skyslope.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://skyslope.com/blog/?category=press-release
- group: start
  title: ''
  type: GettingStarted
  url: https://skyslope.com/product/whats-new-in-books-deal-setup-exports-more/
- group: auth
  href: https://artifacts.apis.io/skyslope/authentication/skyslope-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skyslope-authentication.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://skyslope.com/feed/
- group: other
  href: https://artifacts.apis.io/skyslope/capabilities/skyslope-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/skyslope-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skyslope/agentic-access/skyslope-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skyslope-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/skyslope/security/skyslope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyslope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skyslope.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skyslope
- group: docs
  title: ''
  type: Documentation
  url: https://forms.skyslope.com/partner/api/docs
- group: docs
  title: ''
  type: Documentation
  url: https://skyslope.com/general/unlocking-the-power-of-your-data/
- group: commercial
  href: https://artifacts.apis.io/skyslope/plans/skyslope-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skyslope-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skyslope/rate-limits/skyslope-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skyslope-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skyslope/finops/skyslope-finops.yml
  title: ''
  type: FinOps
  url: finops/skyslope-finops.yml
created: '2026-07-04'
description: SkySlope is a real estate transaction management and digital forms platform used by brokerages, teams, and agents across the U.S. and Canada to store, manage, and audit transaction documents for compliance, prepare and e-sign forms, and manage offers. SkySlope exposes a partner-oriented public API program - a Partnership / Forms API (OAuth 2.0 authorization-code flow with PKCE) for creating and managing listing and transaction files, documents, contacts, envelopes, forms libraries, and templates; an Offers API (OAuth 2.0 client-credentials flow) for retrieving listings, offers, and offer/listing analytics from SkySlope Offers; and a broader Transaction Management API (BETA) positioned for brokerages to query and extract their SkySlope data for reporting and enterprise integration. API access is partner/brokerage-gated - reference documentation is public but obtaining OAuth client credentials requires working with SkySlope.
finops:
- has_sources: true
  method: generated
  name: SkySlope Finops
  primary_unit: ''
  service_category: Real Estate Transaction Management
  slug: skyslope-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skyslope.png
json_schemas:
- name: RESOOffer
  property_count: 7
  slug: skyslope-resooffer
jsonld:
- class_count: 120
  name: Skyslope Context
  property_count: 187
  slug: skyslope-context
layout: provider
modified: '2026-10-06'
name: SkySlope
nav: Providers
network: true
overview: 'SkySlope publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 69 APIs, including Agents, Listings API, Auth API, Buyer Agreements API, and 66 more. Tagged areas include Real Estate, Transaction Management, Digital Forms, E-Signature, and Compliance.


  The SkySlope catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SkySlope''s developer surface includes support, pricing, engineering blog, getting-started guide, authentication, documentation, and 27 more developer resources.'
plans:
- name: SkySlope Plans Pricing
  plan_count: 3
  slug: skyslope-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: SkySlope Rate Limits
  slug: skyslope-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SkySlope API Rules
  rule_count: 66
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 18
  slug: skyslope-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.25
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.2
    catalog_earned_first_party: 0.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.5
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 68
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skyslope/skyslope-2026-09-02T155819.png
security:
- kind: authentication
  name: SkySlope Authentication
  slug: skyslope-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: SkySlope Domain Security
  slug: skyslope-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: skyslope-add-commissions-to-sale
  slug: skyslope-add-commissions-to-sale
- name: skyslope-add-document-to-sale
  slug: skyslope-add-document-to-sale
- name: skyslope-add-user-to-group
  slug: skyslope-add-user-to-group
- name: skyslope-create-and-retrieve-listing
  slug: skyslope-create-and-retrieve-listing
- name: skyslope-create-and-retrieve-sale
  slug: skyslope-create-and-retrieve-sale
slug: skyslope
tags:
- Real Estate
- Transaction Management
- Digital Forms
- E-Signature
- Compliance
- PropTech
- Documents
website: https://skyslope.com
---
