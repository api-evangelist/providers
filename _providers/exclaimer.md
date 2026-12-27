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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 10
apis:
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The End Users API from Exclaimer — 1 operation(s) for end users.
  name: Exclaimer End Users API
  phrasing_intents:
  - id: put10EndUsers
    intent: Add or update an end user
    question: How do I store a custom user's details in Exclaimer Cloud?
  - id: get10EndUsers
    intent: List custom end users
    question: Which custom end users have I stored in Exclaimer Cloud?
  phrasing_ops: 2
  slug: exclaimer-end-users-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Mailboxes API from Exclaimer — 1 operation(s) for mailboxes.
  name: Exclaimer Mailboxes API
  phrasing_intents:
  - id: get10SubscriptionsBySubscriptionIDMailboxCount
    intent: Get the mailbox count for a subscription
    question: How many unique mailboxes were applied to a subscription in the last 30 days?
  - id: put10SubscriptionsBySubscriptionIDMailboxCount
    intent: Update the mailbox count for a subscription
    question: How do I change the number of mailboxes allowed on a subscription?
  phrasing_ops: 2
  slug: exclaimer-mailboxes-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Miscellaneous API from Exclaimer — 2 operation(s) for miscellaneous.
  name: Exclaimer Miscellaneous API
  phrasing_intents:
  - id: get10MailboxAllocation
    intent: Check mailbox allocation usage
    question: How many mailboxes does my API user have allocated?
  - id: get10Status
    intent: Check the API server status
    question: Is the Exclaimer Cloud API up and responding?
  phrasing_ops: 2
  slug: exclaimer-miscellaneous-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The MSP API from Exclaimer — 4 operation(s) for msp.
  name: Exclaimer MSP API
  phrasing_intents:
  - id: post10MspSubscriptions
    intent: Create an MSP subscription
    question: How do I provision a new managed service provider subscription?
  - id: get10MspSubscriptions
    intent: List MSP subscriptions
    question: Which managed service provider subscriptions do I have?
  - id: get10MspSubscriptionsBySubscriptionID
    intent: Get an MSP subscription
    question: What are the details of one MSP subscription?
  - id: get10MspSubscriptionsBySubscriptionIDStatus
    intent: Check an MSP subscription's status
    question: Is my managed service provider subscription active and onboarded?
  - id: get10MspSubscriptionsBySubscriptionIDSendersJson
    intent: Get sender usage for an MSP subscription
    question: How many senders used each mailbox in an MSP subscription last month?
  phrasing_ops: 5
  slug: exclaimer-msp-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Reference Resources API from Exclaimer — 3 operation(s) for reference resources.
  name: Exclaimer Reference Resources API
  phrasing_intents:
  - id: get10ReferenceDataCenters
    intent: List data centers and their provider support
    question: Which data centers can I provision tenants into for Office 365?
  - id: get10ReferenceSkus
    intent: List subscription SKU codes
    question: What SKU codes do I use to add a subscription?
  - id: get10ReferenceTiers
    intent: List tier codes for subscriptions
    question: What tier codes can I use when adding a subscription?
  phrasing_ops: 3
  slug: exclaimer-reference-resources-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Resellers API from Exclaimer — 1 operation(s) for resellers.
  name: Exclaimer Resellers API
  phrasing_intents:
  - id: put10Resellers
    intent: Add or update a reseller
    question: How do I store custom user details for a reseller?
  - id: get10Resellers
    intent: List my resellers
    question: Which resellers have I added to Exclaimer Cloud?
  phrasing_ops: 2
  slug: exclaimer-resellers-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Subscription Transfers API from Exclaimer — 3 operation(s) for subscription transfers.
  name: Exclaimer Subscription Transfers API
  phrasing_intents:
  - id: put10SubscriptionsBySubscriptionIDTransferCancel
    intent: Cancel a subscription transfer
    question: How do I stop a subscription transfer that's still pending?
  - id: post10SubscriptionsTransferClaim
    intent: Claim a subscription transfer
    question: How do I take ownership of a subscription another partner owns?
  - id: post10SubscriptionsBySubscriptionIDTransfer
    intent: Start a subscription transfer
    question: How do I hand over a subscription to another partner?
  phrasing_ops: 3
  slug: exclaimer-subscription-transfers-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Subscription Users API from Exclaimer — 4 operation(s) for subscription users.
  name: Exclaimer Subscription Users API
  phrasing_intents:
  - id: post10SubscriptionsBySubscriptionIDUsers
    intent: Add a user to a subscription
    question: How do I add a new user to a subscription?
  - id: get10SubscriptionsBySubscriptionIDUsers
    intent: List users on a subscription
    question: Who is signed up for a particular subscription?
  - id: delete10SubscriptionsBySubscriptionIDUsersByUserID
    intent: Remove a user from a subscription
    question: How do I take a user off one subscription without deleting them from others?
  - id: get10SubscriptionsUsers
    intent: List all subscription users across subscriptions
    question: Which users have access to any of my subscriptions, and with what roles?
  - id: put10SubscriptionsBySubscriptionIDUsersByUserIDRoles
    intent: Change a user's roles on a subscription
    question: How do I change a user's roles on a subscription?
  phrasing_ops: 5
  slug: exclaimer-subscription-users-api
