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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mtgtechnical-com/llms/mtgtechnical-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mtgtechnical-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mtgtechnical-com/well-known/mtgtechnical-com-evidence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mtgtechnical-com-evidence-security.txt
- group: agent
  href: https://artifacts.apis.io/mtgtechnical-com/well-known/mtgtechnical-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mtgtechnical-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mtgtechnical-com/hosts/mtgtechnical-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mtgtechnical-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mtgtechnical-com/vendors/mtgtechnical-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mtgtechnical-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mtgtechnical.com/privacy
- group: auth
  href: https://artifacts.apis.io/mtgtechnical-com/security/mtgtechnical-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtgtechnical-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mtgtechnical.com/
coverage:
  checked: '2026-11-18'
  detail: The provider's website offers no developer documentation or public API specifications.
  evidence:
  - status: 200
    url: https://mtgtechnical.com/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MTG Technical Consulting Ltd is a UK‑based software consultancy offering web and mobile application development with AI integration. They design, build and maintain custom solutions, provide AI features such as document reading and review, and support clients internationally across sectors like education, retail and health. The company is registered in England and Wales (company number 17342687) and operates from London.
image: https://mtgtechnical.com/og-image.png
layout: provider
modified: '2026-11-18'
name: MTG Technical Consulting Ltd
nav: Providers
network: true
overview: MTG Technical Consulting Ltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Consulting, Artificial Intelligence, Web Development, and Mobile Development.
random_paper: 31
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 8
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
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MTG Technical Consulting Ltd Domain Security
  slug: mtgtechnical-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mtgtechnical-com
tags:
- Software
- Consulting
- Artificial Intelligence
- Web Development
- Mobile Development
website: https://mtgtechnical.com/
---
