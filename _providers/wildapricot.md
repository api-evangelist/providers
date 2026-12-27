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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: WildApricot Agentic Access
  operation_count: 105
  slug: wildapricot-agentic-access
  summary_line: 105 operations · 52 acting
api_count: 29
apis:
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: Account management operations
  name: WildApricot Accounts API
  slug: wildapricot-accounts-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Attachments API from WildApricot — 3 operation(s) for attachments.
  name: WildApricot Attachments API
  slug: wildapricot-attachments-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: Contact/member management
  name: WildApricot Contacts API
  slug: wildapricot-contacts-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Contacts.SavedSearch API from WildApricot — 2 operation(s) for contacts.savedsearch.
  name: WildApricot Contacts.SavedSearch API
  slug: wildapricot-contacts-savedsearch-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Donation.CustomFields API from WildApricot — 2 operation(s) for donation.customfields.
  name: WildApricot Donation.CustomFields API
  slug: wildapricot-donation-customfields-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Emailing.Drafts API from WildApricot — 2 operation(s) for emailing.drafts.
  name: WildApricot Emailing.Drafts API
  slug: wildapricot-emailing-drafts-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Emailing.Operations API from WildApricot — 8 operation(s) for emailing.operations.
  name: WildApricot Emailing.Operations API
  slug: wildapricot-emailing-operations-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Emailing.SentEmailRecipients API from WildApricot — 1 operation(s) for emailing.sentemailrecipients.
  name: WildApricot Emailing.SentEmailRecipients API
  slug: wildapricot-emailing-sentemailrecipients-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Emailing.SentEmails API from WildApricot — 2 operation(s) for emailing.sentemails.
  name: WildApricot Emailing.SentEmails API
  slug: wildapricot-emailing-sentemails-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: Event and registration management
  name: WildApricot Events API
  slug: wildapricot-events-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Events.EventRegistrations API from WildApricot — 4 operation(s) for events.eventregistrations.
  name: WildApricot Events.EventRegistrations API
  slug: wildapricot-events-eventregistrations-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Events.EventRegistrationTypes API from WildApricot — 2 operation(s) for events.eventregistrationtypes.
  name: WildApricot Events.EventRegistrationTypes API
  slug: wildapricot-events-eventregistrationtypes-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.AuditLog API from WildApricot — 2 operation(s) for finances.auditlog.
  name: WildApricot Finances.AuditLog API
  slug: wildapricot-finances-auditlog-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.Donations API from WildApricot — 2 operation(s) for finances.donations.
  name: WildApricot Finances.Donations API
  slug: wildapricot-finances-donations-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.Invoices API from WildApricot — 4 operation(s) for finances.invoices.
  name: WildApricot Finances.Invoices API
  slug: wildapricot-finances-invoices-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.PaymentAllocations API from WildApricot — 1 operation(s) for finances.paymentallocations.
  name: WildApricot Finances.PaymentAllocations API
  slug: wildapricot-finances-paymentallocations-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.Payments API from WildApricot — 7 operation(s) for finances.payments.
  name: WildApricot Finances.Payments API
  slug: wildapricot-finances-payments-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.Refunds API from WildApricot — 2 operation(s) for finances.refunds.
  name: WildApricot Finances.Refunds API
  slug: wildapricot-finances-refunds-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Finances.Tenders API from WildApricot — 2 operation(s) for finances.tenders.
  name: WildApricot Finances.Tenders API
  slug: wildapricot-finances-tenders-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Internal.Features API from WildApricot — 1 operation(s) for internal.features.
  name: WildApricot Internal.Features API
  slug: wildapricot-internal-features-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Membership.Bundles API from WildApricot — 2 operation(s) for membership.bundles.
  name: WildApricot Membership.Bundles API
  slug: wildapricot-membership-bundles-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Membership.Groups API from WildApricot — 2 operation(s) for membership.groups.
  name: WildApricot Membership.Groups API
  slug: wildapricot-membership-groups-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Membership.Levels API from WildApricot — 2 operation(s) for membership.levels.
  name: WildApricot Membership.Levels API
  slug: wildapricot-membership-levels-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Membership.Operations API from WildApricot — 3 operation(s) for membership.operations.
  name: WildApricot Membership.Operations API
  slug: wildapricot-membership-operations-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The OnlineStore.Orders API from WildApricot — 2 operation(s) for onlinestore.orders.
  name: WildApricot OnlineStore.Orders API
  slug: wildapricot-onlinestore-orders-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The OnlineStore.Orders.Operations API from WildApricot — 1 operation(s) for onlinestore.orders.operations.
  name: WildApricot OnlineStore.Orders.Operations API
  slug: wildapricot-onlinestore-orders-operations-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The OnlineStore.Products API from WildApricot — 2 operation(s) for onlinestore.products.
  name: WildApricot OnlineStore.Products API
  slug: wildapricot-onlinestore-products-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Pictures API from WildApricot — 2 operation(s) for pictures.
  name: WildApricot Pictures API
  slug: wildapricot-pictures-api
