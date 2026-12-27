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
  href: https://artifacts.apis.io/baozhunniu/hosts/baozhunniu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baozhunniu-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://facade.bznins.com/user/register?service=https://www.bznins.com/index
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bznpgi.bznins.com/file/api/out/show?filePath=/data/template/Documents/privacy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://www.bznins.com/news/list
- group: auth
  href: https://artifacts.apis.io/baozhunniu/security/baozhunniu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baozhunniu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bznins.com/
- group: other
  href: https://artifacts.apis.io/baozhunniu/privacy/baozhunniu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baozhunniu-privacy-policy.yml
coverage:
  checked: '2026-09-27'
  detail: No public developer program or API documentation is available on the company's website.
  evidence:
  - status: 200
    url: https://www.bznins.com/
  reason: no-developer-program
  state: none
created: '2026-09-27'
description: Baozhunniu (保准牛) is a Chinese insurance technology platform offering customized insurance solutions for enterprises and individuals. It provides a range of products such as group insurance, study abroad insurance, sports event coverage, and corporate risk management services. The platform integrates with major insurers, offers digital enrollment, claims assistance, and a user‑friendly portal for policy management, aiming to simplify insurance procurement and improve risk mitigation for businesses across various sectors.
layout: provider
modified: '2026-09-27'
name: Baozhunniu
nav: Providers
network: true
overview: 'Baozhunniu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Technology, Platform, China, and B2B.


  Baozhunniu''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 16.6
      score: 3.3
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.27
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baozhunniu/baozhunniu-2026-10-11T101753.png
security:
- kind: domain-security
  name: Baozhunniu Domain Security
  slug: baozhunniu-domain-security
  summary_line: TLSv1.2
slug: baozhunniu
tags:
- Insurance
- Technology
- Platform
- China
- B2B
- Consumer
website: https://www.bznins.com/
---
