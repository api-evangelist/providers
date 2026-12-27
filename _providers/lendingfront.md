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
- description: LendingFront offers embedded lending solutions for banks, fintechs, and SaaS providers.
  name: LendingFront API
  slug: lendingfront-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lendingfront/llms/lendingfront-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendingfront-llms.txt
- group: other
  href: https://artifacts.apis.io/lendingfront/hosts/lendingfront-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lendingfront-hosts.yml
- group: other
  href: https://artifacts.apis.io/lendingfront/vendors/lendingfront-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lendingfront-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lendingfront.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.lendingfront.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lendingfront
- group: auth
  href: https://artifacts.apis.io/lendingfront/security/lendingfront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendingfront-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lendingfront.com/
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.lendingfront.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: LendingFront provides an embedded lending platform for banks, payments companies, and SaaS providers, enabling them to offer dynamic financial products to small businesses. The solution includes API-driven integration options, white‑labeling, and tools for cross‑selling, with a focus on speed, personalization, and compliance. LendingFront reports over $1 billion in capital deployed annually and serves thousands of users across three continents.
image: https://cdn.prod.website-files.com/679120e447e56ce58833bb14/6a9a07b3fd99c3c88c45105e_Lendingfront%20social.png
layout: provider
modified: '2026-12-05'
name: LendingFront
nav: Providers
network: true
overview: LendingFront is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Embedded Lending, API Platform, and SMB Solutions.
random_paper: 10
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lendingfront/lendingfront-2026-12-08T224401.png
security:
- kind: domain-security
  name: LendingFront Domain Security
  slug: lendingfront-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lendingfront
tags:
- Company
- Fintech
- Embedded Lending
- API Platform
- SMB Solutions
website: https://www.lendingfront.com/
---
