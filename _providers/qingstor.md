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
  href: https://artifacts.apis.io/qingstor/hosts/qingstor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qingstor-hosts.yml
- group: build
  href: https://artifacts.apis.io/qingstor/packages/qingstor-packages.yml
  title: ''
  type: Packages
  url: packages/qingstor-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qingcloud.com/
- group: start
  title: ''
  type: SignUp
  url: https://console.qingcloud.com/signup?redirect_uri=https%3A%2F%2Fwww.qingcloud.com
- group: auth
  title: ''
  type: Security
  url: https://docsv4.qingcloud.com/user_guide/security/waf/
- group: build
  title: ''
  type: SDKs
  url: https://docsv4.qingcloud.com/user_guide/development_docs/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://qingcloud.com/pricing-regulation
- group: company
  title: ''
  type: Newsroom
  url: https://www.qingcloud.com/press
- group: auth
  href: https://artifacts.apis.io/qingstor/security/qingstor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qingstor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qingcloud.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://qingcloud.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: QingStor, operating under the QingCloud brand, provides enterprise‑grade cloud computing, AI infrastructure, and storage solutions. It offers public, private, and hybrid cloud services, including elastic compute, bare‑metal, GPU instances, container platforms, and a suite of data services such as databases, object storage, and big‑data analytics. The company serves a wide range of industries with AI‑driven solutions and supports developers through extensive documentation and APIs.
layout: provider
modified: '2026-10-28'
name: QingStor
nav: Providers
network: true
overview: 'QingStor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Infrastructure, Artificial Intelligence, Storage, and Enterprise.


  QingStor''s developer surface includes signup flow, pricing, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qingstor/qingstor-2026-11-03T141756.png
security:
- kind: domain-security
  name: QingStor Domain Security
  slug: qingstor-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: qingstor
tags:
- Cloud
- Infrastructure
- Artificial Intelligence
- Storage
- Enterprise
website: https://qingcloud.com/
---
