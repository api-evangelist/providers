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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation not publicly available; no machine-readable contract discovered.
  name: Braincube API
  slug: braincube-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/braincube7f2a/llms/braincube7f2a-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braincube7f2a-llms.txt
- group: agent
  href: https://artifacts.apis.io/braincube7f2a/well-known/braincube7f2a-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braincube7f2a-well-known.yml
- group: other
  href: https://artifacts.apis.io/braincube7f2a/hosts/braincube7f2a-hosts.yml
  title: ''
  type: Hosts
  url: hosts/braincube7f2a-hosts.yml
- group: other
  href: https://artifacts.apis.io/braincube7f2a/vendors/braincube7f2a-vendors.yml
  title: ''
  type: Vendors
  url: vendors/braincube7f2a-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://braincube.com/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://braincube.com/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://braincube.com/privacy/
- group: auth
  href: https://artifacts.apis.io/braincube7f2a/security/braincube7f2a-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braincube7f2a-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://braincube.com
- group: other
  href: https://artifacts.apis.io/braincube7f2a/privacy/braincube7f2a-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/braincube7f2a-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/braincube7f2a/compliance/braincube7f2a-compliance.yml
  title: ''
  type: Attestations
  url: compliance/braincube7f2a-compliance.yml
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 200
    url: https://braincube.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Braincube is a real-time process optimization platform delivering industrial AI solutions for manufacturers. It provides a cloud-based analytics suite that ingests plant data, applies advanced algorithms, and offers actionable insights to reduce variability, improve margin, and accelerate decision-making across industries such as pulp & paper, building materials, tires, food & beverage, and mining. The company emphasizes continuous adaptation of operations, supporting roles from leadership to frontline teams, and offers a range of tools including productivity management, process engineering, and resource optimization.
image: https://16d524a6.delivery.rocketcdn.me/wp-content/uploads/2024/12/Logo-Partners-1.svg
layout: provider
modified: '2026-10-03'
name: Braincube7f2a
nav: Providers
network: true
overview: Braincube7f2a is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial AI, Process Optimization, Manufacturing, and Real-Time Analytics.
random_paper: 3
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/braincube7f2a/braincube7f2a-2026-11-03T122432.png
security:
- kind: domain-security
  name: Braincube7f2a Domain Security
  slug: braincube7f2a-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: braincube7f2a
tags:
- Company
- Industrial AI
- Process Optimization
- Manufacturing
- Real-Time Analytics
website: https://braincube.com
---
