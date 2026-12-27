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
  href: https://artifacts.apis.io/partnerhq/hosts/partnerhq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/partnerhq-hosts.yml
- group: auth
  href: https://artifacts.apis.io/partnerhq/security/partnerhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partnerhq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trypartnerhq.com
coverage:
  checked: '2026-12-23'
  detail: PartnerHQ's only known host, trypartnerhq.com (the website its Y Combinator listing names), has nameservers on Squarespace/NS1 but no A record, so nothing answers on it or on api.trypartnerhq.com, and no npm, PyPI, RubyGems, crates.io package or GitHub org exists for it.
  evidence:
  - status: no-dns-a-record
    url: https://trypartnerhq.com
  - status: no-dns-a-record
    url: dns:api.trypartnerhq.com
  - status: no-dns-a-record
    url: https://www.trypartnerhq.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PartnerHQ is a San Francisco startup from Y Combinator's Winter 2024 batch, founded in 2024, that runs a marketplace where B2B companies buy warm introductions and individuals monetize their professional networks, built on a professional relationship graph indexed from relationship signals. No public API, developer documentation or machine-readable contract was found, and its website trypartnerhq.com did not resolve in DNS when checked on 2026-12-23.
layout: provider
modified: '2026-12-23'
name: PartnerHQ
nav: Providers
network: true
overview: PartnerHQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Lead Generation, Professional Networking, and Marketplace.
random_paper: 21
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PartnerHQ Domain Security
  slug: partnerhq-domain-security
  summary_line: DMARC
slug: partnerhq
tags:
- Company
- Sales
- Lead Generation
- Professional Networking
- Marketplace
- B2B
website: https://trypartnerhq.com
---
