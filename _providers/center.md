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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/center/well-known/center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/center-well-known.yml
- group: other
  href: https://artifacts.apis.io/center/hosts/center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/center-hosts.yml
- group: other
  href: https://artifacts.apis.io/center/vendors/center-vendors.yml
  title: ''
  type: Vendors
  url: vendors/center-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://center.com/terms?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://center.com/privacy?lang=en
- group: auth
  href: https://artifacts.apis.io/center/security/center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/center-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://center.com/
- group: commercial
  href: https://artifacts.apis.io/center/terms/center-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/center-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/center/privacy/center-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/center-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/center/eligibility/center-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/center-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/center/ai-preferences/center-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/center-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/center/data-license/center-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/center-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: The provider’s documentation is only available via a JavaScript‑rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://center.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Center is a personal assistant platform that operates via SMS and messaging. Users can text Center to ask questions, make bookings, manage errands, and access integrated services like Gmail, Google Calendar, Drive, and Contacts. The service emphasizes privacy, offering opt‑out options and clear terms. It targets consumers seeking convenient, text‑based interactions for daily tasks and information retrieval.
layout: provider
modified: '2026-10-07'
name: Center
nav: Providers
network: true
overview: Center is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Assistant, SMS, Messaging, and Artificial Intelligence.
random_paper: 1
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    base: 11.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/center/center-2026-11-03T123640.png
security:
- kind: domain-security
  name: Center Domain Security
  slug: center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: center
tags:
- Company
- Personal Assistant
- SMS
- Messaging
- Artificial Intelligence
- Privacy
website: https://center.com/
---
