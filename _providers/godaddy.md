---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 2
  name: GoDaddy Agentic Access
  operation_count: 135
  slug: godaddy-agentic-access
  summary_line: 135 operations · 72 acting · 2 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Actions API from GoDaddy — 2 operation(s) for actions.
  name: GoDaddy Actions API
  phrasing_intents:
  - id: getV2CustomersByCustomerIdDomainsByDomainActions
    intent: List recent actions on a domain
    question: What has been done on a domain recently?
  - id: deleteV2CustomersByCustomerIdDomainsByDomainActionsByType
    intent: Cancel the most recent action of a type
    question: Can I undo the most recent transfer on a domain?
  - id: getV2CustomersByCustomerIdDomainsByDomainActionsByType
    intent: Get the most recent action of a type
    question: When was the most recent transfer or renewal on a domain?
  phrasing_ops: 3
  slug: godaddy-actions-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Contacts API from GoDaddy — 1 operation(s) for contacts.
  name: GoDaddy Contacts API
  phrasing_intents:
  - id: patchV2CustomersByCustomerIdDomainsByDomainContacts
    intent: Update a domain's registrant contacts
    question: How do I change the registrant contact on a domain?
  phrasing_ops: 1
  slug: godaddy-contacts-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Domains API from GoDaddy — 24 operation(s) for domains.
  name: GoDaddy Domains API
  phrasing_intents:
  - id: list
    intent: List a shopper's domains
    question: Which domains are registered to my account?
  - id: getAgreement
    intent: Get the legal agreement for a TLD
    question: What legal agreement do I need to buy a .com domain?
  - id: available
    intent: Check if a domain is available
    question: Is the domain mybrand.com still available to buy?
  - id: availableBulk
    intent: Check several domains for availability
    question: Can I check a batch of domain names for availability at once?
  - id: ContactsValidate
    intent: Validate domain contact details
    question: Can I validate registrant and admin contact details before buying a domain?
  - id: purchase
    intent: Buy and register a domain
    question: How do I buy and register a new domain?
  - id: schema
    intent: Get the purchase schema for a TLD
    question: What contact fields do I need to submit to register a .net domain?
  - id: validate
    intent: Validate a domain purchase request
    question: Can I check my domain purchase details before submitting them?
  phrasing_ops: 58
  slug: godaddy-domains-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: API for auction-related actions exclusive to whitelisted partners.
  name: 'GoDaddy Expiry Auctions: Registrar Partners API'
  phrasing_intents:
  - id: getListings
    intent: List aftermarket auction listings
    question: Which domains are up for aftermarket auction?
  - id: deleteListings
    intent: Remove aftermarket auction listings
    question: How do I take a domain off the aftermarket auction?
  - id: addExpiryListings
    intent: List domains for aftermarket auction
    question: How do I list expiring domains in the aftermarket auction?
  phrasing_ops: 3
  slug: godaddy-expiry-auctions-registrar-partners-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Notifications API from GoDaddy — 4 operation(s) for notifications.
  name: GoDaddy Notifications API
  phrasing_intents:
  - id: getV2CustomersByCustomerIdDomainsNotifications
    intent: Get the next pending domain notification
    question: What is the next domain notification waiting for me to acknowledge?
  - id: getV2CustomersByCustomerIdDomainsNotificationsOptIn
    intent: List opted-in domain notification types
    question: Which domain notifications am I currently opted in to receive?
  - id: putV2CustomersByCustomerIdDomainsNotificationsOptIn
    intent: Opt in to domain notifications
    question: How do I start receiving domain notifications for certain types?
  - id: getV2CustomersByCustomerIdDomainsNotificationsSchemasByType
    intent: Get a domain notification schema
    question: What data does a particular domain notification type carry?
  - id: postV2CustomersByCustomerIdDomainsNotificationsByNotificationIdAcknowledge
    intent: Acknowledge a domain notification
    question: How do I mark a domain notification as acknowledged?
  phrasing_ops: 5
  slug: godaddy-notifications-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Abuse API from GoDaddy — 4 operation(s) for abuse.
  name: GoDaddy Abuse API
  phrasing_intents:
  - id: getTickets
    intent: List abuse tickets (v1)
    question: Which domains or IPs have been reported for abuse?
  - id: createTicket
    intent: Report abuse (v1)
    question: How do I report a phishing page on a domain?
  - id: getTicketInfo
    intent: Get an abuse ticket (v1)
    question: What is the status of a specific abuse ticket?
  - id: getTicketsV2
    intent: List abuse tickets (v2)
    question: Is there a v2 endpoint for listing abuse tickets?
  - id: createTicketV2
    intent: Report abuse (v2)
    question: How do I report a malicious site using the v2 abuse endpoint?
  - id: getTicketInfoV2
    intent: Get an abuse ticket (v2)
    question: What does the v2 endpoint return for one abuse ticket?
  phrasing_ops: 6
  slug: godaddy-abuse-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Agreements API from GoDaddy — 1 operation(s) for agreements.
  name: GoDaddy Agreements API
  phrasing_intents:
  - id: get
    intent: Get legal agreements by key
    question: How do I look up the text of a legal agreement by its key?
  phrasing_ops: 1
  slug: godaddy-agreements-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Certificates API from GoDaddy — 21 operation(s) for certificates.
  name: GoDaddy Certificates API
  phrasing_intents:
  - id: certificate_create
    intent: Order a new SSL certificate
    question: How do I order a new SSL certificate with a CSR?
  - id: certificate_validate
    intent: Validate a pending certificate order
    question: Can I validate a pending certificate order before placing it?
  - id: certificate_get
    intent: Check a certificate order's status
    question: Has my certificate order been approved yet?
  - id: certificate_action_retrieve
    intent: List a certificate's lifecycle actions
    question: What stateful actions have happened on a certificate order?
  - id: certificate_resend_email
    intent: Resend a certificate email
    question: Can I resend a verification email for a certificate?
  - id: certificate_alternate_email_address
    intent: Add an alternate email to a certificate order
    question: Can I add another email address to a certificate order?
  - id: certificate_resend_email_address
    intent: Resend a certificate email to a specific address
    question: Can I resend a certificate email to a different recipient email address?
  - id: certificate_email_history
    intent: List emails sent for a certificate
    question: Which emails have been sent for a certificate order?
  phrasing_ops: 24
  slug: godaddy-certificates-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Countries API from GoDaddy — 2 operation(s) for countries.
  name: GoDaddy Countries API
  phrasing_intents:
  - id: getCountries
    intent: List countries for a market
    question: Which countries are available in a given market?
  - id: getCountry
    intent: Get a country's details
    question: What are the state and country details for a country key?
  phrasing_ops: 2
  slug: godaddy-countries-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Customers API from GoDaddy — 5 operation(s) for customers.
  name: GoDaddy Customers API
  phrasing_intents:
  - id: getCustomerCertificatesByCustomerId
    intent: List a customer's certificates
    question: Which domain certificates are on a given customer account?
  - id: getCertificateDetailByCertIdentifier
    intent: Get a certificate's details
    question: What is the status of a specific SSL certificate?
  - id: getDomainInformationByCertificateId
    intent: Check domain verification for a certificate
    question: Has the domain been verified for a certificate?
  - id: getDomainDetailsByDomain
    intent: Get verification details for one domain
    question: How do I see the verification status of a single domain on a certificate?
  - id: getAcmeExternalAccountBinding
    intent: Get ACME external account binding keys
    question: Where do I get the HMAC key for ACME automation?
  phrasing_ops: 5
  slug: godaddy-customers-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Orders API from GoDaddy — 2 operation(s) for orders.
  name: GoDaddy Orders API
  phrasing_intents:
  - id: list
    intent: List my orders
    question: What orders have I placed recently?
  - id: get
    intent: Get an order
    question: What are the details of one order?
  phrasing_ops: 2
  slug: godaddy-orders-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Shoppers API from GoDaddy — 4 operation(s) for shoppers.
  name: GoDaddy Shoppers API
  phrasing_intents:
  - id: createSubaccount
    intent: Create a subaccount for a reseller
    question: How do I create a subaccount for a shopper under my reseller account?
  - id: get
    intent: Get a shopper's profile
    question: What are the details of a shopper profile?
  - id: update
    intent: Update a shopper's profile
    question: How do I change a shopper's email or name?
  - id: delete
    intent: Request deletion of a shopper profile
    question: How do I delete a shopper's profile?
  - id: getStatus
    intent: Check a shopper's profile status
    question: Is a shopper's profile active or inactive?
  - id: changePassword
    intent: Set a subaccount's password
    question: How do I set a subaccount's password?
  phrasing_ops: 6
  slug: godaddy-shoppers-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: The Subscriptions API from GoDaddy — 3 operation(s) for subscriptions.
  name: GoDaddy Subscriptions API
  phrasing_intents:
  - id: list
    intent: List a shopper's subscriptions
    question: Which subscriptions does a shopper have?
  - id: productGroups
    intent: List subscription product groups
    question: What product groups can I subscribe to?
  - id: cancel
    intent: Cancel a subscription
    question: How do I cancel a subscription?
  - id: get
    intent: Get a subscription
    question: What are the details of a subscription?
  - id: update
    intent: Update a subscription
    question: Can I change a subscription's payment profile?
  phrasing_ops: 5
  slug: godaddy-subscriptions-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: Indicative, non-committing operations for finding and checking domains. Use suggestDomains for natural-language queries and getDomainAvailability for specific domain verification. Both return indicati
  name: GoDaddy Discovery API
  phrasing_intents:
  - id: suggestDomains
    intent: Suggest available domains for a keyword
    question: What domain names are available for my business idea?
  - id: getDomainAvailability
    intent: Check a single domain's availability
    question: Is one specific domain still available to register?
  - id: checkAvailability
    intent: Check whether domains are available to register
    question: Is the domain I want still available to buy?
  phrasing_ops: 3
  slug: godaddy-discovery-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: 'Non-commercial async mutations on owned domain instances: contacts, nameservers, privacy, auto-renew, and transfer-lock. All sub-resources of /domain-names/{domain-name}. All mutations return a Domain'
  name: GoDaddy Domain Management API
  phrasing_intents:
  - id: updateNameservers
    intent: Replace a domain's nameservers
    question: How do I change the nameservers on a domain?
  - id: setAutoRenew
    intent: Turn auto-renew on or off for a domain
    question: How do I make sure a domain gets renewed before it expires?
  - id: setTransferLock
    intent: Lock or unlock a domain for transfer
    question: How do I prevent a domain from being transferred away?
  phrasing_ops: 3
  slug: godaddy-domain-management-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: Abstract operation polling. Poll GET /operations/{operationId} for any domain mutation until it reaches COMPLETED or FAILED. Operation IDs are unique across Registration, Renewal, and Transfer — clien
  name: GoDaddy Operations API
  phrasing_intents:
  - id: getOperation
    intent: Poll an asynchronous domain operation
    question: Has my domain registration or transfer finished?
  phrasing_ops: 1
  slug: godaddy-operations-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: CRUD operations on DNS records within the GoDaddy-managed zone. Sub-collection of /zones/{zone}. Changes are applied synchronously.
  name: GoDaddy Records API
  phrasing_intents:
  - id: listDNSRecords
    intent: List DNS records in a zone
    question: What A, MX and CNAME records exist for my domain?
  - id: createDNSRecord
    intent: Add a DNS record to a zone
    question: How do I point my domain's A record at an IP address?
  - id: replaceDNSRecord
    intent: Replace a DNS record in a zone
    question: How do I fully overwrite an existing DNS record by its ID?
  - id: deleteDNSRecord
    intent: Delete a DNS record from a zone
    question: How do I remove a DNS record from my domain's zone?
  phrasing_ops: 4
  slug: godaddy-records-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: Quote a domain registration. Returns a locked price, resolved settings, required agreements, and a single-use quoteToken. Free and read-only.
  name: GoDaddy Registration Quotes API
  phrasing_intents:
  - id: quoteDomainRegistration
    intent: Get a quote for a domain registration
    question: How much does it cost to register a new domain name?
  phrasing_ops: 1
  slug: godaddy-registration-quotes-api
