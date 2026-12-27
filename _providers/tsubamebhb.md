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
  href: https://artifacts.apis.io/tsubamebhb/hosts/tsubamebhb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tsubamebhb-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tsubamebhb/security/tsubamebhb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsubamebhb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tsubame-bhb.co.jp
- group: company
  title: ''
  type: Newsroom
  url: https://tsubame-bhb.co.jp/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tsubame-bhb.co.jp/pp/
- group: operate
  title: ''
  type: Contact
  url: https://tsubame-bhb.co.jp/en/contact-en/
coverage:
  checked: '2026-12-25'
  detail: Tsubame BHB builds on-site distributed ammonia-synthesis plants using an electride catalyst; its corporate site is a WordPress marketing presence (about, business, company, news, contact, PDF download forms) with no developer program, no API reference, no docs host, and no machine-readable contract surface.
  evidence:
  - status: 200
    url: https://tsubame-bhb.co.jp
  - status: 200
    url: https://tsubame-bhb.co.jp/sitemap.xml
  - status: 404
    url: https://tsubame-bhb.co.jp/openapi.json
  - status: 404
    url: https://tsubame-bhb.co.jp/api/
  - status: 404
    url: https://tsubame-bhb.co.jp/developers/
  - status: 404
    url: https://tsubame-bhb.co.jp/docs/
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Tsubame BHB Co., Ltd. is a Japanese venture company spun out of the Institute of Science Tokyo (formerly the Tokyo Institute of Technology) that develops and supplies on-site, distributed ammonia production facilities using its proprietary electride-catalyst technology to synthesize ammonia at low temperatures and low pressures, enabling small-scale plants to be sited wherever water, air, and electricity are available and challenging the century-old centralized, large-scale paradigm of ammonia manufacturing to help realize a carbon-free society.
image: https://tsubame-bhb.co.jp/app/wp-content/uploads/2024/11/ogp-1-scaled.jpg
layout: provider
modified: '2026-12-25'
name: Tsubame BHB
nav: Providers
network: true
overview: Tsubame BHB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ammonia, Chemical Manufacturing, Clean Energy, Catalyst Technology, and Sustainable Technology.
random_paper: 13
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tsubame BHB Domain Security
  slug: tsubamebhb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tsubamebhb
tags:
- Ammonia
- Chemical Manufacturing
- Clean Energy
- Catalyst Technology
- Sustainable Technology
- Hydrogen Economy
- Deep Tech
- Japan
website: https://tsubame-bhb.co.jp
---
