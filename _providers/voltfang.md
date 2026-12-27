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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/voltfang/llms/voltfang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voltfang-llms.txt
- group: auth
  href: https://artifacts.apis.io/voltfang/well-known/voltfang-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voltfang-security.txt
- group: agent
  href: https://artifacts.apis.io/voltfang/well-known/voltfang-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voltfang-well-known.yml
- group: other
  href: https://artifacts.apis.io/voltfang/hosts/voltfang-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voltfang-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://voltfang.de/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voltfang.de/datenschutz/
- group: start
  title: ''
  type: Login
  url: https://voltfang.de/partnerportal/login/
- group: company
  title: ''
  type: Blog
  url: https://voltfang.de/en/about-us/blog/
- group: auth
  href: https://artifacts.apis.io/voltfang/security/voltfang-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voltfang-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voltfang/security/voltfang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltfang-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voltfang.de
coverage:
  checked: '2026-12-25'
  detail: Voltfang's website provides no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://voltfang.de
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Voltfang provides energy solutions focused on battery storage and electricity trading for commercial and industrial customers. Their services cover the entire value chain from planning, installation, grid connection, to ongoing operation, aiming to reduce operating costs from day one. By integrating advanced storage technologies with market trading platforms, Voltfang enables businesses to optimize energy consumption, participate in energy markets, and achieve sustainability goals while maintaining reliable power supply.
image: https://voltfang.de/wp-content/uploads/2026/02/260225_Installateur_am_Batteriespeicher_Frenger.jpg
layout: provider
modified: '2026-12-24'
name: Voltfang
nav: Providers
network: true
overview: 'Voltfang is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Storage, Trading, Industrial, and Sustainability.


  Voltfang''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 13.2
      score: 20.0
      weight: 0.15
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voltfang Domain Security
  slug: voltfang-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Voltfang Vulnerability Disclosure
  slug: voltfang-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: voltfang
tags:
- Energy
- Storage
- Trading
- Industrial
- Sustainability
website: https://voltfang.de
---
