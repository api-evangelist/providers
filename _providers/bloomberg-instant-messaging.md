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
- description: 'Programmatic access to Bloomberg''s secure IB messaging network for sending and receiving messages within the Bloomberg Terminal ecosystem. Supports integration with trading and compliance systems for '
  name: Bloomberg IB Messaging API
  slug: bloomberg-ib-api
- description: Bloomberg's enterprise communication platform extending the Bloomberg messaging network to broader enterprise connectivity, enabling compliant communication with financial counterparties outside the B
  name: Bloomberg B-Chat
  slug: bloomberg-bchat
artifact_total: 17
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-instant-messaging/well-known/bloomberg-instant-messaging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-instant-messaging-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-instant-messaging/well-known/bloomberg-instant-messaging-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-instant-messaging-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-instant-messaging/well-known/bloomberg-instant-messaging-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-instant-messaging-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-instant-messaging/hosts/bloomberg-instant-messaging-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-instant-messaging-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-instant-messaging/vendors/bloomberg-instant-messaging-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-instant-messaging-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-instant-messaging/security/bloomberg-instant-messaging-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-instant-messaging-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-instant-messaging/plans/bloomberg-instant-messaging-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-instant-messaging-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-instant-messaging/rate-limits/bloomberg-instant-messaging-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-instant-messaging-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-instant-messaging/finops/bloomberg-instant-messaging-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-instant-messaging-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-instant-messaging/security/bloomberg-instant-messaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-instant-messaging-domain-security.yml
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
  href: https://artifacts.apis.io/bloomberg-instant-messaging/terms/bloomberg-instant-messaging-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-instant-messaging-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-instant-messaging/eligibility/bloomberg-instant-messaging-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-instant-messaging-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-instant-messaging/ai-preferences/bloomberg-instant-messaging-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-instant-messaging-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-instant-messaging/data-license/bloomberg-instant-messaging-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-instant-messaging-data-license.yml
created: '2024-01-01'
description: Bloomberg Instant Messaging (IB) is a secure, compliant messaging platform embedded in the Bloomberg Terminal and accessible via Bloomberg Anywhere. It enables real-time communication between financial professionals globally, with message archiving, compliance monitoring, and integration capabilities. Bloomberg also provides B-Chat for broader enterprise messaging connectivity.
features:
- description: End-to-end secure messaging between financial professionals on the Bloomberg network.
  name: Secure Messaging
- description: Automatic message archiving for compliance and regulatory requirements.
  name: Message Archiving
- description: Supervision tools for monitoring and reviewing communications.
  name: Compliance Controls
- description: Multi-participant group chats and chat rooms for financial discussions.
  name: Group Chats
- description: Secure file and document sharing within the messaging platform.
  name: File Sharing
- description: Access Bloomberg messaging from mobile and remote devices via Bloomberg Anywhere.
  name: Bloomberg Anywhere Access
finops:
- has_sources: false
  method: generated
  name: Bloomberg Instant Messaging Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-instant-messaging-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-instant-messaging.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Instant Messaging
nav: Providers
network: true
overview: 'Bloomberg Instant Messaging is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Instant Messaging, Compliance, Financial Communication, and Bloomberg IB.


  Bloomberg Instant Messaging''s developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Instant Messaging Plans Pricing
  plan_count: 3
  slug: bloomberg-instant-messaging-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Bloomberg Instant Messaging Rate Limits
  slug: bloomberg-instant-messaging-rate-limits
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
screenshot: https://apis.io/screenshots/bloomberg-instant-messaging/bloomberg-instant-messaging-2026-06-20T173443.png
security:
- kind: domain-security
  name: Bloomberg Instant Messaging Domain Security
  slug: bloomberg-instant-messaging-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Instant Messaging Vulnerability Disclosure
  slug: bloomberg-instant-messaging-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-instant-messaging
tags:
- Messaging
- Instant Messaging
- Compliance
- Financial Communication
- Bloomberg IB
- Bloomberg
use_cases:
- description: Negotiate trades and discuss pricing in real time with counterparties.
  name: Trade Negotiation
- description: Share research reports and market insights with clients and colleagues.
  name: Research Distribution
- description: Archive and monitor communications for regulatory compliance.
  name: Compliance Surveillance
- description: Maintain compliant communication records with institutional clients.
  name: Client Communication
website: https://bloomberg.com
---
