---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.norberthealth.com/
- group: company
  title: ''
  type: About
  url: https://www.norberthealth.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.norberthealth.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@norberthealth.com
- group: company
  title: ''
  type: Careers
  url: https://norbert-health.breezy.hr/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/norbert-health/
- group: auth
  href: https://artifacts.apis.io/norbert-health/security/norbert-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norbert-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/norbert-health/conformance/norbert-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/norbert-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/norbert-health/llms/norbert-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/norbert-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/norbert-health/plans/norbert-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/norbert-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/norbert-health/rate-limits/norbert-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/norbert-health-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/norbert-health/privacy/norbert-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/norbert-health-privacy-policy.yml
coverage:
  checked: '2026-08-17'
  detail: Norbert Health's entire public web presence is three pages (/, /about, /privacy-policy) with a "Book a demo" mailto as its only call to action; the sole API host, api.norberthealth.com, is a private AWS API Gateway backing the NORBERT Health Android app that answers HTTP 403 {"message":"Forbidden"} on every path including the root.
  evidence:
  - status: 200
    url: https://www.norberthealth.com/
  - status: 403
    url: https://api.norberthealth.com/
  - status: 403
    url: https://api.norberthealth.com/openapi.json
  - status: 525
    url: https://docs.norberthealth.com/openapi.json
  - status: 404
    url: https://www.norberthealth.com/.well-known/agent-card.json
  - status: 404
    url: https://www.norberthealth.com/llms.txt
  - status: 404
    url: https://github.com/norbert-health
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Norbert Health, Inc. builds "Norbert", an autonomous care manager for nursing homes and rehabilitation facilities — a robot-mounted or tabletop AI module that plans rounding schedules, contactlessly senses patient vitals and behavior, and writes clinical notes without additional staff. Its multimodal sensing stack captures pulse and respiratory rate, room presence and activity, mobility and gait, environmental context, and cognitive signals from vocal biomarkers, then turns them into tasks, role-specific alerts, and structured EMR notes. Founded in 2019 by Alexandre Winter with offices in Brooklyn, Paris, and Montreal, the company raised a $5M Seed II in 2021 co-led by Serena Capital and HCVC. The device is investigational and limited by US federal law to investigational use pending FDA clearance. Norbert Health publishes no public API, developer portal, or machine-readable contract; integration is arranged through a sales conversation.
image: https://www.norberthealth.com/assets/logo.png
layout: provider
modified: '2026-08-17'
name: Norbert Health
nav: Providers
network: true
overview: 'Norbert Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Health, Remote Patient Monitoring, and Medical Devices.


  Norbert Health''s developer surface includes support and 11 more developer resources.'
plans:
- name: Norbert Health Plans Pricing
  plan_count: 0
  slug: norbert-health-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Norbert Health Rate Limits
  slug: norbert-health-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/norbert-health/norbert-health-2026-09-02T150759.png
security:
- kind: domain-security
  name: Norbert Health Domain Security
  slug: norbert-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: norbert-health
tags:
- Company
- Health Tech
- Health
- Remote Patient Monitoring
- Medical Devices
- Robotics
- Artificial Intelligence
- Senior Care
- Vital Signs
- Clinical Documentation
website: https://www.norberthealth.com/
---
