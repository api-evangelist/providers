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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Access to Polish company data via the Nipli REST API.
  name: Nipli API
  slug: nipli-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nipli-pl/llms/nipli-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nipli-pl-llms.txt
- group: agent
  href: https://artifacts.apis.io/nipli-pl/well-known/nipli-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nipli-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/nipli-pl/hosts/nipli-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nipli-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/nipli-pl/vendors/nipli-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nipli-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nipli-pl/security/nipli-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nipli-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nipli.pl
- group: docs
  title: ''
  type: Documentation
  url: https://nipli.pl/api/dokumentacja
coverage:
  checked: '2026-12-02'
  detail: Documentation page renders a JavaScript Swagger UI without exposing a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.nipli.pl/api/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Nipli provides an API granting access to comprehensive data on over 1.2 million Polish companies, including official KRS registration details and financial information. The service enables developers to retrieve corporate identifiers, status, address, and key financial metrics for business intelligence, compliance, and market analysis purposes.
image: https://nipli.pl/opengraph-image?cdef473b90391217
layout: provider
modified: '2026-12-02'
name: Nipli
nav: Providers
network: true
overview: 'Nipli is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Polish, Business Data, and Finance.


  Nipli''s developer surface includes documentation and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nipli Domain Security
  slug: nipli-pl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nipli-pl
tags:
- Company
- Polish
- Business Data
- Finance
website: https://nipli.pl
---
