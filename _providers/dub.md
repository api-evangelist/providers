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
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Dub Agentic Access
  operation_count: 57
  slug: dub-agentic-access
  summary_line: 57 operations · 37 acting
api_count: 1
apis:
- description: Retrieve analytics and event data for links and workspaces including click counts, conversion events (leads and sales), geographic breakdowns, device information, and referrer tracking.
  name: Dub Analytics API
  slug: analytics
- description: Create and manage affiliate partners, partner groups, and partner tags. Supports payout management and advanced reward structures including geo-specific, product-specific, and performance-based reward
  name: Dub Partners API
  slug: partners
- description: List and manage custom domains associated with a Dub workspace, including SSL certificate provisioning and free .link domain support.
  name: Dub Domains API
  slug: domains
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Analytics API from Dub — 1 operation(s) for analytics.
  name: Dub Analytics API
  phrasing_intents:
  - id: retrieveAnalytics
    intent: Get analytics for a link or domain
    question: How many clicks has a short link gotten?
  phrasing_ops: 1
  slug: dub-analytics-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Bounties API from Dub — 3 operation(s) for bounties.
  name: Dub Bounties API
  phrasing_intents:
  - id: listBountySubmissions
    intent: List submissions for a partner bounty
    question: Which partners submitted entries for my bounty?
  - id: approveBountySubmission
    intent: Approve a bounty submission
    question: How do I pay a partner for a submission to my bounty?
  - id: rejectBountySubmission
    intent: Reject a bounty submission
    question: How do I turn down a partner's bounty submission?
  phrasing_ops: 3
  slug: dub-bounties-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Commissions API from Dub — 3 operation(s) for commissions.
  name: Dub Commissions API
  phrasing_intents:
  - id: createCommission
    intent: Create a commission
    question: How do I add a custom commission for a partner?
  - id: listCommissions
    intent: List commissions
    question: Which commissions have been paid out to partners?
  - id: updateCommission
    intent: Update a commission's amount
    question: How do I refund a commission?
  - id: bulkUpdateCommissions
    intent: Bulk update commissions
    question: Can I change the status of many commissions at once?
  phrasing_ops: 4
  slug: dub-commissions-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Customers API from Dub — 2 operation(s) for customers.
  name: Dub Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers have signed up for my affiliate program?
  - id: getCustomer
    intent: Retrieve a customer
    question: How do I look up a customer by their external ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or name?
  - id: deleteCustomer
    intent: Delete a customer
    question: Can I remove a customer from my workspace?
  phrasing_ops: 4
  slug: dub-customers-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Domains API from Dub — 4 operation(s) for domains.
  name: Dub Domains API
  phrasing_intents:
  - id: createDomain
    intent: Create a custom domain
    question: How do I add a custom domain to my workspace?
  - id: listDomains
    intent: List custom domains
    question: Which custom domains are set up in my workspace?
  - id: updateDomain
    intent: Update a custom domain
    question: How do I change the not-found URL on an existing domain?
  - id: deleteDomain
    intent: Delete a custom domain
    question: How do I delete a custom domain?
  - id: registerDomain
    intent: Register a custom domain
    question: How do I claim a custom domain for my workspace?
  - id: checkDomainStatus
    intent: Check domain availability
    question: Is a particular domain name still available to buy?
  phrasing_ops: 6
  slug: dub-domains-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Embed Tokens API from Dub — 1 operation(s) for embed tokens.
  name: Dub Embed Tokens API
  phrasing_intents:
  - id: createReferralsEmbedToken
    intent: Create an embed token for partner referrals
    question: How do I get an embed token for a partner's referral program?
  phrasing_ops: 1
  slug: dub-embed-tokens-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Events API from Dub — 1 operation(s) for events.
  name: Dub Events API
  phrasing_intents:
  - id: listEvents
    intent: List link clicks and conversions
    question: How many clicks has a short link received?
  phrasing_ops: 1
  slug: dub-events-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Folders API from Dub — 2 operation(s) for folders.
  name: Dub Folders API
  phrasing_intents:
  - id: createFolder
    intent: Create a link folder
    question: How do I group my short links into folders?
  - id: listFolders
    intent: List link folders
    question: Which folders hold my short links?
  - id: updateFolder
    intent: Rename or edit a link folder
    question: Can I rename an existing folder?
  - id: deleteFolder
    intent: Delete a link folder
    question: What happens to my links when I delete a folder?
  phrasing_ops: 4
  slug: dub-folders-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Links API from Dub — 6 operation(s) for links.
  name: Dub Links API
  phrasing_intents:
  - id: createLink
    intent: Create a short link
    question: How do I create a short link that tracks conversions?
  - id: getLinks
    intent: List short links
    question: Which short links exist in my workspace?
  - id: getLinksCount
    intent: Count short links
    question: How many short links do I have in total?
  - id: getLinkInfo
    intent: Get a short link's details
    question: What destination and settings does a particular short link have?
  - id: updateLink
    intent: Update a short link
    question: How do I change the destination URL of an existing short link?
  - id: deleteLink
    intent: Delete a short link
    question: How do I delete a short link I no longer need?
  - id: bulkCreateLinks
    intent: Create many short links at once
    question: Can I create up to 100 short links in one request?
  - id: bulkUpdateLinks
    intent: Update many short links with the same data
    question: Can I apply the same change to a batch of short links?
  phrasing_ops: 10
  slug: dub-links-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Partners API from Dub — 6 operation(s) for partners.
  name: Dub Partners API
  phrasing_intents:
  - id: createPartner
    intent: Enroll a partner in the program
    question: How do I add a new affiliate partner to my program?
  - id: listPartners
    intent: List partners in a partner program
    question: Which partners are enrolled in my affiliate program?
  - id: createPartnerLink
    intent: Create a short link for a partner
    question: How do I create a short link for an existing partner?
  - id: retrievePartnerLinks
    intent: Get a partner's short links
    question: What short links has a partner created?
  - id: upsertPartnerLink
    intent: Upsert a partner's short link
    question: How do I create a partner link or update it if it already exists?
  - id: retrievePartnerAnalytics
    intent: Get a partner's analytics
    question: How many clicks and conversions has a partner generated?
  - id: banPartner
    intent: Ban a partner from the program
    question: How do I ban a partner and cancel all their commissions?
  - id: deactivatePartner
    intent: Deactivate a partner
    question: How do I temporarily disable a partner without banning them?
  phrasing_ops: 8
  slug: dub-partners-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Payouts API from Dub — 1 operation(s) for payouts.
  name: Dub Payouts API
  phrasing_intents:
  - id: listPayouts
    intent: List partner payouts
    question: Which payouts have been issued to my partners?
  phrasing_ops: 1
  slug: dub-payouts-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The QR Codes API from Dub — 1 operation(s) for qr codes.
  name: Dub QR Codes API
  phrasing_intents:
  - id: getQRCode
    intent: Generate a QR code for a link
    question: How do I turn a link into a scannable QR code?
  phrasing_ops: 1
  slug: dub-qr-codes-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Tags API from Dub — 2 operation(s) for tags.
  name: Dub Tags API
  phrasing_intents:
  - id: createTag
    intent: Create a link tag
    question: How do I create a new tag for my links?
  - id: getTags
    intent: List link tags
    question: Which tags exist in my workspace?
  - id: updateTag
    intent: Rename or recolor a link tag
    question: Can I change the name of an existing tag?
  - id: deleteTag
    intent: Delete a link tag
    question: What happens to links when I delete their tag?
  phrasing_ops: 4
  slug: dub-tags-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Track API from Dub — 3 operation(s) for track.
  name: Dub Track API
  phrasing_intents:
  - id: trackLead
    intent: Track a lead conversion for a short link
    question: How do I record a lead event for a customer who clicked a short link?
  - id: trackSale
    intent: Track a sale for a short link
    question: How do I record a sale against a customer who came through a short link?
  - id: trackOpen
    intent: Track a deep link open
    question: How do I know when a user opens my app from a deep link?
  phrasing_ops: 3
  slug: dub-track-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Discount Codes API from Dub — 2 operation(s) for discount codes.
  name: Dub Discount Codes API
  phrasing_intents:
  - id: listDiscountCodes
    intent: List discount codes
    question: Which discount codes have been issued to a partner?
  - id: createDiscountCode
    intent: Create a discount code for a partner
    question: How do I give a partner their own discount code?
  - id: deleteDiscountCode
    intent: Delete a discount code
    question: How do I remove a discount code a partner no longer needs?
  phrasing_ops: 3
  slug: dub-discount-codes-api