- baseURL: https://cloudapi.exclaimer.com/exclaimerapi
  baseurl_source: declared
  description: The Subscriptions API from Exclaimer — 13 operation(s) for subscriptions.
  name: Exclaimer Subscriptions API
  phrasing_intents:
  - id: put10SubscriptionsBySubscriptionIDActivateFull
    intent: Convert a trial subscription to full
    question: How do I turn a trial subscription into a full subscription?
  - id: post10Subscriptions
    intent: Create a subscription (legacy V1)
    question: How do I create a new subscription with the deprecated V1 API?
  - id: get10Subscriptions
    intent: List subscriptions
    question: Which subscriptions do I have in Exclaimer Cloud?
  - id: postV20Subscriptions
    intent: Create a subscription (V2 with SKU)
    question: How do I create a subscription using the V2 SKU-based API?
  - id: put10SubscriptionsBySubscriptionIDDeactivate
    intent: Deactivate a subscription
    question: How do I temporarily stop a subscription without ending it?
  - id: put10SubscriptionsBySubscriptionIDEnd
    intent: End a subscription
    question: How do I permanently end a subscription?
  - id: post10SubscriptionsBySubscriptionIDMigrate
    intent: Migrate a subscription to a new reseller or end user
    question: How do I transfer a subscription to a different reseller?
  - id: put10SubscriptionsBySubscriptionIDReactivate
    intent: Reactivate a deactivated or ended subscription
    question: How do I bring a deactivated subscription back online?
  phrasing_ops: 15
  slug: exclaimer-subscriptions-api
artifact_total: 31
collections:
- collection_type: open
  name: Exclaimer Cloud API — End Users
  slug: open-exclaimer-end-users
- collection_type: open
  name: Exclaimer Cloud API — Mailboxes
  slug: open-exclaimer-mailboxes
- collection_type: open
  name: Exclaimer Cloud API — Miscellaneous
  slug: open-exclaimer-miscellaneous
- collection_type: open
  name: Exclaimer Cloud API — MSP
  slug: open-exclaimer-msp
- collection_type: open
  name: Exclaimer Cloud API — Reference Resources
  slug: open-exclaimer-reference-resources
- collection_type: open
  name: Exclaimer Cloud API — Resellers
  slug: open-exclaimer-resellers
- collection_type: open
  name: Exclaimer Cloud API — Subscription Transfers
  slug: open-exclaimer-subscription-transfers
- collection_type: open
  name: Exclaimer Cloud API — Subscription Users
  slug: open-exclaimer-subscription-users
- collection_type: open
  name: Exclaimer Cloud API — Subscriptions
  slug: open-exclaimer-subscriptions
common:
- group: operate
  href: https://artifacts.apis.io/exclaimer/rate-limits/exclaimer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exclaimer-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/exclaimer/capabilities/exclaimer-capability-edges.yml
  title: Exclaimer Business Capability Map
  type: CapabilityMap
  url: capabilities/exclaimer-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/exclaimer/overlays/exclaimer-cloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/exclaimer-cloud-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/exclaimer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://exclaimer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://exclaimer.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://exclaimer.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://go.exclaimer.com/trial
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.exclaimer.com/hc/en-gb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exclaimer.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exclaimer.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.exclaimer.com/
- group: design
  href: https://artifacts.apis.io/exclaimer/lifecycle/exclaimer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exclaimer-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://exclaimer.com/product/security/
- group: auth
  href: https://artifacts.apis.io/exclaimer/security/exclaimer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exclaimer-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.exclaimer.com/p/Welcome
- group: auth
  href: https://artifacts.apis.io/exclaimer/security/exclaimer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exclaimer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exclaimer/well-known/exclaimer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exclaimer-security.txt
- group: agent
  href: https://artifacts.apis.io/exclaimer/well-known/exclaimer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exclaimer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/exclaimer/security/exclaimer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exclaimer-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloudapi.exclaimer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.exclaimer.com/hc/en-gb
- group: docs
  title: ''
  type: APIReference
  url: https://cloudapi.exclaimer.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.exclaimer.com/hc/en-gb/articles/360050643511-Onboarding-Connect-to-Microsoft-365
