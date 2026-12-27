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
- description: Facteus provides a data platform but no public machine‑readable API contract was found.
  name: Facteus API
  slug: facteus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/facteus/llms/facteus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facteus-llms.txt
- group: agent
  href: https://artifacts.apis.io/facteus/well-known/facteus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facteus-well-known.yml
- group: other
  href: https://artifacts.apis.io/facteus/hosts/facteus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facteus-hosts.yml
- group: other
  href: https://artifacts.apis.io/facteus/vendors/facteus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facteus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facteus.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.facteus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facteus.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://facteus.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://docs.facteus.com/
- group: auth
  href: https://artifacts.apis.io/facteus/security/facteus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facteus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facteus.com
coverage:
  checked: '2026-12-02'
  detail: Docs site returns 403 for OpenAPI files and no machine‑readable spec was discovered.
  evidence:
  - status: 403
    url: https://docs.facteus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Facteus provides verified consumer transaction data to investors, businesses, and agencies, enabling data-driven decisions through alternative data insights. Their platform aggregates purchase-based audience information, offering products such as Beacon, Spectrum, Chroma, Acuity, and Beam to deliver market signals, competitive intelligence, and performance benchmarking across industries.
image: https://facteus.com/wp-content/uploads/2026/11/facteus-consumer-transaction-data-social-20261102.webp
layout: provider
modified: '2026-12-01'
name: Facteus
nav: Providers
network: true
overview: 'Facteus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Finance, Analytics, and Alternative Data.


  Facteus'' developer surface includes documentation and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Facteus Domain Security
  slug: facteus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: facteus
tags:
- Company
- Data
- Finance
- Analytics
- Alternative Data
- Marketing
website: https://facteus.com
---
