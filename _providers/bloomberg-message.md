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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Bloomberg's primary secure messaging service for financial professionals, providing real-time message delivery, group chats, broadcast lists, and file sharing within the Bloomberg Terminal and Bloombe
  name: Bloomberg IB (Instant Bloomberg)
  slug: bloomberg-ib-service
- description: Gateway service enabling Bloomberg IB messages to be sent and received via email for communication with counterparties not on the Bloomberg network.
  name: Bloomberg Email Gateway
  slug: bloomberg-email-gateway
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-message/well-known/bloomberg-message-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-message-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-message/well-known/bloomberg-message-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-message-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-message/well-known/bloomberg-message-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-message-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-message/hosts/bloomberg-message-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-message-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-message/vendors/bloomberg-message-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-message-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-message/security/bloomberg-message-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-message-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-message/plans/bloomberg-message-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-message-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-message/rate-limits/bloomberg-message-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-message-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-message/finops/bloomberg-message-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-message-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-message/security/bloomberg-message-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-message-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-message/terms/bloomberg-message-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-message-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-message/eligibility/bloomberg-message-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-message-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-message/ai-preferences/bloomberg-message-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-message-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-message/data-license/bloomberg-message-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-message-data-license.yml
created: '2024-01-01'
description: Bloomberg Message is the core messaging service within the Bloomberg Terminal ecosystem, enabling financial professionals to communicate securely through the Bloomberg IB (Instant Bloomberg) messaging system. It provides a compliant, archived communication channel for trading desks, asset managers, and financial institutions to exchange information, research, and trade-related messages.
features:
- description: Encrypted and authenticated messaging for financial professionals.
  name: Secure Messaging
- description: Send messages to curated broadcast lists of contacts and clients.
  name: Broadcast Lists
- description: Multi-participant discussions for teams and trading desks.
  name: Group Chats
- description: Automatic archiving of all messages for compliance and eDiscovery.
  name: Message Archiving
- description: Share documents and files securely through the messaging platform.
  name: File Transfer
- description: Access Bloomberg Message from mobile and non-Terminal devices.
  name: Bloomberg Anywhere Integration
finops:
- has_sources: false
  method: generated
  name: Bloomberg Message Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-message-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-message.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Message
nav: Providers
network: true
overview: 'Bloomberg Message is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Financial Communication, Bloomberg IB, Compliance, and Trading Communication.


  Bloomberg Message''s developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Message Plans Pricing
  plan_count: 3
  slug: bloomberg-message-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Bloomberg Message Rate Limits
  slug: bloomberg-message-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.27
  coverage:
    artifact_dirs: 17
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 22.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-message/bloomberg-message-2026-06-20T173507.png
security:
- kind: domain-security
  name: Bloomberg Message Domain Security
  slug: bloomberg-message-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Message Vulnerability Disclosure
  slug: bloomberg-message-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-message
tags:
- Messaging
- Financial Communication
- Bloomberg IB
- Compliance
- Trading Communication
- Bloomberg
use_cases:
- description: Distribute research and trade ideas from sell-side to buy-side clients.
  name: Sell-Side Distribution
- description: Communicate trade intentions and confirmations between counterparties.
  name: Trade Communication
- description: Maintain compliant records of financial communications for regulators.
  name: Compliance Records
- description: Share market commentary and analysis with clients through broadcast messages.
  name: Market Commentary
website: https://bloomberg.com
---
