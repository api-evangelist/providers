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
- description: Empirik API – no public machine‑readable contract discovered.
  name: Empirik API
  slug: empirik-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/empirik/hosts/empirik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empirik-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://empirik.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://empirik.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/empirik/security/empirik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empirik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empirik.ai/
- group: company
  title: ''
  type: Blog
  url: https://empirik.ai/blog
- group: commercial
  href: https://artifacts.apis.io/empirik/terms/empirik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/empirik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/empirik/privacy/empirik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/empirik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/empirik/eligibility/empirik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/empirik-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/empirik/data-license/empirik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/empirik-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Empirik's website provides product information but no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API specification.
  evidence:
  - status: 0
    url: https://empirik.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Empirik provides a change observability platform that gives AI agents operational context to understand dependencies, ownership, changes, and risk. Trusted by platform and engineering teams, it enables system‑aware AI coding, risk assessment, and improved developer productivity across modern software ecosystems.
image: https://empirik.ai/empirik_og1.jpg
layout: provider
modified: '2026-10-28'
name: Empirik
nav: Providers
network: true
overview: 'Empirik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Observability, Change Management, and Platform Engineering.


  Empirik''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/empirik/empirik-2026-11-03T131500.png
security:
- kind: domain-security
  name: Empirik Domain Security
  slug: empirik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: empirik
tags:
- Company
- Artificial Intelligence
- Observability
- Change Management
- Platform Engineering
website: https://empirik.ai/
---
