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
- description: Developer API reference for Colony Networks' decentralized finance platform, covering SDKs and on-chain tools.
  name: Colony Networks API
  slug: colony-networks-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/colony-networks/hosts/colony-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colony-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/colony-networks/vendors/colony-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colony-networks-vendors.yml
- group: build
  href: https://artifacts.apis.io/colony-networks/packages/colony-networks-packages.yml
  title: ''
  type: SDKs
  url: packages/colony-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/colony-networks/packages/colony-networks-packages.yml
  title: ''
  type: Packages
  url: packages/colony-networks-packages.yml
- group: auth
  href: https://artifacts.apis.io/colony-networks/security/colony-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colony-networks-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.colony.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.colony.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.colony.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.colony.io/learn/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/feVZWwysqM
- group: company
  title: ''
  type: Blog
  url: https://blog.colony.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JoinColony
- group: commercial
  title: ''
  type: TermsOfService
  url: https://colony.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://colony.io/privacy-policy
coverage:
  checked: '2026-11-29'
  detail: The developer portal provides API reference pages but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://docs.colony.io/colonyjs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Colony Networks provides a decentralized finance platform enabling teams to manage money, payments, and governance through on-chain tools. Their suite includes flexible payments, batch processing, streaming salaries, smart splits, and escrow staging, supporting both crypto and fiat transactions. The platform aims to simplify financial operations for DAOs and organizations, offering SDKs and integrations for developers to build and scale decentralized applications.
layout: provider
modified: '2026-11-29'
name: Colony Networks
nav: Providers
network: true
overview: 'Colony Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized Finance, DAO, Payments, Governance, and Cryptocurrency.


  Colony Networks'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Colony Networks Domain Security
  slug: colony-networks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: colony-networks
tags:
- Decentralized Finance
- DAO
- Payments
- Governance
- Cryptocurrency
website: https://docs.colony.io
---
