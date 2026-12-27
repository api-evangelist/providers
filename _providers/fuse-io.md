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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.fuse.io
  baseurl_source: declared
  description: Trade API offering token swap capabilities
  name: Fuse Trade API
  slug: fuse-trade-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/fuse-io/changelog/fuse-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fuse-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fuse-io/conformance/fuse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fuse-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fuse-io/llms/fuse-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuse-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fuse-io/a2a/fuse-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fuse-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fuse-io/well-known/fuse-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fuse-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fuse-io/hosts/fuse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fuse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fuse-io/vendors/fuse-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fuse-io-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.fuse.io/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fuse.io/docs/basics/overview/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fuse.io/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/fuse-io/security/fuse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fuse.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fuse.io/
- group: operate
  title: ''
  type: Support
  url: https://forum.fuse.io/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/jpPMeSZ
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fuseio
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fuse_network
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fuseio
created: '2026-11-09'
description: Fuse is an EVM‑compatible Layer‑1 blockchain purpose‑built for consumer‑scale payments. Since 2019 it has processed over 135 million transactions, supports 150+ ecosystem projects, and offers sub‑2‑second finality at a cost of $0.0001 per transaction. The platform enables low‑cost Web3 payments and provides tools for developers to build on the Fuse network.
image: https://cdn.prod.website-files.com/63a6d0820bd1f472b4150067/6a02ec257e12a423e269d0eb_fuse-open-graph.jpg
layout: provider
modified: '2026-11-09'
name: Fuse
nav: Providers
network: true
overview: 'Fuse is listed with 1 API on the [APIs.io](https://apis.io/) network: Trade API. Tagged areas include Blockchain, Payments, Web3, Cryptocurrency, and Developer Platform.


  Fuse''s developer surface includes changelog, getting-started guide, API reference, documentation, support, and 14 more developer resources.'
random_paper: 16
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 19.5
      score: 7.3
      weight: 0.15
    base: 29.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 36.7
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fuse-io/fuse-io-2026-12-08T211127.png
security:
- kind: domain-security
  name: Fuse Domain Security
  slug: fuse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fuse-io
tags:
- Blockchain
- Payments
- Web3
- Cryptocurrency
- Developer Platform
website: https://fuse.io/
---