- baseURL: https://api.wildapricot.org/v2.2
  baseurl_source: declared
  description: The Contacts Custom Fields API from WildApricot — 2 operation(s) for contacts custom fields.
  name: WildApricot Contacts Custom Fields API
  slug: wildapricot-contacts-custom-fields-api
artifact_total: 157
collections:
- collection_type: postman
  name: WildApricot Admin Accounts API
  slug: postman-wildapricot-accounts-api
- collection_type: postman
  name: WildApricot Admin Accounts Attachments API
  slug: postman-wildapricot-attachments-api
- collection_type: postman
  name: WildApricot Admin Accounts Contacts API
  slug: postman-wildapricot-contacts-api
- collection_type: postman
  name: WildApricot Admin Accounts Contacts.CustomFields API
  slug: postman-wildapricot-contacts-customfields-api
- collection_type: postman
  name: WildApricot Admin Accounts Contacts.SavedSearch API
  slug: postman-wildapricot-contacts-savedsearch-api
- collection_type: postman
  name: WildApricot Admin Accounts Donation.CustomFields API
  slug: postman-wildapricot-donation-customfields-api
- collection_type: postman
  name: WildApricot Admin Accounts Emailing.Drafts API
  slug: postman-wildapricot-emailing-drafts-api
- collection_type: postman
  name: WildApricot Admin Accounts Emailing.Operations API
  slug: postman-wildapricot-emailing-operations-api
- collection_type: postman
  name: WildApricot Admin Accounts Emailing.SentEmailRecipients API
  slug: postman-wildapricot-emailing-sentemailrecipients-api
- collection_type: postman
  name: WildApricot Admin Accounts Emailing.SentEmails API
  slug: postman-wildapricot-emailing-sentemails-api
- collection_type: postman
  name: WildApricot Admin Accounts Events API
  slug: postman-wildapricot-events-api
- collection_type: postman
  name: WildApricot Admin Accounts Events.EventRegistrations API
  slug: postman-wildapricot-events-eventregistrations-api
- collection_type: postman
  name: WildApricot Admin Accounts Events.EventRegistrationTypes API
  slug: postman-wildapricot-events-eventregistrationtypes-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.AuditLog API
  slug: postman-wildapricot-finances-auditlog-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.Donations API
  slug: postman-wildapricot-finances-donations-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.Invoices API
  slug: postman-wildapricot-finances-invoices-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.PaymentAllocations API
  slug: postman-wildapricot-finances-paymentallocations-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.Payments API
  slug: postman-wildapricot-finances-payments-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.Refunds API
  slug: postman-wildapricot-finances-refunds-api
- collection_type: postman
  name: WildApricot Admin Accounts Finances.Tenders API
  slug: postman-wildapricot-finances-tenders-api
- collection_type: postman
  name: WildApricot Admin Accounts Internal.Features API
  slug: postman-wildapricot-internal-features-api
- collection_type: postman
  name: WildApricot Admin Accounts Membership.Bundles API
  slug: postman-wildapricot-membership-bundles-api
- collection_type: postman
  name: WildApricot Admin Accounts Membership.Groups API
  slug: postman-wildapricot-membership-groups-api
- collection_type: postman
  name: WildApricot Admin Accounts Membership.Levels API
  slug: postman-wildapricot-membership-levels-api
- collection_type: postman
  name: WildApricot Admin Accounts Membership.Operations API
  slug: postman-wildapricot-membership-operations-api
- collection_type: postman
  name: WildApricot Admin Accounts OnlineStore.Orders API
  slug: postman-wildapricot-onlinestore-orders-api
- collection_type: postman
  name: WildApricot Admin Accounts OnlineStore.Orders.Operations API
  slug: postman-wildapricot-onlinestore-orders-operations-api
- collection_type: postman
  name: WildApricot Admin Accounts OnlineStore.Products API
  slug: postman-wildapricot-onlinestore-products-api
