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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/luxembourg-institute-of-science-technology-list/hosts/luxembourg-institute-of-science-technology-list-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luxembourg-institute-of-science-technology-list-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.list.lu/media-events/news
- group: auth
  href: https://artifacts.apis.io/luxembourg-institute-of-science-technology-list/security/luxembourg-institute-of-science-technology-list-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luxembourg-institute-of-science-technology-list-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.list.lu/
- group: operate
  title: ''
  type: Contact
  url: https://www.list.lu/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.list.lu/privacy-notice
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.list.lu/legal-notice
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.list.lu/vulnerability-and-disclosure
- group: other
  href: https://artifacts.apis.io/luxembourg-institute-of-science-technology-list/privacy/luxembourg-institute-of-science-technology-list-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luxembourg-institute-of-science-technology-list-privacy-policy.yml
coverage:
  checked: '2026-10-23'
  detail: The Luxembourg Institute of Science & Technology provides research services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.list.lu/
  reason: not-a-software-company
  state: none
created: '2026-10-23'
description: The Luxembourg Institute of Science & Technology (LIST) is a public research institute based in Luxembourg, focusing on interdisciplinary scientific research and innovation across domains such as digital transformation, health, environment, and advanced manufacturing. LIST collaborates with industry, academia, and governmental bodies to develop cutting‑edge technologies, provide expertise, and foster knowledge transfer, aiming to boost Luxembourg’s competitiveness and sustainable development.
layout: provider
modified: '2026-10-23'
name: Luxembourg Institute of Science & Technology (LIST)
nav: Providers
network: true
overview: Luxembourg Institute of Science & Technology (LIST) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Innovation, Technology, and Luxembourg.
random_paper: 35
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 8.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luxembourg-institute-of-science-technology-list/luxembourg-institute-of-science-technology-list-2026-11-03T135145.png
security:
- kind: domain-security
  name: Luxembourg Institute of Science & Technology (LIST) Domain Security
  slug: luxembourg-institute-of-science-technology-list-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luxembourg-institute-of-science-technology-list
tags:
- Company
- Research
- Innovation
- Technology
- Luxembourg
website: https://www.list.lu/
---