- group: operate
  title: ''
  type: Support
  url: https://support.exclaimer.com/hc/en-gb
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exclaimerltd
- group: operate
  href: https://artifacts.apis.io/exclaimer/changelog/exclaimer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/exclaimer-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://exclaimer.com/support/discontinued/
- group: agent
  href: https://artifacts.apis.io/exclaimer/llms/exclaimer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exclaimer-llms.txt
- group: commercial
  href: https://artifacts.apis.io/exclaimer/plans/exclaimer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exclaimer-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/exclaimer/terms/exclaimer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exclaimer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exclaimer/privacy/exclaimer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exclaimer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exclaimer/compliance/exclaimer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exclaimer-compliance.yml
- group: other
  href: https://artifacts.apis.io/exclaimer/eligibility/exclaimer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exclaimer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/exclaimer/ai-preferences/exclaimer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/exclaimer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/exclaimer/data-license/exclaimer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exclaimer-data-license.yml
created: '2026-07-17'
description: Exclaimer is an email signature management platform used by IT, marketing, and sales teams to centrally create, deploy, and govern corporate email signatures across Microsoft 365, Microsoft Exchange, and Google Workspace. It manages signatures for more than 9 million email accounts, adding campaign banners, meeting-branding backgrounds, click-tracking analytics, directory synchronization with Azure AD and Google Directory, and role-based access control. Exclaimer publishes the Exclaimer Cloud API — a partner/distributor provisioning REST API documented at cloudapi.exclaimer.com with a machine- readable OpenAPI 3.0.1 definition covering subscriptions, MSP subscriptions, subscription users, resellers, end users, mailbox counts, subscription transfers and reference data. It operates a multi-region Exclaimer Cloud with a real-time status page and a strong security and compliance program (SOC 2 Type II, ISO 27001/27018, HIPAA, PCI DSS, CSA STAR, Cyber Essentials).
finops:
- has_sources: true
  method: derived
  name: Exclaimer Finops
  primary_unit: user / month, billed annually
  service_category: ''
  slug: exclaimer-finops
  template: false
image: https://exclaimer.com/img/og-image.jpg
layout: provider
modified: '2026-08-13'
name: Exclaimer
nav: Providers
network: true
overview: 'Exclaimer publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including End Users API, Mailboxes API, Miscellaneous API, and 6 more. Tagged areas include Company, Email, Email Signatures, Email Signature Management, and Microsoft 365.


  The Exclaimer catalog on APIs.io includes 1 Spectral governance ruleset.


  Exclaimer''s developer surface includes pricing, engineering blog, signup flow, documentation, API reference, getting-started guide, support, and 29 more developer resources.'
plans:
- name: Exclaimer Plans Pricing
  plan_count: 4
  slug: exclaimer-plans-pricing
- name: Exclaimer Price Estimates
  plan_count: 0
  slug: exclaimer-price-estimates
random_paper: 34
rate_limits:
- limit_count: 0
  name: Exclaimer Rate Limits
  slug: exclaimer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Exclaimer API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: exclaimer-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.84
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/exclaimer/exclaimer-2026-07-25T213850.png
security:
- kind: authentication
  name: Exclaimer Authentication
  slug: exclaimer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Exclaimer Domain Security
  slug: exclaimer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Exclaimer Vulnerability Disclosure
  slug: exclaimer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Exclaimer Trust Center
  slug: exclaimer-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27018, PCI DSS, CSA (Cloud Security Alliance), Cyber Essentials, HIPAA, GDPR, CCPA
skill_count: 4
skills:
- name: exclaimer-manage-seats-and-users
  slug: exclaimer-manage-seats-and-users
  url: https://artifacts.apis.io/exclaimer/skills/exclaimer-manage-seats-and-users.md
- name: exclaimer-msp-usage-reporting
  slug: exclaimer-msp-usage-reporting
  url: https://artifacts.apis.io/exclaimer/skills/exclaimer-msp-usage-reporting.md
- name: exclaimer-provision-subscription
  slug: exclaimer-provision-subscription
  url: https://artifacts.apis.io/exclaimer/skills/exclaimer-provision-subscription.md
- name: exclaimer-transfer-subscription
  slug: exclaimer-transfer-subscription
  url: https://artifacts.apis.io/exclaimer/skills/exclaimer-transfer-subscription.md
slug: exclaimer
tags:
- Company
- Email
- Email Signatures
- Email Signature Management
- Microsoft 365
- Google Workspace
- Marketing
- Productivity
- Software-as-a-Service
- Security
website: https://exclaimer.com/
---
