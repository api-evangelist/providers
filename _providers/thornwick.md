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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/thornwick/hosts/thornwick-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thornwick-hosts.yml
- group: auth
  href: https://artifacts.apis.io/thornwick/security/thornwick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thornwick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thornwick.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revi.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: thornwick.com describes a buy-side M&A advisory firm (trade name of Revi Group, Inc.) with no product, developer docs, API host or contract; api.thornwick.com and docs.thornwick.com do not resolve and the former Revi software domain redirects to the advisory homepage.
  evidence:
  - status: 200
    url: https://thornwick.com/
  - status: 200
    url: https://revi.ai/
  - status: 404
    url: https://thornwick.com/terms
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Thornwick is a buy-side M&A advisory firm, a trade name of Revi Group, Inc. and a Y Combinator Fall 2024 company. It finds and approaches privately held companies that are not for sale on behalf of acquirers (operating companies and private equity firms), using a proprietary dataset of active acquirers and potential sellers in the United States. Revi, the founders' earlier deal-origination software, now redirects to thornwick.com. Thornwick publishes no public API, SDK, developer portal or machine-readable contract.
image: https://thornwick.com/social/thornwick.png
layout: provider
modified: '2026-12-24'
name: Thornwick
nav: Providers
network: true
overview: Thornwick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, M&A Advisory, Mergers and Acquisitions, Private Equity, and Deal-Origination.
random_paper: 25
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thornwick Domain Security
  slug: thornwick-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thornwick
tags:
- Company
- M&A Advisory
- Mergers and Acquisitions
- Private Equity
- Deal-Origination
- Financial Services
website: https://thornwick.com/
---