- baseURL: https://api.dub.co
  baseurl_source: declared
  description: The Program Applications API from Dub — 3 operation(s) for program applications.
  name: Dub Program Applications API
  phrasing_intents:
  - id: listProgramApplications
    intent: List partner program applications
    question: Which partners have applied to my affiliate program?
  - id: approveProgramApplication
    intent: Approve a partner application
    question: How do I approve a partner who applied to my program?
  - id: rejectProgramApplication
    intent: Reject a partner application
    question: How do I turn down a partner application?
  phrasing_ops: 3
  slug: dub-program-applications-api
artifact_total: 69
collections:
- collection_type: postman
  name: Dub Analytics API
  slug: postman-dub-analytics-api
- collection_type: postman
  name: Dub Analytics Bounties API
  slug: postman-dub-bounties-api
- collection_type: postman
  name: Dub Analytics Commissions API
  slug: postman-dub-commissions-api
- collection_type: postman
  name: Dub Analytics Customers API
  slug: postman-dub-customers-api
- collection_type: postman
  name: Dub Analytics Domains API
  slug: postman-dub-domains-api
- collection_type: postman
  name: Dub Analytics Embed Tokens API
  slug: postman-dub-embed-tokens-api
- collection_type: postman
  name: Dub Analytics Events API
  slug: postman-dub-events-api
