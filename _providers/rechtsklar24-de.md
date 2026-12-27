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
- description: Legal compliance API for German online shops, providing automated checks and reports.
  name: Rechtsklar24 API
  slug: rechtsklar24-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rechtsklar24-de/llms/rechtsklar24-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rechtsklar24-de-llms.txt
- group: other
  href: https://artifacts.apis.io/rechtsklar24-de/hosts/rechtsklar24-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rechtsklar24-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rechtsklar24-de/security/rechtsklar24-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rechtsklar24-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rechtsklar24.de/
- group: docs
  title: ''
  type: Documentation
  url: https://rechtsklar24.de/ratgeber.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rechtsklar24.de/datenschutz.html
coverage:
  detail: Documentation page exists but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or MCP spec could be retrieved.
  evidence:
  - status: 200
    url: https://rechtsklar24.de/ratgeber.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rechtsklar24 provides automated legal compliance checks for German online shops, offering free scans for common legal pitfalls such as GDPR, price indication, and consumer rights. The service generates detailed reports, highlights violations, and offers a paid subscription for continuous monitoring. Based in Ellwangen, Germany, the company aims to protect e‑commerce operators from costly legal disputes.
image: https://rechtsklar24.de/brand/favicon-rechtsklar24-512.png
layout: provider
modified: '2026-11-22'
name: Rechtsklar24
nav: Providers
network: true
overview: 'Rechtsklar24 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, E-Commerce, Compliance, and Germany.


  Rechtsklar24''s developer surface includes documentation and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.61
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rechtsklar24 Domain Security
  slug: rechtsklar24-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rechtsklar24-de
tags:
- Company
- Legal Tech
- E-Commerce
- Compliance
- Germany
website: https://rechtsklar24.de/
---
