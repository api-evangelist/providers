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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/stealth-worker/security/stealth-worker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stealth-worker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stealthworker.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/8256763
- group: operate
  title: ''
  type: Support
  url: https://eepurl.com/dnxty1
created: '2026-07-17'
description: Stealth Worker is a cybersecurity staffing marketplace (Y Combinator W2016) that connects companies with vetted, contract-based information security, cloud security, privacy, and compliance professionals at competitive hourly rates. Engagements range from a few hours a week to full-time, covering InfoSec staffing, GDPR / data protection officer services, penetration testing, security architecture, SOC 2 / SOX / HIPAA / PCI audit and compliance, and CISO-as-a-service. Roughly 80% of consultants are US-based, with coverage across Europe, Asia, and Australia in 15+ countries. It is a professional-services company with no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stealth-worker.png
layout: provider
modified: '2026-07-21'
name: Stealth Worker
nav: Providers
network: true
overview: 'Stealth Worker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Compliance, Privacy, and Security Staffing.


  Stealth Worker''s developer surface includes support and 3 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.21
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stealth-worker/stealth-worker-2026-09-02T160828.png
security:
- kind: domain-security
  name: Stealth Worker Domain Security
  slug: stealth-worker-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stealth-worker
tags:
- Company
- Cybersecurity
- Compliance
- Privacy
- Security Staffing
- Consulting
- Info Sec
website: https://www.stealthworker.com
---
