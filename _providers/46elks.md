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
  band: agent-aware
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: 46elks Agentic Access
  operation_count: 15
  slug: 46elks-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.46elks.com/a1
  baseurl_source: declared
  description: Make and receive programmable voice calls.
  name: 46elks Calls API
  phrasing_intents:
  - id: makeCall
    intent: Place an outbound voice call
    question: How do I call a number from my 46elks account?
  - id: listCalls
    intent: List outbound calls
    question: Which outbound calls have I made?
  - id: getCall
    intent: Get one outbound call
    question: What happened during a specific call?
  phrasing_ops: 3
  slug: 46elks-calls-api
- baseURL: https://api.46elks.com/a1
  baseurl_source: declared
  description: Access recordings and MMS images.
  name: 46elks Media API
  phrasing_intents:
  - id: listRecordings
    intent: List call recordings
    question: Which phone calls have been recorded?
  - id: listImages
    intent: List MMS images
    question: Which images are attached to my MMS messages?
  phrasing_ops: 2
  slug: 46elks-media-api
- baseURL: https://api.46elks.com/a1
  baseurl_source: declared
  description: Send and receive picture messages.
  name: 46elks MMS API
  phrasing_intents:
  - id: sendMms
    intent: Send an MMS picture message
    question: How do I send a photo to a mobile number?
  - id: listMms
    intent: List sent and received MMS
    question: Which picture messages have I sent or received?
  - id: getMms
    intent: Retrieve one MMS
    question: What is in a specific MMS I sent or received?
  phrasing_ops: 3
  slug: 46elks-mms-api
- baseURL: https://api.46elks.com/a1
  baseurl_source: declared
  description: Allocate and manage virtual phone numbers.
  name: 46elks Numbers API
  phrasing_intents:
  - id: allocateNumber
    intent: Allocate a phone number
    question: How do I get a new phone number for SMS or voice?
  - id: listNumbers
    intent: List my allocated phone numbers
    question: Which phone numbers have I already allocated?
  - id: updateNumber
    intent: Reconfigure a phone number
    question: How do I change the SMS webhook on a number I already have?
  - id: deallocateNumber
    intent: Deallocate a phone number
    question: How do I release a phone number I no longer need?
  phrasing_ops: 4
  slug: 46elks-numbers-api
- baseURL: https://api.46elks.com/a1
  baseurl_source: declared
  description: Send and receive text messages.
  name: 46elks SMS API
  phrasing_intents:
  - id: sendSms
    intent: Send an SMS
    question: How do I text a customer from my app?
  - id: listSms
    intent: List sent and received SMS
    question: Which text messages have I sent or received?
  - id: getSms
    intent: Retrieve one SMS
    question: What did a specific text message say?
  phrasing_ops: 3
  slug: 46elks-sms-api
artifact_total: 18
collections:
- collection_type: open
  name: 46elks Calls API
  slug: open-46elks-calls-api
- collection_type: open
  name: 46elks Calls Media API
  slug: open-46elks-media-api
- collection_type: open
  name: 46elks Calls MMS API
  slug: open-46elks-mms-api
- collection_type: open
  name: 46elks Calls Numbers API
  slug: open-46elks-numbers-api
- collection_type: open
  name: 46elks Calls SMS API
  slug: open-46elks-sms-api
- collection_type: open
  name: 46elks API
  slug: open-46elks
common:
- group: other
  href: https://artifacts.apis.io/46elks/capabilities/46elks-capability-edges.yml
  title: 46elks Business Capability Map
  type: CapabilityMap
  url: capabilities/46elks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/46elks/agentic-access/46elks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/46elks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/46elks/security/46elks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/46elks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/46elks/authentication/46elks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/46elks-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/46elks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/46elks
- group: company
  title: ''
  type: Website
  url: https://46elks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://46elks.com/docs
- group: commercial
  href: https://artifacts.apis.io/46elks/plans/46elks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/46elks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/46elks/rate-limits/46elks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/46elks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/46elks/finops/46elks-finops.yml
  title: ''
  type: FinOps
  url: finops/46elks-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://46elks.com/blog
created: '2026-07-01'
description: 46elks is a Swedish communications platform as a service (CPaaS) offering a simple HTTP REST API for sending and receiving SMS and MMS, making and receiving voice calls with programmable call actions, provisioning virtual phone numbers, and handling media and recordings. The API uses HTTP Basic authentication with an API username and password, and is billed pay-as-you-go.
finops:
- has_sources: true
  method: generated
  name: 46elks Finops
  primary_unit: ''
  service_category: Communications
  slug: 46elks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/46elks.png
layout: provider
modified: '2026-07-01'
name: 46elks
nav: Providers
network: true
overview: '46elks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calls API, Media API, MMS API, and 2 more. Tagged areas include CPaaS, SMS, MMS, Voice, and Messaging.


  The 46elks catalog on APIs.io includes 1 Spectral governance ruleset.


  46elks'' developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: 46elks Plans Pricing
  plan_count: 2
  slug: 46elks-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: 46elks Rate Limits
  slug: 46elks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: 46elks API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: 46elks-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 20.4
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/46elks/46elks-2026-07-25T181206.png
security:
- kind: authentication
  name: 46elks Authentication
  slug: 46elks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 46elks Domain Security
  slug: 46elks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 46elks
tags:
- CPaaS
- SMS
- MMS
- Voice
- Messaging
- Phone Numbers
- Communications
- Sweden
website: https://46elks.com/
---