- collection_type: postman
  name: Dub Analytics Folders API
  slug: postman-dub-folders-api
- collection_type: postman
  name: Dub Analytics Links API
  slug: postman-dub-links-api
- collection_type: postman
  name: Dub Analytics Partner Applications API
  slug: postman-dub-partner-applications-api
- collection_type: postman
  name: Dub Analytics Partners API
  slug: postman-dub-partners-api
- collection_type: postman
  name: Dub Analytics Payouts API
  slug: postman-dub-payouts-api
- collection_type: postman
  name: Dub Analytics QR Codes API
  slug: postman-dub-qr-codes-api
- collection_type: postman
  name: Dub Analytics Tags API
  slug: postman-dub-tags-api
- collection_type: postman
  name: Dub Analytics Track API
  slug: postman-dub-track-api
- collection_type: open
  name: Dub Analytics API
  slug: open-dub-analytics-api
- collection_type: open
  name: Dub Analytics Bounties API
  slug: open-dub-bounties-api
- collection_type: open
  name: Dub Analytics Commissions API
  slug: open-dub-commissions-api
- collection_type: open
  name: Dub Analytics Customers API
  slug: open-dub-customers-api
- collection_type: open
  name: Dub Analytics Domains API
  slug: open-dub-domains-api
- collection_type: open
  name: Dub Analytics Embed Tokens API
  slug: open-dub-embed-tokens-api
- collection_type: open
  name: Dub Analytics Events API
  slug: open-dub-events-api
- collection_type: open
  name: Dub Analytics Folders API
  slug: open-dub-folders-api
- collection_type: open
  name: Dub Analytics Links API
  slug: open-dub-links-api
- collection_type: open
  name: Dub Analytics Partner Applications API
  slug: open-dub-partner-applications-api
- collection_type: open
  name: Dub Analytics Partners API
  slug: open-dub-partners-api
- collection_type: open
  name: Dub Analytics Payouts API
  slug: open-dub-payouts-api
- collection_type: open
  name: Dub Analytics QR Codes API
  slug: open-dub-qr-codes-api
- collection_type: open
  name: Dub Analytics Tags API
  slug: open-dub-tags-api
- collection_type: open
  name: Dub Analytics Track API
  slug: open-dub-track-api
common:
- group: other
  href: https://artifacts.apis.io/dub/capabilities/dub-capability-edges.yml
  title: Dub Business Capability Map
  type: CapabilityMap
  url: capabilities/dub-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dub/overview
- group: agent
  href: https://artifacts.apis.io/dub/agentic-access/dub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dub/security/dub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dub/security/dub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dub/security/dub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dub/authentication/dub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dub-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://dub.co
