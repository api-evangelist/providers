---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- group: agent
  href: https://artifacts.apis.io/mentalka-app/llms/mentalka-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentalka-app-llms.txt
- group: other
  href: https://artifacts.apis.io/mentalka-app/hosts/mentalka-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentalka-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentalka-app/vendors/mentalka-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentalka-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentalka.app/en/privacy
- group: auth
  href: https://artifacts.apis.io/mentalka-app/security/mentalka-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentalka-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentalka.app/
coverage:
  checked: '2026-11-18'
  detail: API reference endpoint https://mentalka.app/api returns 404, no OpenAPI or other contract discovered.
  evidence:
  - status: 404
    url: https://mentalka.app/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mentalka provides an online platform offering a wide range of psychological self‑assessment tests, including anxiety, depression, burnout, loneliness, and more. Users can take tests anonymously without registration, receive personalized feedback, and optionally share their email for further consultation. The service is run by psychologist Serhii Protopopov and emphasizes data privacy, storing only minimal, non‑identifiable information.
image: https://mentalka.app/og/share/en/home.png
layout: provider
modified: '2026-11-18'
name: Mentalka
nav: Providers
network: true
overview: Mentalka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Psychology, Self Assessment, and Privacy.
random_paper: 11
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mentalka-app/mentalka-app-2026-12-08T230736.png
security:
- kind: domain-security
  name: Mentalka Domain Security
  slug: mentalka-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mentalka-app
tags:
- Company
- Mental Health
- Psychology
- Self Assessment
- Privacy
website: https://mentalka.app/
---
