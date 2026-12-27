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
  href: https://artifacts.apis.io/nqb8/hosts/nqb8-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nqb8-hosts.yml
- group: other
  href: https://artifacts.apis.io/nqb8/vendors/nqb8-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nqb8-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nqb8/security/nqb8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nqb8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nqb8.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.nqb8.com/
coverage:
  checked: '2026-12-25'
  detail: NQB8 is a venture studio whose site (nqb8.com) and blog (blog.nqb8.com) carry only marketing, careers and field-note posts; no developer portal, API reference, OpenAPI/AsyncAPI/GraphQL/MCP surface or docs host exists, and api.nqb8.com does not resolve DNS.
  evidence:
  - status: 200
    url: https://nqb8.com/
  - status: 200
    url: https://blog.nqb8.com/
  - status: 0
    url: https://api.nqb8.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: NQB8 is a venture studio that builds, scales, runs and funds ambitious companies from the idea stage, describing itself as backing "the most ambitious 1% of founders" and committing to launch four or more new companies a year across any industry. Based on its own site, the studio operates alongside founders as a long-term partner rather than a passive investor, runs an in-house careers pipeline for roles such as founding engineer and entrepreneur-in-residence, and publishes field notes and a blog that work through operating decisions — cap-table structure, founder deals, early-team hiring and investor introductions — that shape an early-stage company. NQB8 is listed in the API Evangelist network as a company stub for discoverability; it does not currently publish a developer portal, OpenAPI, AsyncAPI, GraphQL or MCP interface of its own.
image: https://nqb8.com/assets/og-home-infinity-v2.png
layout: provider
modified: '2026-12-25'
name: NQB8
nav: Providers
network: true
overview: 'NQB8 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Studio, Startup Studio, Venture Capital, and Early Stage.


  NQB8''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NQB8 Domain Security
  slug: nqb8-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nqb8
tags:
- Company
- Venture Studio
- Startup Studio
- Venture Capital
- Early Stage
- Founders
- Company Builder
- Entrepreneurship
website: https://nqb8.com/
---
