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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/issoh-co-jp/well-known/issoh-co-jp-issoh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/issoh-co-jp-issoh-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.issoh.co.jp/security/
- group: auth
  href: https://artifacts.apis.io/issoh-co-jp/well-known/issoh-co-jp-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/issoh-co-jp-www-security.txt
- group: auth
  href: https://artifacts.apis.io/issoh-co-jp/well-known/issoh-co-jp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/issoh-co-jp-security.txt
- group: agent
  href: https://artifacts.apis.io/issoh-co-jp/well-known/issoh-co-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/issoh-co-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/issoh-co-jp/hosts/issoh-co-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/issoh-co-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/issoh-co-jp/vendors/issoh-co-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/issoh-co-jp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/issoh-co-jp/security/issoh-co-jp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/issoh-co-jp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/issoh-co-jp/security/issoh-co-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/issoh-co-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://issoh.co.jp/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.issoh.co.jp/mcp
  - status: 403
    url: https://issoh.co.jp/mcp
  - status: 403
    url: https://issoh.co.jp/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: ISSOH Co., Ltd. (株式会社一創) is a Tokyo‑based system development and AI solutions company offering custom web, enterprise, and AI‑driven applications. Their services span web site creation, ERP/CRM integration (Salesforce, Dynamics 365, SAP, NetSuite), AI development (genAI, RAG, agents, image recognition), cloud infrastructure (AWS, vulnerability scanning, SES), and consulting. They serve major Japanese enterprises such as SoftBank, Rakuten, Hitachi, and Fujitsu, providing end‑to‑end project delivery from requirement definition through operation.
layout: provider
modified: '2026-11-12'
name: ISSOH Co., Ltd.
nav: Providers
network: true
overview: ISSOH Co., Ltd. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include System Development, Enterprise Software, Cloud Services, and Japan.
random_paper: 28
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 6.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.33
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ISSOH Co., Ltd. Domain Security
  slug: issoh-co-jp-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ISSOH Co., Ltd. Vulnerability Disclosure
  slug: issoh-co-jp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: issoh-co-jp
tags:
- System Development
- Enterprise Software
- Cloud Services
- Japan
website: https://issoh.co.jp/
---
