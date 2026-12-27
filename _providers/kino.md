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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/kino/hosts/kino-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kino-hosts.yml
- group: other
  href: https://artifacts.apis.io/kino/vendors/kino-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kino-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kinolorber.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kinolorber.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://kinolorber.com/press
- group: start
  title: ''
  type: Login
  url: https://kinolorber.com/login
- group: auth
  href: https://artifacts.apis.io/kino/security/kino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kinolorber.com/
coverage:
  checked: '2026-12-05'
  detail: Kino Lorber provides film distribution and streaming services but does not expose a public API.
  evidence:
  - status: 200
    url: https://kinolorber.com/
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Kino Lorber is a US‑based film distribution and streaming company that curates classic, independent, and documentary cinema. It operates an online storefront, streaming platform, and educational licensing service, offering titles across theatrical, DVD/Blu‑ray, and digital formats. The company also runs the Kino Film Collection and partners with MHz Choice for curated streaming content, serving both consumers and institutions.
image: https://kinolorber.com/userFiles/uploads/kino-lorber.jpg
layout: provider
modified: '2026-12-05'
name: Kino Lorber
nav: Providers
network: true
overview: Kino Lorber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Film, Distribution, Streaming, Education, and Classic Cinema.
random_paper: 33
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kino/kino-2026-12-08T222833.png
security:
- kind: domain-security
  name: Kino Lorber Domain Security
  slug: kino-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kino
tags:
- Film
- Distribution
- Streaming
- Education
- Classic Cinema
- Company
website: https://kinolorber.com/
---
