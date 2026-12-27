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
- description: MTGMon MCP endpoint providing tool list and schema.
  name: mtgmon MCP
  slug: mtgmon-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/mtgmon-com/security/mtgmon-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mtgmon-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mtgmon-com/well-known/mtgmon-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mtgmon-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mtgmon-com/well-known/mtgmon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mtgmon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mtgmon-com/hosts/mtgmon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mtgmon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mtgmon-com/vendors/mtgmon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mtgmon-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mtgmon-com/security/mtgmon-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mtgmon-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mtgmon-com/security/mtgmon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtgmon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mtgmon.com/
- group: operate
  title: ''
  type: Support
  url: https://mtgmon.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mtgmon.com/privacy
coverage:
  checked: '2026-11-18'
  detail: MCP endpoint at https://mtgmon.com/mcp returns event-stream but no OpenAPI or other machine-readable contract could be retrieved without POST requests.
  evidence:
  - status: 200
    url: https://mtgmon.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: mtgmon provides mortgage market data for analysts and AI agents, covering over 4,600 active U.S. lenders, SEC filings, live rates, MBS basis, and loan performance from Fannie Mae and Freddie Mac. It offers comprehensive analytics to support financial modeling, risk assessment, and AI-driven insights into the mortgage industry.
image: https://mtgmon.com/og-image.png
layout: provider
modified: '2026-11-18'
name: mtgmon
nav: Providers
network: true
overview: 'mtgmon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage, Analytics, Data, and Finance.


  mtgmon''s developer surface includes support and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mtgmon Domain Security
  slug: mtgmon-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: mtgmon Vulnerability Disclosure
  slug: mtgmon-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mtgmon-com
tags:
- Mortgage
- Analytics
- Data
- Finance
website: https://mtgmon.com/
---
