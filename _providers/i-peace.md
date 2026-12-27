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
  href: https://artifacts.apis.io/i-peace/hosts/i-peace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/i-peace-hosts.yml
- group: other
  href: https://artifacts.apis.io/i-peace/vendors/i-peace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/i-peace-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ipeace.com/news/
- group: auth
  href: https://artifacts.apis.io/i-peace/security/i-peace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/i-peace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipeace.com/
- group: company
  title: ''
  type: About
  url: https://ipeace.com/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipeace.com/privacy-2/
- group: operate
  title: ''
  type: Contact
  url: https://ipeace.com/contact/
coverage:
  checked: '2026-12-04'
  detail: The provider website presents only HTML pages without any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://ipeace.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: I Peace, Inc. (アイ・ピース株式会社) is a Japanese biotechnology company focused on induced pluripotent stem cell (iPSC) technologies. It provides research‑grade iPSC products, GMP‑grade cell therapies, and regenerative‑medicine services for institutions, researchers, and individuals. The company aims to protect lifelong health through advanced cell‑based solutions and collaborates internationally to advance regenerative medicine.
image: https://ipeace.com/wp-content/uploads/elementor/thumbs/IPE_textlogo@2x-pfk14o0ltw54rblourb3nuzgehyzkzcf1cv3dhapye.png
layout: provider
modified: '2026-12-04'
name: I Peace
nav: Providers
network: true
overview: I Peace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Stem Cells, Regenerative Medicine, and Japan.
random_paper: 20
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 9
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/i-peace/i-peace-2026-12-08T215718.png
security:
- kind: domain-security
  name: I Peace Domain Security
  slug: i-peace-domain-security
  summary_line: TLSv1.3
slug: i-peace
tags:
- Company
- Biotechnology
- Stem Cells
- Regenerative Medicine
- Japan
website: https://ipeace.com/
---
