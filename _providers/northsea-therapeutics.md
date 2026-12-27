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
- group: auth
  href: https://artifacts.apis.io/northsea-therapeutics/security/northsea-therapeutics-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/northsea-therapeutics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/northsea-therapeutics/well-known/northsea-therapeutics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/northsea-therapeutics-security.txt
- group: agent
  href: https://artifacts.apis.io/northsea-therapeutics/well-known/northsea-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northsea-therapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/northsea-therapeutics/hosts/northsea-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/northsea-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/northsea-therapeutics/vendors/northsea-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/northsea-therapeutics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://northseatherapeutics.com/en/privacy_statement/
- group: company
  title: ''
  type: Newsroom
  url: https://northseatherapeutics.com/en/news/
- group: auth
  href: https://artifacts.apis.io/northsea-therapeutics/security/northsea-therapeutics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/northsea-therapeutics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/northsea-therapeutics/security/northsea-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northsea-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northseatherapeutics.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://northseatherapeutics.com/mcp
  - status: 200
    url: https://northseatherapeutics.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: NorthSea Therapeutics B.V. is a private, late‑stage clinical biotechnology company developing novel therapies for heterogeneous rare liver diseases. Leveraging its proprietary SEFA platform, the firm creates new classes of drugs targeting cholestatic, inflammatory, and fibrotic pathways. Their pipeline includes oral candidates such as Orziloben, SEFA‑1024, and Icosabutate, currently in clinical stages addressing conditions like intestinal failure‑associated liver disease.
image: https://d147a5vd7kzml6.cloudfront.net/img/northseatherapeutics_com/31/1200x630/resize:fixed/northsea_molecular_structure_dark_1.webp
layout: provider
modified: '2026-12-17'
name: NorthSea Therapeutics
nav: Providers
network: true
overview: NorthSea Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Rare Disease, Clinical Trials, and SEFA Platform.
random_paper: 10
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 12.1
      score: 19.8
      weight: 0.15
    base: 9.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NorthSea Therapeutics Domain Security
  slug: northsea-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NorthSea Therapeutics Vulnerability Disclosure
  slug: northsea-therapeutics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: northsea-therapeutics
tags:
- Company
- Biotechnology
- Rare Disease
- Clinical Trials
- SEFA Platform
website: https://northseatherapeutics.com/
---