- collection_type: postman
  name: WildApricot Admin Accounts Pictures API
  slug: postman-wildapricot-pictures-api
- collection_type: open
  name: WildApricot Admin Accounts API
  slug: open-wildapricot-accounts-api
- collection_type: open
  name: WildApricot Admin API
  slug: open-wildapricot-admin-api
- collection_type: open
  name: WildApricot Admin Accounts Attachments API
  slug: open-wildapricot-attachments-api
- collection_type: open
  name: WildApricot Admin Accounts Contacts API
  slug: open-wildapricot-contacts-api
- collection_type: open
  name: WildApricot Admin Accounts Contacts.CustomFields API
  slug: open-wildapricot-contacts-customfields-api
- collection_type: open
  name: WildApricot Admin Accounts Contacts.SavedSearch API
  slug: open-wildapricot-contacts-savedsearch-api
- collection_type: open
  name: WildApricot Admin Accounts Donation.CustomFields API
  slug: open-wildapricot-donation-customfields-api
- collection_type: open
  name: WildApricot Admin Accounts Emailing.Drafts API
  slug: open-wildapricot-emailing-drafts-api
- collection_type: open
  name: WildApricot Admin Accounts Emailing.Operations API
  slug: open-wildapricot-emailing-operations-api
- collection_type: open
  name: WildApricot Admin Accounts Emailing.SentEmailRecipients API
  slug: open-wildapricot-emailing-sentemailrecipients-api
- collection_type: open
  name: WildApricot Admin Accounts Emailing.SentEmails API
  slug: open-wildapricot-emailing-sentemails-api
- collection_type: open
  name: WildApricot Admin Accounts Events API
  slug: open-wildapricot-events-api
- collection_type: open
  name: WildApricot Admin Accounts Events.EventRegistrations API
  slug: open-wildapricot-events-eventregistrations-api
- collection_type: open
  name: WildApricot Admin Accounts Events.EventRegistrationTypes API
  slug: open-wildapricot-events-eventregistrationtypes-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.AuditLog API
  slug: open-wildapricot-finances-auditlog-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.Donations API
  slug: open-wildapricot-finances-donations-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.Invoices API
  slug: open-wildapricot-finances-invoices-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.PaymentAllocations API
  slug: open-wildapricot-finances-paymentallocations-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.Payments API
  slug: open-wildapricot-finances-payments-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.Refunds API
  slug: open-wildapricot-finances-refunds-api
- collection_type: open
  name: WildApricot Admin Accounts Finances.Tenders API
  slug: open-wildapricot-finances-tenders-api
- collection_type: open
  name: WildApricot Admin Accounts Internal.Features API
  slug: open-wildapricot-internal-features-api
- collection_type: open
  name: WildApricot Admin Accounts Membership.Bundles API
  slug: open-wildapricot-membership-bundles-api
- collection_type: open
  name: WildApricot Admin Accounts Membership.Groups API
  slug: open-wildapricot-membership-groups-api
- collection_type: open
  name: WildApricot Admin Accounts Membership.Levels API
  slug: open-wildapricot-membership-levels-api
- collection_type: open
  name: WildApricot Admin Accounts Membership.Operations API
  slug: open-wildapricot-membership-operations-api
- collection_type: open
  name: WildApricot Admin Accounts OnlineStore.Orders API
  slug: open-wildapricot-onlinestore-orders-api
- collection_type: open
  name: WildApricot Admin Accounts OnlineStore.Orders.Operations API
  slug: open-wildapricot-onlinestore-orders-operations-api
- collection_type: open
  name: WildApricot Admin Accounts OnlineStore.Products API
  slug: open-wildapricot-onlinestore-products-api
- collection_type: open
  name: WildApricot Admin Accounts Pictures API
  slug: open-wildapricot-pictures-api
common:
- group: commercial
  href: https://artifacts.apis.io/wildapricot/plans/wildapricot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wildapricot-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/wildapricot/finops/wildapricot-finops.yml
  title: ''
  type: FinOps
  url: finops/wildapricot-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wildapricot/overview
- group: agent
  href: https://artifacts.apis.io/wildapricot/agentic-access/wildapricot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wildapricot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wildapricot/security/wildapricot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wildapricot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wildapricot/authentication/wildapricot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wildapricot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wildapricot/scopes/wildapricot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wildapricot-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wild-apricot
- group: company
  title: ''
  type: Website
  url: https://www.wildapricot.com/
