---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GOV.UK Notify Agentic Access
  operation_count: 11
  slug: gov-uk-notify-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: Official Python client library for the GOV.UK Notify API. Wraps the REST API with idiomatic Python methods for sending SMS, email, and letter notifications; retrieving notification status; listing not
  name: GOV.UK Notify Python Client
  slug: python-client
- description: Official Java client library for the GOV.UK Notify API, providing methods for sending emails, SMS messages, and letters, as well as retrieving notification statuses and managing templates.
  name: GOV.UK Notify Java Client
  slug: java-client
- description: Official .NET client library for the GOV.UK Notify API supporting C# and other .NET languages for sending government notifications via email, SMS, and letters.
  name: GOV.UK Notify .NET Client
  slug: dotnet-client
- description: Official Node.js client library for the GOV.UK Notify API for sending government notifications via email, SMS, and letters from JavaScript and TypeScript applications.
  name: GOV.UK Notify Node.js Client
  slug: nodejs-client
- description: Official PHP client library for the GOV.UK Notify API for sending government notifications via email, SMS, and letters from PHP applications.
  name: GOV.UK Notify PHP Client
  slug: php-client
- description: Official Ruby client library for the GOV.UK Notify API for sending government notifications via email, SMS, and letters from Ruby and Ruby on Rails applications.
  name: GOV.UK Notify Ruby Client
  slug: ruby-client
- baseURL: https://api.notifications.service.gov.uk
  baseurl_source: declared
  description: Send and retrieve notifications (email, SMS, letters)
  name: GOV.UK Notify Notifications API
  slug: gov-uk-notify-notifications-api
- baseURL: https://api.notifications.service.gov.uk
  baseurl_source: declared
  description: Retrieve inbound text messages
  name: GOV.UK Notify Received Text Messages API
  slug: gov-uk-notify-received-text-messages-api
- baseURL: https://api.notifications.service.gov.uk
  baseurl_source: declared
  description: Retrieve and preview notification templates
  name: GOV.UK Notify Templates API
  slug: gov-uk-notify-templates-api
artifact_total: 26
collections:
- collection_type: open
  name: GOV.UK Notify Notifications API
  slug: open-gov-uk-notify-notifications-api
- collection_type: open
  name: GOV.UK Notify Notifications Received Text Messages API
  slug: open-gov-uk-notify-received-text-messages-api
- collection_type: open
  name: GOV.UK Notify Notifications Templates API
  slug: open-gov-uk-notify-templates-api
common:
- group: other
  href: https://artifacts.apis.io/gov-uk-notify/capabilities/gov-uk-notify-capability-edges.yml
  title: GOV.UK Notify Business Capability Map
  type: CapabilityMap
  url: capabilities/gov-uk-notify-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.notifications.service.gov.uk/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notifications.service.gov.uk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notifications.service.gov.uk/privacy
- group: start
  title: ''
  type: Login
  url: https://www.notifications.service.gov.uk/sign-in
- group: agent
  href: https://artifacts.apis.io/gov-uk-notify/agentic-access/gov-uk-notify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gov-uk-notify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gov-uk-notify/security/gov-uk-notify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gov-uk-notify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gov-uk-notify/security/gov-uk-notify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gov-uk-notify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gov-uk-notify/authentication/gov-uk-notify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gov-uk-notify-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.notifications.service.gov.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.notifications.service.gov.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.notifications.service.gov.uk/pricing
- group: operate
  title: ''
  type: Status
  url: https://status.notifications.service.gov.uk/
- group: operate
  title: ''
  type: Support
  url: https://www.notifications.service.gov.uk/support
- group: company
  title: ''
  type: Blog
  url: https://gds.blog.gov.uk/category/gov-uk-notify/
- group: build
  title: ''
  type: x-github
  url: https://github.com/alphagov/notifications-api
- group: commercial
  href: https://artifacts.apis.io/gov-uk-notify/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/gov-uk-notify/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gov-uk-notify/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
created: '2026-06-13'
description: GOV.UK Notify is a UK government notification service operated by the Government Digital Service (GDS) that enables central government, local authorities, NHS organisations, and other eligible public bodies to send emails, text messages, and letters to citizens on behalf of government services. The platform provides a REST API, a web-based sending interface, and official client libraries for Python, Java, .NET, Node.js, PHP, and Ruby. Emails are free and unlimited; SMS messages include an annual free allowance by organisation type with per-message overage at 2.4p; physical letters are priced by postage class and page count with print and postage included. The API uses JWT-based authentication, supports template-driven personalisation, and enforces a throughput limit of 3,000 messages per minute per API key type.
examples:
- key_count: 4
  name: Send Email
  slug: send-email
- key_count: 4
  name: Send Letter
  slug: send-letter
- key_count: 4
  name: Send Sms
  slug: send-sms
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gov-uk-notify.png
json_schemas:
- name: Notification
  property_count: 23
  slug: notification
- name: Send Email Request
  property_count: 7
  slug: send-email-request
- name: Send SMS Request
  property_count: 5
  slug: send-sms-request
layout: provider
modified: '2026-06-13'
name: GOV.UK Notify
nav: Providers
network: true
overview: 'GOV.UK Notify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Notifications API, Received Text Messages API, Templates API, and 6 more. Tagged areas include Notification, Email, SMS, Text Messages, and Letters.


  The GOV.UK Notify catalog on APIs.io includes 1 Spectral governance ruleset.


  GOV.UK Notify''s developer surface includes authentication, documentation, pricing, status page, support, engineering blog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 8
  slug: plans
random_paper: 31
rate_limits:
- limit_count: 11
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: GOV.UK Notify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gov-uk-notify-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 13.3
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.83
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 9.8
    contract_quality: 62.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gov-uk-notify/gov-uk-notify-2026-06-20T182256.png
security:
- kind: authentication
  name: GOV.UK Notify Authentication
  slug: gov-uk-notify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GOV.UK Notify Domain Security
  slug: gov-uk-notify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GOV.UK Notify Vulnerability Disclosure
  slug: gov-uk-notify-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: gov-uk-notify
tags:
- Notification
- Email
- SMS
- Text Messages
- Letters
- Government
- United Kingdom
- Public Sector
- GDS
- REST
website: https://www.notifications.service.gov.uk/
---