- group: docs
  title: ''
  type: Documentation
  url: https://dub.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dub.co/docs/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dubinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dubinc
- group: other
  title: ''
  type: X
  url: https://x.com/dubdotco
- group: company
  title: ''
  type: Blog
  url: https://dub.co/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://dub.co/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://dub.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dub.co
- group: build
  title: ''
  type: SDKTypeScript
  url: https://github.com/dubinc/dub-ts
- group: build
  title: ''
  type: SDKPython
  url: https://github.com/dubinc/dub-python
- group: build
  title: ''
  type: SDKGo
  url: https://github.com/dubinc/dub-go
- group: build
  title: ''
  type: SDKRuby
  url: https://github.com/dubinc/dub-ruby
- group: build
  title: ''
  type: SDKPHP
  url: https://github.com/dubinc/dub-php
- group: commercial
  href: https://artifacts.apis.io/dub/plans/dub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dub/rate-limits/dub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dub/finops/dub-finops.yml
  title: ''
  type: FinOps
  url: finops/dub-finops.yml
- group: design
  href: https://artifacts.apis.io/dub/vocabulary/dub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dub/json-ld/dub-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/dub-context.jsonld
- group: docs
  href: https://artifacts.apis.io/dub/json-schema/dub-folder-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/dub-folder-schema.json
- group: other
  href: https://artifacts.apis.io/dub/compliance/dub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dub-compliance.yml
created: '2026-06-12'
description: Dub is an open-source link attribution platform for creating short links, QR codes, and managing affiliate programs. It provides a REST API that allows developers to programmatically create and manage links, track conversion events (clicks, leads, and sales), retrieve analytics, and manage workspaces and custom domains. Dub powers over 100 million clicks and 2 million links monthly for marketing teams at companies like Vercel, Perplexity, Twilio, and Framer. The platform offers native SDKs in TypeScript, Python, Go, Ruby, and PHP, along with mobile SDKs for iOS and React Native.
examples:
- key_count: 4
  name: Dub Analytics Response Example
  slug: dub-analytics-response-example
- key_count: 16
  name: Dub Create Link Example
  slug: dub-create-link-example
- key_count: 41
  name: Dub Link Response Example
  slug: dub-link-response-example
- key_count: 7
  name: Dub Track Sale Example
  slug: dub-track-sale-example
finops:
- has_sources: true
  method: derived
  name: Dub Finops
  primary_unit: subscription
  service_category: ''
  slug: dub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dub.png
json_schemas:
- name: AnalyticsCount
  property_count: 4
  slug: dub-analyticscount
- name: AnalyticsTimeseries
  property_count: 5
  slug: dub-analyticstimeseries
- name: DomainSchema
  property_count: 14
  slug: dub-domain
- name: FolderSchema
  property_count: 7
  slug: dub-folder
- name: Link
  property_count: 51
  slug: dub-link
jsonld:
- class_count: 45
  name: Dub Context
  property_count: 23
  slug: dub-context
layout: provider
modified: '2026-06-12'
name: Dub
nav: Providers
network: true
overview: 'Dub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Analytics API, Bounties API, Commissions API, and 16 more. Tagged areas include Link Management, URL Shorteners, Analytics, Conversion Tracking, and Affiliate Programs.


  The Dub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dub''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, and 23 more developer resources.'
plans:
- name: Dub Plans Pricing
  plan_count: 3
  slug: dub-plans-pricing
- name: Dub Price Estimates
  plan_count: 0
  slug: dub-price-estimates
random_paper: 35
rate_limits:
- limit_count: 8
  name: Dub Rate Limits
  slug: dub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dub-jsonschema-spectral-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.49
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 12.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 84.1
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/dub/dub-2026-06-20T180305.png
security:
- kind: authentication
  name: Dub Authentication
  slug: dub-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dub Domain Security
  slug: dub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dub Vulnerability Disclosure
  slug: dub-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dub Trust Center
  slug: dub-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: dub
tags:
- Link Management
- URL Shorteners
- Analytics
- Conversion Tracking
- Affiliate Programs
- Open Source
website: https://dub.co
---