- group: start
  title: ''
  type: Portal
  url: https://app.wildapricot.com/interfaces/api
- group: docs
  title: ''
  type: Documentation
  url: https://gethelp.wildapricot.com/en/articles/182
- group: start
  title: ''
  type: GettingStarted
  url: https://gethelp.wildapricot.com/en/articles/484
- group: auth
  title: ''
  type: Authentication
  url: https://gethelp.wildapricot.com/en/articles/484
- group: operate
  title: ''
  type: RateLimits
  url: https://gethelp.wildapricot.com/en/articles/182
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wildapricot.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wildapricot.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wildapricot.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://gethelp.wildapricot.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wildapricot.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WildApricot
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/wildapricot/refs/heads/main/rules/wildapricot-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wildapricot/refs/heads/main/vocabulary/wildapricot-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.wildapricot.com/features/integrations
- group: commercial
  href: https://artifacts.apis.io/wildapricot/terms/wildapricot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wildapricot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wildapricot/privacy/wildapricot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wildapricot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wildapricot/eligibility/wildapricot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wildapricot-eligibility.yml
created: '2025-02-17'
description: WildApricot is a cloud-based membership management software platform designed for associations, nonprofits, and clubs. It provides tools for managing members, events, email communications, online payments, and websites. The WildApricot Admin API provides programmatic access to all platform features including contacts, events, event registrations, membership levels, invoices, payments, donations, email campaigns, and store orders via a REST API secured with OAuth2.
examples:
- key_count: 13
  name: WildApricot Account Example
  slug: wildapricot-account-example
- key_count: 15
  name: WildApricot Audit  Log  Item Example
  slug: wildapricot-audit--log--item-example
- key_count: 8
  name: WildApricot Bundle Example
  slug: wildapricot-bundle-example
- key_count: 14
  name: WildApricot Contact Example
  slug: wildapricot-contact-example
- key_count: 13
  name: WildApricot Donation Example
  slug: wildapricot-donation-example
- key_count: 16
  name: WildApricot Email  Draft Example
  slug: wildapricot-email--draft-example
- key_count: 21
  name: WildApricot Event  Registration  Type Example
  slug: wildapricot-event--registration--type-example
- key_count: 22
  name: WildApricot Event  Registration Example
  slug: wildapricot-event--registration-example
- key_count: 20
  name: WildApricot Event Example
  slug: wildapricot-event-example
- key_count: 0
  name: WildApricot Invoice Example
  slug: wildapricot-invoice-example
- key_count: 9
  name: WildApricot Membership  Level Example
  slug: wildapricot-membership--level-example
- key_count: 20
  name: WildApricot Order Example
  slug: wildapricot-order-example
- key_count: 0
  name: WildApricot Payment Example
  slug: wildapricot-payment-example
features:
- description: Comprehensive member and contact database with custom fields, saved searches, and OData filtering.
  name: Contact Management
- description: Full event lifecycle management including registration types, waitlists, check-in, and capacity management.
  name: Event Management
- description: Configurable membership tiers with pricing, renewal periods, access restrictions, and bundle support.
  name: Membership Levels
- description: Integrated payment processing for membership fees, event registrations, donations, and store orders.
  name: Online Payments
- description: Built-in email campaign tool with draft management, recipient targeting, scheduling, and delivery tracking.
  name: Email Campaigns
- description: Track and manage charitable donations with custom fields and donor contact linking.
  name: Donation Management
- description: Self-service member portal for profile management, event registration, and membership renewals.
  name: Member Portal
- description: Simple online store for merchandise and product sales with order management.
  name: Store
finops:
- has_sources: false
  method: generated
  name: WildApricot Finops
  primary_unit: request
  service_category: API
  slug: wildapricot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wildapricot.png
integrations:
- description: WildApricot has a native QuickBooks integration for financial data sync and accounting workflows.
  name: QuickBooks
- description: WildApricot integrates with Zapier enabling no-code workflows connecting to 5000+ apps.
  name: Zapier
- description: Payments can be processed through Stripe as a payment gateway for online transactions.
  name: Stripe
- description: WildApricot supports PayPal as a payment gateway for member and event payments.
  name: PayPal
- description: WildApricot offers a WordPress integration for embedding member login and event lists.
  name: WordPress
- description: Member contact lists can be synced to Mailchimp for external email marketing campaigns.
  name: Mailchimp
json_schemas:
- name: Account
  property_count: 13
  slug: wildapricot-account
