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
- description: Birch Hill provides on‑chain lending and tokenized asset market APIs as documented in their developer portal.
  name: Birch Hill API
  slug: birch-hill-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/birch-hill/llms/birch-hill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/birch-hill-llms.txt
- group: agent
  href: https://artifacts.apis.io/birch-hill/well-known/birch-hill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/birch-hill-well-known.yml
- group: other
  href: https://artifacts.apis.io/birch-hill/hosts/birch-hill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/birch-hill-hosts.yml
- group: other
  href: https://artifacts.apis.io/birch-hill/vendors/birch-hill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/birch-hill-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://birchhill.io/docs/Privacy%20Policy.pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.birchhill.io/vault-books/birch-hill-rwa-usdc/7.-onboarding-workflow
- group: docs
  title: ''
  type: Documentation
  url: https://docs.birchhill.io/
- group: auth
  href: https://artifacts.apis.io/birch-hill/security/birch-hill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birch-hill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://birchhill.io
coverage:
  checked: '2026-12-11'
  detail: Documentation exists at https://docs.birchhill.io but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract could be found.
  evidence:
  - status: error
    url: https://api.birchhill.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Birch Hill is an institutional digital asset infrastructure firm focused on on‑chain lending and tokenized asset markets. It builds credit networks for institutions operating on blockchain, offering on‑chain lending, asset tokenization, and a suite of financial services for digital assets.
image: https://www.birchhill.io/logo2.png
layout: provider
modified: '2026-12-10'
name: Birch Hill
nav: Providers
network: true
overview: 'Birch Hill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Blockchain, Digital Assets, and Lending.


  Birch Hill''s developer surface includes getting-started guide, documentation, and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Birch Hill Domain Security
  slug: birch-hill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: birch-hill
tags:
- Company
- Finance
- Blockchain
- Digital Assets
- Lending
website: https://birchhill.io
---
