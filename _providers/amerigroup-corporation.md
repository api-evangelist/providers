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
api_count: 1
apis:
- description: No public developer API is offered; the website provides member and provider portals only.
  name: Amerigroup API
  slug: amerigroup-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://amerigroup.com/
- group: other
  href: https://artifacts.apis.io/amerigroup-corporation/hosts/amerigroup-corporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amerigroup-corporation-hosts.yml
- group: auth
  href: https://artifacts.apis.io/amerigroup-corporation/security/amerigroup-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amerigroup-corporation-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: Amerigroup provides health insurance services without a public developer API.
  evidence:
  - status: 200
    url: https://www.amerigroup.com
  reason: not-a-software-company
  state: none
created: '2026-11-29'
description: Amerigroup Corporation provides Medicaid and Medicare health insurance plans across multiple U.S. states, offering low‑cost coverage for individuals, families, and seniors. The company operates under the Amerigroup brand while also transitioning to the Wellpoint name in several regions, maintaining existing provider relationships and member benefits. It delivers member support, provider portals, and digital health tools to help customers manage their health plans and access care.
layout: provider
modified: '2026-11-29'
name: Amerigroup Corporation
nav: Providers
network: true
overview: Amerigroup Corporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Insurance, Medicaid, and Medicare.
random_paper: 8
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 16.6
      score: 4.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amerigroup-corporation/amerigroup-corporation-2026-12-08T192128.png
security:
- kind: domain-security
  name: Amerigroup Corporation Domain Security
  slug: amerigroup-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amerigroup-corporation
tags:
- Company
- Health
- Insurance
- Medicaid
- Medicare
website: https://amerigroup.com/
---
