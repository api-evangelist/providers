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
    consent_identity: deployed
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/l3r-io/llms/l3r-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/l3r-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/l3r-io/well-known/l3r-io-3drights-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/l3r-io-3drights-security.txt
- group: agent
  href: https://artifacts.apis.io/l3r-io/well-known/l3r-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/l3r-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/l3r-io/hosts/l3r-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/l3r-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/l3r-io/vendors/l3r-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/l3r-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3drights.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3drights.com/privacy
- group: auth
  href: https://artifacts.apis.io/l3r-io/security/l3r-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/l3r-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://l3r.io/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://l3r.io/
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: L3R, Inc. provides AI‑powered real‑property, municipal and critical‑infrastructure data services. Through its Open MCP platform, L3R enables developers to query public records, property details, energy infrastructure, and planning filings via natural‑language interfaces and programmatic APIs. The company focuses on delivering accurate, up‑to‑date public‑record information to power applications in real‑estate, urban planning, compliance, and AI‑driven analytics.
image: https://3drights.com/og-l3r-v2.png
layout: provider
modified: '2026-12-25'
name: L3R
nav: Providers
network: true
overview: L3R is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Data Services, Public Records, and Infrastructure.
random_paper: 14
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: L3R Domain Security
  slug: l3r-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: l3r-io
tags:
- Real Estate
- Artificial Intelligence
- Data Services
- Public Records
- Infrastructure
website: https://l3r.io/
---
