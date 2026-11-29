---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The original Cobot REST API, still available and still the only surface that carries the webhook subscription API. Documented per-resource on dev.cobot.me/api-docs; Cobot directs new integrations to A
  name: Cobot API v1 (legacy)
  slug: cobot-api-v1
- description: A hosted, remote Model Context Protocol server operated by Cobot at api.cobot.me/mcp. It is live and OAuth 2.0 protected — an anonymous tools/list returns 401 with an RFC 9728 WWW-Authenticate challen
  name: Cobot MCP Server
  slug: cobot-mcp
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A long-term allocation of a resource to a membership or team.
  name: Cobot Allocation API
  slug: cobot-allocation-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Approving terms & conditions, privacy policies etc. as a member of a space.
  name: Cobot Approval API
  slug: cobot-approval-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A help desk article explaning an aspect of the space.
  name: Cobot Article API
  slug: cobot-article-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A booking of a resource in the booking calendar.
  name: Cobot Booking API
  slug: cobot-booking-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Booking credits are added to plans and give memberships free booking time or a fixed amount of free bookings. The hourly rate of a resource can also be customized.
  name: Cobot Booking Credit API
  slug: cobot-booking-credit-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Email customizations for emails that can be sent via Cobot.
  name: Cobot Built-in Email Customizations API
  slug: cobot-built-in-email-customizations-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Blocks off a space for member/external bookings and drop-in passes.
  name: Cobot Calendar Blocker API
  slug: cobot-calendar-blocker-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Members check in to a space for attendance tracking and for using up their time passes.
  name: Cobot Check In API
  slug: cobot-check-in-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Non-member contacts a space has.
  name: Cobot Contact API
  slug: cobot-contact-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Cost centers are used to categorize invoice items. Anything that can be invoiced can be assigned a cost center. When a service/charge is added to an invoice, its cost center will be assigned to the re
  name: Cobot Cost Center API
  slug: cobot-cost-center-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A trial space can be converted to a customer
  name: Cobot Customer API
  slug: cobot-customer-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A discount code can be used to offer a discount for various products in a space.
  name: Cobot Discount Code API
  slug: cobot-discount-code-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Purchased drop-in passes.
  name: Cobot Drop-In Pass API
  slug: cobot-drop-in-pass-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A purchase of drop-in-passes, currently only supports buying one pass at a time.
  name: Cobot Drop-In Pass Purchase API
  slug: cobot-drop-in-pass-purchase-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Drop-in pass templates are templates for drop-in passes that can be bought by visitors.
  name: Cobot Drop-In Pass Template API
  slug: cobot-drop-in-pass-template-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Spaces can run events for their members or the public. Events are created and later published by admins, at which point members are able to see and attend them. Admins can also create messages for eve
  name: Cobot Event API
  slug: cobot-event-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: After a resource has been enabled for external booking (see _External Resource_) it can be booked by visitors (non-members) using external booking endpoints. Making an external booking also results in
  name: Cobot External Booking API
  slug: cobot-external-booking-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A space's resources can be enabled for external booking, which means they can be booked by guests without a Cobot account or space membership. All resources enabled for external booking appear under e
  name: Cobot External Resource API
  slug: cobot-external-resource-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Invoices are automatically generated once a month, based on members' activity. In addition, manual invoices can be generated at any time.
  name: Cobot Invoice API
  slug: cobot-invoice-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Admins can send invoice reminders for overdue invoices.
  name: Cobot Invoice Reminder API
  slug: cobot-invoice-reminder-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Represents a person being a member in a space. Can optionally be connected to a User.
  name: Cobot Membership API
  slug: cobot-membership-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: The plans belonging to a membership. When a membership is signed up one of the space's plans is selected and a copy is created for the membership. A membership's plan can be customized or changed over
  name: Cobot Membership Plan API
  slug: cobot-membership-plan-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Social profile for a membership.
  name: Cobot Membership Profile API
  slug: cobot-membership-profile-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Navigation links allow you to embed 3rd party apps on a space's Cobot UI. See also the single page app endpoints.
  name: Cobot Navigation Link API
  slug: cobot-navigation-link-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Multiple spaces can form a network. This allows their members to access multiple spaces, for example to book resources.
  name: Cobot Network API
  slug: cobot-network-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: '*The payment API is in development. Endpoints may be missing or not working yet.* Payments allow any user (i.e. non-members) to pay for items on Cobot via the payment methods a space has set up. For n'
  name: Cobot Payment API
  slug: cobot-payment-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Spaces can set up payment methods that members can use to make payments to the space. Payment methods can be automated via a payment provider such as Stripe or manual (e.g. cash, bank transfer).
  name: Cobot Payment Method API
  slug: cobot-payment-method-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Products can be set up by a space and then used as booking extras or to create charges from. Examples are coffee, projectors, additional cleaning services etc.
  name: Cobot Product API
  slug: cobot-product-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A full or partial refund of an invoice.
  name: Cobot Refund API
  slug: cobot-refund-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A resource can be booked on an hourly basis using the booking calendar. Examples are conference rooms, presentation equipment, bikes etc.
  name: Cobot Resource API
  slug: cobot-resource-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Revenue accounts are used to categorize invoice items. Anything that can be invoiced can be assigned a revenue account. When a service/charge is added to an invoice, its revenue account will be assign
  name: Cobot Revenue Account API
  slug: cobot-revenue-account-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A single page app consists of HTML, CSS and JavaScript code. It can be embedded into the Cobot UI via navigation links.
  name: Cobot Single page app API
  slug: cobot-single-page-app-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A coworking space. Spaces can form a network to allow members access to multiple spaces.
  name: Cobot Space API
  slug: cobot-space-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Billing details of a space.
  name: Cobot Space Billing Details API
  slug: cobot-space-billing-details-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: The payment method a space uses to pay their Cobot subscription.
  name: Cobot Space Payment Method API
  slug: cobot-space-payment-method-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Preview of a to-be-created space.
  name: Cobot Space Preview API
  slug: cobot-space-preview-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Public profile information such as location, phone, website, social media links.
  name: Cobot Space Profile API
  slug: cobot-space-profile-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: How much a space pays Cobot, how many members they can have and the extras they have booked.
  name: Cobot Subscription API
  slug: cobot-subscription-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: The Team API from Cobot — 2 operation(s) for team.
  name: Cobot Team API
  slug: cobot-team-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: 'These URLs/URL templates enable API clients to provide links to the Cobot web interface without having to hard-code them. Each Url includes a unique, never changing `identifier` and either a `url` or '
  name: Cobot URL API
  slug: cobot-url-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A user is used to log in to Cobot via email/password. Users can be admins/members (see Membership) in multiple spaces.
  name: Cobot User API
  slug: cobot-user-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Confirms if a given email address is free to take.
  name: Cobot User Email Preview API
  slug: cobot-user-email-preview-api
