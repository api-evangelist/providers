---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Hefes Scan product, providing pricing and usage information.
  name: Hefes Scan API
  slug: hefes-scan-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hefes-net/plans/hefes-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hefes-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hefes-net/llms/hefes-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hefes-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/hefes-net/well-known/hefes-net-scan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hefes-net-scan-security.txt
- group: agent
  href: https://artifacts.apis.io/hefes-net/well-known/hefes-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hefes-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/hefes-net/hosts/hefes-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hefes-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/hefes-net/vendors/hefes-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hefes-net-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://scan.hefes.net/pricing
- group: auth
  href: https://artifacts.apis.io/hefes-net/security/hefes-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hefes-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hefes.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hefes.net/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hefes.net/privacy.html
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hefes.net/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered on any host.
  evidence:
  - status: 404
    url: https://hefes.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hefes provides software engineering and managed cloud infrastructure solutions, offering a portfolio of products such as PopeyeX crypto exchange, Hefes Scan, AssetFra, TethysX, AgroX, Liquix, and HyperCluster. The company designs, deploys, and operates systems that keep businesses running, from application platforms to cloud infrastructure, with customizable white‑label solutions and integration options for custody, KYC/AML, and licensing.
layout: provider
modified: '2026-11-11'
name: Hefes
nav: Providers
network: true
overview: 'Hefes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software Engineering, Managed Cloud, Cryptocurrency, Infrastructure, and Product.


  Hefes'' developer surface includes pricing and 11 more developer resources.'
plans:
- name: Hefes Plans Pricing
  plan_count: 2
  slug: hefes-net-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hefes-net/hefes-net-2026-12-08T214154.png
security:
- kind: domain-security
  name: Hefes Domain Security
  slug: hefes-net-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: hefes-net
tags:
- Software Engineering
- Managed Cloud
- Cryptocurrency
- Infrastructure
- Product
website: https://hefes.net/
---