- name: AuditLogItem
  property_count: 15
  slug: wildapricot-audit--log--item
- name: Bundle
  property_count: 8
  slug: wildapricot-bundle
- name: Contact
  property_count: 14
  slug: wildapricot-contact
- name: Donation
  property_count: 13
  slug: wildapricot-donation
- name: EmailDraft
  property_count: 16
  slug: wildapricot-email--draft
- name: EventRegistrationType
  property_count: 21
  slug: wildapricot-event--registration--type
- name: EventRegistration
  property_count: 22
  slug: wildapricot-event--registration
- name: Event
  property_count: 20
  slug: wildapricot-event
- name: Invoice
  property_count: 9
  slug: wildapricot-invoice
- name: MembershipLevel
  property_count: 9
  slug: wildapricot-membership--level
- name: Order
  property_count: 20
  slug: wildapricot-order
- name: Payment
  property_count: 8
  slug: wildapricot-payment
json_structures:
- name: WildApricot Account Structure
  property_count: 13
  slug: wildapricot-account-structure
- name: WildApricot Audit  Log  Item Structure
  property_count: 15
  slug: wildapricot-audit--log--item-structure
- name: WildApricot Bundle Structure
  property_count: 8
  slug: wildapricot-bundle-structure
- name: WildApricot Contact Structure
  property_count: 14
  slug: wildapricot-contact-structure
- name: WildApricot Donation Structure
  property_count: 13
  slug: wildapricot-donation-structure
- name: WildApricot Email  Draft Structure
  property_count: 16
  slug: wildapricot-email--draft-structure
- name: WildApricot Event  Registration  Type Structure
  property_count: 21
  slug: wildapricot-event--registration--type-structure
- name: WildApricot Event  Registration Structure
  property_count: 22
  slug: wildapricot-event--registration-structure
- name: WildApricot Event Structure
  property_count: 20
  slug: wildapricot-event-structure
- name: WildApricot Invoice Structure
  property_count: 0
  slug: wildapricot-invoice-structure
- name: WildApricot Membership  Level Structure
  property_count: 9
  slug: wildapricot-membership--level-structure
- name: WildApricot Order Structure
  property_count: 20
  slug: wildapricot-order-structure
- name: WildApricot Payment Structure
  property_count: 0
  slug: wildapricot-payment-structure
jsonld:
- class_count: 10
  name: Wildapricot Context
  property_count: 101
  slug: wildapricot-context
layout: provider
modified: '2026-05-19'
name: WildApricot
nav: Providers
network: true
overview: 'WildApricot is listed with 29 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Attachments API, Contacts API, and 26 more. Tagged areas include Membership Management, Associations, Non-Profit, Event, and Payments.


  The WildApricot catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WildApricot''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, support, engineering blog, and 19 more developer resources.'
plans:
- name: WildApricot Plans Pricing
  plan_count: 3
  slug: wildapricot-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: WildApricot Rate Limits
  slug: wildapricot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WildApricot — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wildapricot-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: WildApricot API Rules
  rule_count: 35
  severity_counts:
    error: 11
    hint: 0
    info: 6
    warn: 18
  slug: wildapricot-spectral-rules
scopes:
- name: WildApricot Scopes
  scope_count: 1
  slug: wildapricot-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 27.3
    contract_quality: 24.7
    developer_ergonomics: 24.4
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 30
      marker_coverage: 100.0
      total: 30
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wildapricot/wildapricot-2026-06-20T201504.png
security:
- kind: authentication
  name: WildApricot Authentication
  slug: wildapricot-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: WildApricot Domain Security
  slug: wildapricot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wildapricot
tags:
- Membership Management
- Associations
- Non-Profit
- Event
- Payments
use_cases:
- description: Automate new member welcome workflows by monitoring contact creation events and sending personalized onboarding sequences.
  name: Member Onboarding Automation
- description: Sync WildApricot event registrations to CRM or marketing platforms for post-event follow-up campaigns.
  name: Event Registration Sync
- description: Query lapsed and soon-to-expire members to trigger renewal reminder emails or SMS notifications.
  name: Membership Renewal Reminders
- description: Extract invoice, payment, and donation data to build financial dashboards and audit reports.
  name: Financial Reporting
- description: Use the event check-in API to power custom badge printing or door access control at events.
  name: Badge and Check-In Systems
- description: Push member data to external directories, websites, or LDAP systems using the contacts API.
  name: Directory Integrations
website: https://www.wildapricot.com/
---
