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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference mentioned on the Rank1 website, though no machine‑readable spec is available.
  name: Rank1 API
  slug: rank1-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rank1-so/llms/rank1-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rank1-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/rank1-so/well-known/rank1-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rank1-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/rank1-so/hosts/rank1-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rank1-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/rank1-so/vendors/rank1-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rank1-so-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rank1.so/terms.html
- group: auth
  href: https://artifacts.apis.io/rank1-so/security/rank1-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rank1-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rank1.so/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite public API reference page.
  evidence:
  - status: 404
    url: https://rank1.so/api
  - status: 0
    url: https://api.rank1.so/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rank1 provides a platform that helps businesses discover and engage with potential customers by turning online conversations into sales opportunities. It aggregates high‑intent queries from social media, forums, and the web, then surfaces them to users who can respond with tailored replies. The service includes free tools, AI‑assisted drafting, and a simple CRM‑like pipeline to track interactions, aiming to replace spreadsheets for small teams without enterprise pricing.
image: https://rank1.so/assets/og-card.png
layout: provider
modified: '2026-11-22'
name: rank1
nav: Providers
network: true
overview: rank1 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Sales, Artificial Intelligence, and Marketing.
random_paper: 28
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: rank1 Domain Security
  slug: rank1-so-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rank1-so
tags:
- Company
- CRM
- Sales
- Artificial Intelligence
- Marketing
website: https://rank1.so/
---
