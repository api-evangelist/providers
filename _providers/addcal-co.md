---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://addcal.co/security
- group: agent
  href: https://artifacts.apis.io/addcal-co/llms/addcal-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/addcal-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/addcal-co/well-known/addcal-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addcal-co-security.txt
- group: auth
  href: https://artifacts.apis.io/addcal-co/well-known/addcal-co-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addcal-co-help-security.txt
- group: auth
  href: https://artifacts.apis.io/addcal-co/well-known/addcal-co-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addcal-co-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/addcal-co/well-known/addcal-co-cdn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addcal-co-cdn-security.txt
- group: agent
  href: https://artifacts.apis.io/addcal-co/well-known/addcal-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/addcal-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/addcal-co/hosts/addcal-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/addcal-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/addcal-co/vendors/addcal-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/addcal-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.addcal.co/en/
- group: auth
  title: ''
  type: Security
  url: https://addcal.co/security
- group: start
  title: ''
  type: Login
  url: https://addcal.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://addcal.co/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.addcal.co/en/articles/12087166-rsvp-quick-start-guide-addcal
- group: auth
  href: https://artifacts.apis.io/addcal-co/security/addcal-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/addcal-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/addcal-co/security/addcal-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/addcal-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/addcal-co/security/addcal-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addcal-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://addcal.co/
- group: docs
  title: ''
  type: Documentation
  url: https://addcal.co/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://addcal.co/documentation/api
- group: commercial
  title: ''
  type: Pricing
  url: https://addcal.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://addcal.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://addcal.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://addcal.co/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/addcal-co/terms/addcal-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addcal-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addcal-co/privacy/addcal-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addcal-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/addcal-co/compliance/addcal-co-compliance.yml
  title: ''
  type: Attestations
  url: compliance/addcal-co-compliance.yml
- group: other
  href: https://artifacts.apis.io/addcal-co/eligibility/addcal-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/addcal-co-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/addcal-co/data-license/addcal-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/addcal-co-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Documentation page provides only HTML without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://addcal.co/documentation/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AddCal provides a suite of tools that let users create calendar event links, manage RSVPs, and embed calendars on websites. Their platform supports smart links, subscription calendars, and automated email invites, aiming to increase event attendance. The service offers a free tier with unlimited events and paid plans for advanced features, targeting event organizers, marketers, and developers needing seamless calendar integration.
image: https://cdn.addcal.co/static/og.webp
layout: provider
modified: '2026-10-31'
name: AddCal
nav: Providers
network: true
overview: 'AddCal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar, Event Management, Software-as-a-Service, Integration, and Productivity.


  AddCal''s developer surface includes support, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 22 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 29.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/addcal-co/addcal-co-2026-12-08T091059.png
security:
- kind: domain-security
  name: AddCal Domain Security
  slug: addcal-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AddCal Vulnerability Disclosure
  slug: addcal-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AddCal Trust Center
  slug: addcal-co-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
slug: addcal-co
tags:
- Calendar
- Event Management
- Software-as-a-Service
- Integration
- Productivity
- Company
website: https://addcal.co/
---
