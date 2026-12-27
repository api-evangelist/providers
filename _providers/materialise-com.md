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
  href: https://artifacts.apis.io/materialise-com/llms/materialise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/materialise-com-llms.txt
- group: other
  href: https://artifacts.apis.io/materialise-com/hosts/materialise-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/materialise-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/materialise-com/vendors/materialise-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/materialise-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.materialise.com/en/about/trust
- group: start
  title: ''
  type: SignUp
  url: https://www.materialise.com/en/events/hip-forum/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.materialise.com/en/news/press-releases/pricing-public-offering-of-30-million-american-depositary-shares
- group: company
  title: ''
  type: Newsroom
  url: https://www.materialise.com/en/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.materialise.com/en/events/eacmfs/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://help.materialise.com/ko_KR/87527-getting-started-kr/materialise-software
- group: docs
  title: ''
  type: Documentation
  url: https://help.materialise.com/
- group: auth
  href: https://artifacts.apis.io/materialise-com/security/materialise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/materialise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.materialise.com/en/industrial/software/identify3d
coverage:
  checked: '2026-10-24'
  detail: No machine‑readable API specification found on the provider’s documentation site.
  evidence:
  - status: 200
    url: https://www.materialise.com/en/industrial/software
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Identify3D, part of Materialise, offers a secure digital manufacturing asset control platform that enables companies to manage and protect their 3D printing workflows, data, and intellectual property across distributed manufacturing networks. The solution provides encryption, access control, and traceability to ensure secure collaboration and compliance in the medical device and industrial sectors.
image: https://assets-eu-01.kc-usercontent.com:443/8ff24b0e-57a3-0157-62d1-fa4ac9734eb5/38ac5120-655c-4bb1-826d-64fe39a12cbd/og-materialise-software-encryption-identify-3d.jpg
layout: provider
modified: '2026-10-24'
name: Identify3D
nav: Providers
network: true
overview: 'Identify3D is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Digital Manufacturing, Asset Control, and Medical Devices.


  Identify3D''s developer surface includes signup flow, pricing, changelog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 16.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/materialise-com/materialise-com-2026-11-03T135352.png
security:
- kind: domain-security
  name: Identify3D Domain Security
  slug: materialise-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: materialise-com
tags:
- Company
- 3D Printing
- Digital Manufacturing
- Asset Control
- Medical Devices
website: https://www.materialise.com/en/industrial/software/identify3d
---