- baseURL: https://api.godaddy.com
  baseurl_source: declared
  description: Top-level registration entity collection. Execute a domain registration by POSTing with a quoteToken, domain, period, and consent. Returns a Registration entity with links to the concrete poll URL (GE
  name: GoDaddy Registrations API
  phrasing_intents:
  - id: registerDomain
    intent: Register a domain from a quote
    question: How do I turn a domain quote into a registration?
  - id: getRegistration
    intent: Check a domain registration status
    question: Has my domain registration finished?
  phrasing_ops: 2
  slug: godaddy-registrations-api
artifact_total: 42
collections:
- collection_type: open
  name: Abuse API
  slug: open-godaddy-abuse
- collection_type: open
  name: Abuse Actions API
  slug: open-godaddy-actions-api
- collection_type: open
  name: Aftermarket API
  slug: open-godaddy-aftermarket
- collection_type: open
  name: API Collection
  slug: open-godaddy-agreements
- collection_type: open
  name: API Collection
  slug: open-godaddy-certificates
- collection_type: open
  name: Abuse Actions Contacts API
  slug: open-godaddy-contacts-api
- collection_type: open
  name: API Collection
  slug: open-godaddy-countries
- collection_type: open
  name: Abuse Actions Domains API
  slug: open-godaddy-domains-api
- collection_type: open
  name: Domains API
  slug: open-godaddy-domains
- collection_type: open
  name: 'Abuse Actions Expiry Auctions: Registrar Partners API'
  slug: open-godaddy-expiry-auctions-registrar-partners-api
- collection_type: open
  name: Abuse Actions Notifications API
  slug: open-godaddy-notifications-api
- collection_type: open
  name: API Collection
  slug: open-godaddy-orders
- collection_type: open
  name: API Collection
  slug: open-godaddy-shoppers
- collection_type: open
  name: API Collection
  slug: open-godaddy-subscriptions
- collection_type: open
  name: Abuse Actions v1 API
  slug: open-godaddy-v1-api
- collection_type: open
  name: Abuse Actions v2 API
  slug: open-godaddy-v2-api
common:
- group: commercial
  href: https://artifacts.apis.io/godaddy/plans/godaddy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/godaddy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/godaddy/rate-limits/godaddy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/godaddy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/godaddy/finops/godaddy-finops.yml
  title: ''
  type: FinOps
  url: finops/godaddy-finops.yml
- group: other
  href: https://artifacts.apis.io/godaddy/capabilities/godaddy-capability-edges.yml
  title: GoDaddy Business Capability Map
  type: CapabilityMap
  url: capabilities/godaddy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/godaddy/agentic-access/godaddy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/godaddy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/godaddy/security/godaddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godaddy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/godaddy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/godaddy
- group: company
  title: ''
  type: Website
  url: https://www.godaddy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.godaddy.com/doc
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.godaddy.com/getstarted
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.godaddy.com/legal/agreements/developer-api-terms
- group: operate
  title: ''
  type: Support
  url: https://developer.godaddy.com/support
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.godaddy.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.godaddy.com/resources/feed
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/godaddy/nodejs-hosting-agent-skill
created: '2026-03-16'
description: GoDaddy is a domain registrar and web hosting company offering REST APIs for domain registration, DNS management, certificates, shopper accounts, subscriptions, aftermarket auctions, and abuse reporting.
finops:
- has_sources: true
  method: generated
  name: GoDaddy Finops
  primary_unit: ''
  service_category: Domains / DNS / Hosting
  slug: godaddy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/godaddy.png
json_structures:
- name: GoDaddy Structure
  property_count: 0
  slug: godaddy-structure
layout: provider
modified: '2026-05-19'
name: GoDaddy
nav: Providers
network: true
overview: 'GoDaddy publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Actions API, Contacts API, Domains API, and 16 more. Tagged areas include Aftermarket, Certificates, DNS, Domains, and Hosting.


  The GoDaddy catalog on APIs.io includes 1 Spectral governance ruleset.


  GoDaddy''s developer surface includes documentation, getting-started guide, support, engineering blog, and 12 more developer resources.'
plans:
- name: GoDaddy Plans Pricing
  plan_count: 2
  slug: godaddy-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: GoDaddy Rate Limits
  slug: godaddy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: GoDaddy API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 13
  slug: godaddy-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.74
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 29.5
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 94.7
      derived: 0
      marker_coverage: 31.6
      total: 19
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/godaddy/godaddy-2026-06-20T181947.png
security:
- kind: domain-security
  name: GoDaddy Domain Security
  slug: godaddy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: godaddy
tags:
- Aftermarket
- Certificates
- DNS
- Domains
- Hosting
- Registrar
website: https://www.godaddy.com/
---