artifact_total: 96
asyncapis:
- description: ''
  name: Cobot Webhooks
  slug: cobot-webhooks
collections:
- collection_type: open
  name: Cobot Allocation API
  slug: open-cobot-allocation-api
- collection_type: open
  name: Cobot Approval API
  slug: open-cobot-approval-api
- collection_type: open
  name: Cobot Article API
  slug: open-cobot-article-api
- collection_type: open
  name: Cobot Booking API
  slug: open-cobot-booking-api
- collection_type: open
  name: Cobot Booking Credit API
  slug: open-cobot-booking-credit-api
- collection_type: open
  name: Cobot Built-in Email Customizations API
  slug: open-cobot-built-in-email-customizations-api
- collection_type: open
  name: Cobot Calendar Blocker API
  slug: open-cobot-calendar-blocker-api
- collection_type: open
  name: Cobot Check In API
  slug: open-cobot-check-in-api
- collection_type: open
  name: Cobot Contact API
  slug: open-cobot-contact-api
- collection_type: open
  name: Cobot Cost Center API
  slug: open-cobot-cost-center-api
- collection_type: open
  name: Cobot Customer API
  slug: open-cobot-customer-api
- collection_type: open
  name: Cobot Discount Code API
  slug: open-cobot-discount-code-api
- collection_type: open
  name: Cobot Drop-In Pass API
  slug: open-cobot-drop-in-pass-api
