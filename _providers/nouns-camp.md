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
  href: https://artifacts.apis.io/nouns-camp/hosts/nouns-camp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nouns-camp-hosts.yml
- group: other
  href: https://artifacts.apis.io/nouns-camp/vendors/nouns-camp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nouns-camp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nouns-camp/security/nouns-camp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nouns-camp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nouns.camp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/obvious-inc
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/obvious-inc/nouns-camp-monorepo
coverage:
  checked: '2026-12-25'
  detail: Nouns Camp shut down on 2026-09-30; nouns.camp now returns a 1.9 KB static farewell page pointing to nouns.wtf, api.nouns.camp has no DNS record, and the obvious-inc/nouns-camp-monorepo main branch retains only the farewell index.html, favicon, service worker and vercel.json — no public API, documentation host, or machine-readable contract was ever published.
  evidence:
  - status: 200
    url: https://nouns.camp/
  - status: 404
    url: https://www.nouns.camp/openapi.json
  - status: 200
    url: https://api.github.com/repos/obvious-inc/nouns-camp-monorepo/git/trees/main?recursive=1
  reason: defunct
  state: none
created: '2026-12-23'
description: Camp (Nouns Camp) was a Nouns DAO governance client built and maintained by Obvious, Inc., a Y Combinator-backed team based in Stockholm. The web application provided an interface for viewing onchain proposals, casting votes, participating in Reddit-style discussion topics, tracking the DAO treasury, and following auctions for the Nouns NFT collection. Development was funded by Nouns DAO Proposal 463. The hosted service sunset on September 30, 2026, and nouns.camp now serves a static farewell page pointing to nouns.wtf; the GPL-3.0 licensed source remains publicly available on GitHub under obvious-inc/nouns-camp-monorepo.
layout: provider
modified: '2026-12-25'
name: Camp
nav: Providers
network: true
overview: Camp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nouns DAO, Governance, Web3, Blockchain, and DAO Tooling.
random_paper: 25
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Camp Domain Security
  slug: nouns-camp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nouns-camp
tags:
- Nouns DAO
- Governance
- Web3
- Blockchain
- DAO Tooling
- Ethereum
- Open Source
- GovTech
website: https://nouns.camp
---
