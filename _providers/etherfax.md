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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: etherFAX Agentic Access
  operation_count: 23
  slug: etherfax-agentic-access
  summary_line: 23 operations · 4 acting
api_count: 1
apis:
- baseURL: https://na.connect.etherfax.net/rest/3.0/api
  baseurl_source: declared
  description: The Accounts API from etherFAX — 2 operation(s) for accounts.
  name: etherFAX Accounts API
  phrasing_intents:
  - id: accounts
    intent: Get information about the current account
    question: Which features are enabled on my account?
  - id: accounts-pkino
    intent: Set the public key for the account
    question: How do I set a public key for my account?
  phrasing_ops: 2
  slug: etherfax-accounts-api
- baseURL: https://na.connect.etherfax.net/rest/3.0/api
  baseurl_source: declared
  description: The Devices API from etherFAX — 8 operation(s) for devices.
  name: etherFAX Devices API
  phrasing_intents:
  - id: devices-pkinfo
    intent: Set a device's public key
    question: How do I register a public key for my device?
  - id: devices-actionreset
    intent: Reset a device's action state
    question: How do I clear the action state of a device?
  - id: devices-list
    intent: List unread faxes for a device
    question: Which faxes are waiting for my device?
  - id: devices-register
    intent: Register a device with the network
    question: How do I register a device with the etherFAX network?
  - id: devices-setaddr
    intent: Set a device's local IP address
    question: How do I report my device's local IP address?
  - id: devices-setconfig
    intent: Set device configuration options
    question: How do I change a device's configuration settings?
  - id: devices-status
    intent: Get a device's status and settings
    question: What is the current status of my device?
  - id: devices-unread
    intent: Count unread faxes on a device
    question: How many faxes are waiting for my device?
  phrasing_ops: 8
  slug: etherfax-devices-api
- baseURL: https://na.connect.etherfax.net/rest/3.0/api
  baseurl_source: declared
  description: The Inbox API from etherFAX — 5 operation(s) for inbox.
  name: etherFAX Inbox API
  phrasing_intents:
  - id: inbox-get
    intent: Download a received fax
    question: How do I download the image of a fax I already received?
  - id: inbox-getnext
    intent: Get the next unread fax
    question: How do I grab the next unread fax from the inbox?
  - id: inbox-list
    intent: List unread faxes
    question: Which faxes on my account are still unread?
  - id: inbox-received
    intent: Mark a fax as received
    question: How do I mark a received fax as read so its image is removed?
  - id: inbox-unread
    intent: Count unread faxes
    question: How many faxes are waiting for me to read?
  phrasing_ops: 5
  slug: etherfax-inbox-api
- baseURL: https://na.connect.etherfax.net/rest/3.0/api
  baseurl_source: declared
  description: The Outbox API from etherFAX — 1 operation(s) for outbox.
  name: etherFAX Outbox API
  phrasing_intents:
  - id: outbox
    intent: Send a fax over the etherFAX network
    question: How do I send a fax to a destination fax number through etherFAX?
  - id: outbox-pending
    intent: Count pending faxes in the outbox
    question: How many faxes are still waiting in my outbox?
  phrasing_ops: 2
  slug: etherfax-outbox-api
- baseURL: https://na.connect.etherfax.net/rest/3.0/api
  baseurl_source: declared
  description: The Routes API from etherFAX — 4 operation(s) for routes.
  name: etherFAX Routes API
  phrasing_intents:
  - id: routes-enable
    intent: Enable or disable a route
    question: How do I turn a phone number route on or off?
  - id: routes-info
    intent: Get info and supported formats for a number
    question: Which file formats does a number accept?
  - id: routes-list
    intent: List inbound numbers
    question: Which inbound numbers does my account have?
  - id: routes-parse
    intent: Parse a number and detect its country
    question: Which country is a number routed to?
  phrasing_ops: 4
  slug: etherfax-routes-api
