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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/localeventstracker-com/security/localeventstracker-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/localeventstracker-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/localeventstracker-com/hosts/localeventstracker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localeventstracker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/localeventstracker-com/vendors/localeventstracker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localeventstracker-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/localeventstracker-com/security/localeventstracker-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/localeventstracker-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/localeventstracker-com/security/localeventstracker-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/localeventstracker-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/localeventstracker-com/security/localeventstracker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localeventstracker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localeventstracker.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://localeventstracker.com/mcp
  - status: 200
    url: https://localeventstracker.com/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: 'localeventstracker-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-17'
name: localeventstracker-com
nav: Providers
network: true
overview: localeventstracker-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Alerts, and AI Assistant.
random_paper: 16
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.02
      facet: regulatory
      mean: 17.9
      score: 18.0
      weight: 0.15
    base: 5.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 26.8
    operational_transparency: 9.5
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/localeventstracker-com/localeventstracker-com-2026-12-08T225114.png
security:
- kind: domain-security
  name: localeventstracker-com Domain Security
  slug: localeventstracker-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: localeventstracker-com Vulnerability Disclosure
  slug: localeventstracker-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: localeventstracker-com Trust Center
  slug: localeventstracker-com-trust-center
  summary_line: trust center published
slug: localeventstracker-com
tags:
- Event
- Alerts
- AI Assistant
website: https://localeventstracker.com/
---
