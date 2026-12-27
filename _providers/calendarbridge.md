---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CalendarBridge provides calendar syncing and scheduling features via its web application. No public machine‑readable API contract was found.
  name: CalendarBridge API
  slug: calendarbridge-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/calendarbridge/plans/calendarbridge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calendarbridge-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.calendarbridge.com/
- group: design
  href: https://artifacts.apis.io/calendarbridge/conformance/calendarbridge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calendarbridge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calendarbridge/llms/calendarbridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calendarbridge-llms.txt
- group: other
  href: https://artifacts.apis.io/calendarbridge/hosts/calendarbridge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calendarbridge-hosts.yml
- group: other
  href: https://artifacts.apis.io/calendarbridge/vendors/calendarbridge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calendarbridge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calendarbridge.com/terms-and-privacy/
- group: operate
  title: ''
  type: Support
  url: https://help.calendarbridge.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calendarbridge.com/privacy-controls/
- group: start
  title: ''
  type: Login
  url: https://app.calendarbridge.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.calendarbridge.com/user-docs/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://help.calendarbridge.com/
- group: auth
  href: https://artifacts.apis.io/calendarbridge/security/calendarbridge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/calendarbridge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/calendarbridge/security/calendarbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calendarbridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calendarbridge.com
- group: company
  title: ''
  type: Blog
  url: https://calendarbridge.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://calendarbridge.com/pricing-individual/
- group: commercial
  title: ''
  type: Pricing
  url: https://calendarbridge.com/pricing-group/
- group: commercial
  href: https://artifacts.apis.io/calendarbridge/terms/calendarbridge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calendarbridge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calendarbridge/privacy/calendarbridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calendarbridge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calendarbridge/compliance/calendarbridge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/calendarbridge-compliance.yml
- group: other
  href: https://artifacts.apis.io/calendarbridge/eligibility/calendarbridge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calendarbridge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calendarbridge/ai-preferences/calendarbridge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calendarbridge-ai-preferences.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation pages are public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite probing known paths.
  evidence:
  - status: 200
    url: https://app.calendarbridge.com/openapi.json
  - status: 404
    url: https://help.calendarbridge.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: CalendarBridge syncs calendars together in real-time and provides scheduling pages built for people with multiple calendars. It enables seamless integration across Google, Outlook, and iCloud calendars, offering a unified view and automated scheduling to simplify coordination for individuals and teams.
image: https://calendarbridge.com/wp-content/uploads/2026/09/CalendarBridge.jpg
layout: provider
modified: '2026-11-03'
name: CalendarBridge
nav: Providers
network: true
overview: 'CalendarBridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calendar, Scheduling, and Integration.


  CalendarBridge''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: CalendarBridge Plans Pricing
  plan_count: 8
  slug: calendarbridge-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 31.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.34
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calendarbridge/calendarbridge-2026-12-08T195205.png
security:
- kind: domain-security
  name: CalendarBridge Domain Security
  slug: calendarbridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CalendarBridge Trust Center
  slug: calendarbridge-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: calendarbridge
tags:
- Company
- Calendar
- Scheduling
- Integration
website: https://calendarbridge.com
---