- baseURL: https://na.connect.etherfax.net/rest/3.0/api
  baseurl_source: declared
  description: The Status API from etherFAX — 1 operation(s) for status.
  name: etherFAX Status API
  phrasing_intents:
  - id: status
    intent: Check the status of a fax job
    question: Has my fax job finished?
  - id: status-post
    intent: Check the status of several fax jobs
    question: Can I check the status of many fax jobs at once?
  phrasing_ops: 2
  slug: etherfax-status-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/etherfax/capabilities/etherfax-capability-edges.yml
  title: etherFAX Business Capability Map
  type: CapabilityMap
  url: capabilities/etherfax-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/etherfax/vocabulary/etherfax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/etherfax-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/etherfax/well-known/etherfax-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/etherfax-status-security.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.etherfax.net/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.etherfax.net/reference
- group: agent
  href: https://artifacts.apis.io/etherfax/agentic-access/etherfax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/etherfax-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/etherfax/rules/etherfax-rules.yml
  title: ''
  type: Spectral
  url: rules/etherfax-rules.yml
- group: agent
  href: https://artifacts.apis.io/etherfax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.etherfax.net/security/
- group: design
  href: https://artifacts.apis.io/etherfax/errors/etherfax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/etherfax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/etherfax/conformance/etherfax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/etherfax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/etherfax/llms/etherfax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/etherfax-llms.txt
- group: agent
  href: https://artifacts.apis.io/etherfax/well-known/etherfax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/etherfax-well-known.yml
- group: other
  href: https://artifacts.apis.io/etherfax/hosts/etherfax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/etherfax-hosts.yml
- group: other
  href: https://artifacts.apis.io/etherfax/vendors/etherfax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/etherfax-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.etherfax.net/terms-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.etherfax.net/
- group: auth
  title: ''
  type: Security
  url: https://www.etherfax.net/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.etherfax.net/news/
- group: start
  title: ''
  type: Login
  url: https://www.etherfax.net/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.etherfax.net/about/team/
- group: auth
  href: https://artifacts.apis.io/etherfax/authentication/etherfax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etherfax-authentication.yml
- group: auth
  href: https://artifacts.apis.io/etherfax/security/etherfax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/etherfax-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/etherfax/security/etherfax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etherfax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.etherfax.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.etherfax.net/developer-apis/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.etherfax.net/
- group: company
  title: ''
  type: Blog
  url: https://www.etherfax.net/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.etherfax.net/support/
- group: commercial
  href: https://artifacts.apis.io/etherfax/terms/etherfax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/etherfax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/etherfax/compliance/etherfax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/etherfax-compliance.yml
- group: other
  href: https://artifacts.apis.io/etherfax/eligibility/etherfax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/etherfax-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation site renders OpenAPI spec behind a JavaScript app, preventing machine-readable retrieval.
  evidence:
  - status: 200
    url: https://docs.etherfax.net/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: etherFAX provides secure, cloud-based faxing solutions powered by AI-driven document workflows. Serving government, commercial, and healthcare sectors, it offers FedRAMP-certified and HIPAA-compliant services. The platform enables sending and receiving faxes directly from desktop applications, integrating with various enterprise systems, and automating document exchange processes.
image: https://www.etherfax.net/wp-content/uploads/2026/06/EF-HomePageRefresh26-FeaturedImage2.webp
layout: provider
modified: '2026-10-26'
name: etherFAX
nav: Providers
network: true
overview: 'etherFAX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Devices API, Inbox API, and 3 more. Tagged areas include Fax, Cloud, Artificial Intelligence, Secure, and Document Automation.


  The etherFAX catalog on APIs.io includes 1 Spectral governance ruleset.


  etherFAX''s developer surface includes changelog, API reference, authentication, documentation, engineering blog, support, and 26 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: etherFAX API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: etherfax-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 42.4
    discoverability: 78.6
    operational_transparency: 31.0
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/etherfax/etherfax-2026-11-03T131631.png
security:
- kind: authentication
  name: etherFAX Authentication
  slug: etherfax-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: etherFAX Domain Security
  slug: etherfax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: etherFAX Trust Center
  slug: etherfax-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR
skill_count: 1
skills:
- name: etherfax-manage-devices
  slug: etherfax-manage-devices
  url: https://artifacts.apis.io/etherfax/skills/etherfax-manage-devices.md
slug: etherfax
tags:
- Fax
- Cloud
- Artificial Intelligence
- Secure
- Document Automation
website: https://www.etherfax.net/
---
