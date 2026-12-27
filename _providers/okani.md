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
- group: other
  href: https://artifacts.apis.io/okani/hosts/okani-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/okani-hosts.yml
- group: auth
  href: https://artifacts.apis.io/okani/security/okani-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okani-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okani.care/
coverage:
  checked: '2026-12-23'
  detail: okani.care is a single-page marketing app with only a demo-request form; its rendered pages carry no developer docs, API reference or SDK links, every path (/openapi.json, /swagger.json, /llms.txt, /.well-known/*) returns the same 2,045-byte HTML shell, the bundle references no API host, and api.okani.care does not resolve.
  evidence:
  - status: 200
    url: https://okani.care/
  - status: 200
    url: https://okani.care/openapi.json
  - status: null
    url: https://www.okani.care/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Okani (styled OKANI HEALTH; legal entity shown on its site as Okani Health Technologies) is a healthcare efficiency platform for physicians, surfaced via the API Evangelist harvest backlog as a Y Combinator portfolio company. Its site describes AI-assisted clinical documentation with voice-to-text note generation, time and appointment management, clinical decision support, patient engagement messaging and a HIPAA-oriented data security posture. The public site is a single-page marketing app with a demo request form; it publishes no developer documentation, API reference, SDKs or machine-readable contracts.
layout: provider
modified: '2026-12-23'
name: Okani
nav: Providers
network: true
overview: Okani is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Clinical Documentation, and Artificial Intelligence.
plans:
- name: Okani Plans Pricing
  plan_count: 0
  slug: okani-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Okani Rate Limits
  slug: okani-rate-limits
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Okani Domain Security
  slug: okani-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: okani
tags:
- Company
- Healthcare
- Health Tech
- Clinical Documentation
- Artificial Intelligence
- Physicians
website: https://okani.care/
---