- collection_type: open
  name: Cobot Drop-In Pass Purchase API
  slug: open-cobot-drop-in-pass-purchase-api
- collection_type: open
  name: Cobot Drop-In Pass Template API
  slug: open-cobot-drop-in-pass-template-api
- collection_type: open
  name: Cobot Event API
  slug: open-cobot-event-api
- collection_type: open
  name: Cobot External Booking API
  slug: open-cobot-external-booking-api
- collection_type: open
  name: Cobot External Resource API
  slug: open-cobot-external-resource-api
- collection_type: open
  name: Cobot Invoice API
  slug: open-cobot-invoice-api
- collection_type: open
  name: Cobot Invoice Reminder API
  slug: open-cobot-invoice-reminder-api
- collection_type: open
  name: Cobot Membership API
  slug: open-cobot-membership-api
- collection_type: open
  name: Cobot Membership Plan API
  slug: open-cobot-membership-plan-api
- collection_type: open
  name: Cobot Membership Profile API
  slug: open-cobot-membership-profile-api
- collection_type: open
  name: Cobot Navigation Link API
  slug: open-cobot-navigation-link-api
- collection_type: open
  name: Cobot Network API
  slug: open-cobot-network-api
- collection_type: open
  name: Cobot Payment API
  slug: open-cobot-payment-api
- collection_type: open
  name: Cobot Payment Method API
  slug: open-cobot-payment-method-api
- collection_type: open
  name: Cobot Product API
  slug: open-cobot-product-api
- collection_type: open
  name: Cobot Refund API
  slug: open-cobot-refund-api
- collection_type: open
  name: Cobot Resource API
  slug: open-cobot-resource-api
- collection_type: open
  name: Cobot Revenue Account API
  slug: open-cobot-revenue-account-api
- collection_type: open
  name: Cobot Single page app API
  slug: open-cobot-single-page-app-api
- collection_type: open
  name: Cobot Space API
  slug: open-cobot-space-api
- collection_type: open
  name: Cobot Space Billing Details API
  slug: open-cobot-space-billing-details-api
- collection_type: open
  name: Cobot Space Payment Method API
  slug: open-cobot-space-payment-method-api
- collection_type: open
  name: Cobot Space Profile API
  slug: open-cobot-space-profile-api
- collection_type: open
  name: Cobot Subscription API
  slug: open-cobot-subscription-api
- collection_type: open
  name: Cobot Team API
  slug: open-cobot-team-api
- collection_type: open
  name: Cobot URL API
  slug: open-cobot-url-api
- collection_type: open
  name: Cobot User API
  slug: open-cobot-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/cobot/plans/cobot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cobot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cobot/capabilities/cobot-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cobot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cobot/overlays/cobot-api2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cobot-api2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.cobot.me/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cobot.me/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cobot.me/api2
- group: docs
  title: ''
  type: APIReference
  url: https://dev.cobot.me/api2
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.cobot.me/page/extending-cobot
- group: operate
  title: ''
  type: Support
  url: https://www.cobot.me/en/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.cobot.me/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.cobot.me/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.cobot.me/rss/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cobot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cobot.me/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cobot.me/sign-up-space
- group: start
  title: ''
  type: Login
  url: https://www.cobot.me/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cobot.me/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cobot.me/en/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cobotstatus.me/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cobot.me/pages/api_changes
- group: build
  href: https://artifacts.apis.io/cobot/packages/cobot-packages.yml
  title: ''
  type: Packages
  url: packages/cobot-packages.yml
- group: build
  href: https://artifacts.apis.io/cobot/packages/cobot-packages.yml
  title: ''
  type: SDKs
  url: packages/cobot-packages.yml
