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
- group: agent
  href: https://artifacts.apis.io/mybank-cn/well-known/mybank-cn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mybank-cn-well-known.yml
- group: other
  href: https://artifacts.apis.io/mybank-cn/hosts/mybank-cn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mybank-cn-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mybank-cn/security/mybank-cn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybank-cn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mybank.cn
coverage:
  checked: '2026-12-15'
  detail: The main site returns a JavaScript shell with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://mybank.cn
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 浙江网商银行是经中国银监会批准设立的股份制商业银行，纯互联网运营，于2015年6月25日正式开业。 网商银行以服务小微企业、支持实体经济、践行普惠金融为使命，致力于为小微企业和个人创业者提供高效、便捷的金融服务。 该银行通过创新的互联网技术，提供包括支付、贷款、理财等多元化金融产品，推动普惠金融在数字经济时代的发展。
image: https://gw.alipayobjects.com/mdn/rms_017f23/afts/img/A*RYs8RaBNk50AAAAAAAAAAABkARQnAQ
layout: provider
modified: '2026-12-15'
name: Mybank Cn
nav: Providers
network: true
overview: Mybank Cn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Fintech, China, and Digital Banking.
random_paper: 16
score:
  band: minimal
  composite: 1.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 20.4
      score: 3.4
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mybank Cn Domain Security
  slug: mybank-cn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mybank-cn
tags:
- Company
- Banking
- Fintech
- China
- Digital Banking
website: https://mybank.cn
---
