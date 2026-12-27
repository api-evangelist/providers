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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.vesaliustx.com/security-policy
- group: auth
  href: https://artifacts.apis.io/vesalius-therapeutics/well-known/vesalius-therapeutics-vesaliustx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vesalius-therapeutics-vesaliustx-security.txt
- group: auth
  href: https://artifacts.apis.io/vesalius-therapeutics/well-known/vesalius-therapeutics-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vesalius-therapeutics-www-security.txt
- group: auth
  href: https://artifacts.apis.io/vesalius-therapeutics/well-known/vesalius-therapeutics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vesalius-therapeutics-security.txt
- group: agent
  href: https://artifacts.apis.io/vesalius-therapeutics/well-known/vesalius-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vesalius-therapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/vesalius-therapeutics/hosts/vesalius-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vesalius-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/vesalius-therapeutics/vendors/vesalius-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vesalius-therapeutics-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.vesaliustx.com/people-group/leadership
- group: auth
  href: https://artifacts.apis.io/vesalius-therapeutics/security/vesalius-therapeutics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vesalius-therapeutics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vesalius-therapeutics/security/vesalius-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesalius-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vesaliustx.com
coverage:
  checked: '2026-12-25'
  detail: Vesalius Therapeutics provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.vesaliustx.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vesalius Therapeutics, based in Texas, is a biotechnology company focused on developing innovative gene‑editing and AI‑driven therapies to treat a broad range of genetic diseases. Leveraging advanced genomics, machine learning, and a proprietary platform, Vesalius aims to address the underlying causes of illness, targeting conditions that affect the majority of the population. The company collaborates with academic and industry partners to accelerate discovery and bring transformative treatments to patients.
image: https://vesalius-tx.transforms.svdcdn.com/production/Logo-Vesalius-Therapeutics@2x.png?w=1200&h=630&q=82&auto=format%2Cavif&fit=crop&dm=1779341669&s=f4546d43c49ea5a808b95319015a0dab
layout: provider
modified: '2026-12-24'
name: Vesalius Therapeutics
nav: Providers
network: true
overview: Vesalius Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Therapeutics, Biotechnology, Artificial Intelligence, Genomics, and Healthcare.
random_paper: 18
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vesalius Therapeutics Domain Security
  slug: vesalius-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Vesalius Therapeutics Vulnerability Disclosure
  slug: vesalius-therapeutics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vesalius-therapeutics
tags:
- Therapeutics
- Biotechnology
- Artificial Intelligence
- Genomics
- Healthcare
website: https://vesaliustx.com
---