- group: agent
  href: https://artifacts.apis.io/cobot/well-known/cobot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cobot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cobot/llms/cobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cobot-llms.txt
- group: agent
  href: https://artifacts.apis.io/cobot/mcp/cobot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cobot-mcp.yml
- group: build
  href: https://artifacts.apis.io/cobot/mcp/cobot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cobot-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/cobot/asyncapi/cobot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cobot-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cobot/conventions/cobot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/cobot/conformance/cobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cobot-conformance.yml
- group: design
  href: https://artifacts.apis.io/cobot/errors/cobot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cobot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cobot/lifecycle/cobot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cobot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cobot/data-model/cobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cobot-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cobot/changelog/cobot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cobot-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cobot/security/cobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cobot/authentication/cobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cobot/scopes/cobot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cobot-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/cobot/terms/cobot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cobot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cobot/privacy/cobot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cobot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cobot/eligibility/cobot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cobot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cobot/data-license/cobot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cobot-data-license.yml
created: '2026-08-09'
description: 'Cobot is coworking and flexible-workspace management software, built and operated by Upstream - Agile GmbH in Berlin, Germany. It runs the day-to-day of a coworking space or space network from one platform: memberships and plans, resource and meeting-room bookings, drop-in passes, events and ticketing, check-ins, automated invoicing and online payments, a white-label member portal and mobile app, analytics, and door access-control integrations (Kisi, Salto KS, Tapkey, Sensorberg, dormakaba Exivo). Cobot publishes a genuinely open developer surface: a 134-operation OpenAPI 3.1 contract for API 2 that follows the JSON:API standard, a legacy v1 REST API with a documented webhook event catalog, OAuth 2.0 with authorization-code + PKCE and dynamic client registration, OpenID Connect, an RFC 9727 api-catalog document, RFC 9728 protected-resource metadata, an llms.txt, and an OAuth-protected hosted MCP server at api.cobot.me/mcp.'
finops:
- has_sources: true
  method: derived
  name: Cobot Finops
  primary_unit: subscription
  service_category: ''
  slug: cobot-finops
  template: false
image: https://dev.cobot.me/api2_logo.webp
layout: provider
mcp_servers:
- description: Cobot operates a hosted, remote MCP server at https://api.cobot.me/mcp. It is UNDOCUMENTED — it appears in no Cobot docs page, no blog post, no llms.txt and no search result — and was found by probing
  name: Cobot MCP
  slug: cobot-mcp
modified: '2026-08-09'
name: Cobot
nav: Providers
network: true
overview: 'Cobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Allocation API, Approval API, Article API, and 41 more. Tagged areas include Company, Co-Working, Workspace Management, Space Management, and Real Estate.


  The Cobot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cobot''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Cobot Plans Pricing
  plan_count: 5
  slug: cobot-plans-pricing
- name: Cobot Price Estimates
  plan_count: 0
  slug: cobot-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Cobot API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 13
  slug: cobot-rules
scopes:
- name: Cobot Scopes
  scope_count: 60
  slug: cobot-scopes
  summary_line: 60 scopes · authorizationCode
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 19.5
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.75
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 66.1
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 60.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cobot/cobot-2026-08-17T080822.png
security:
- kind: authentication
  name: Cobot Authentication
  slug: cobot-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cobot Domain Security
  slug: cobot-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: cobot-book-a-meeting-room
  slug: cobot-book-a-meeting-room
- name: cobot-check-in-a-member
  slug: cobot-check-in-a-member
- name: cobot-invoice-a-member
  slug: cobot-invoice-a-member
slug: cobot
tags:
- Company
- Co-Working
- Workspace Management
- Space Management
- Real Estate
- Booking
- Reservations
- Membership
- Invoicing
- Payments
- Event
- Access Control
- Software-as-a-Service
- Germany
- JSON:API
- OAuth
- Authentication
website: https://www.cobot.me/
---
