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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ifadiscovery-com/llms/ifadiscovery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifadiscovery-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ifadiscovery-com/hosts/ifadiscovery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifadiscovery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ifadiscovery-com/vendors/ifadiscovery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ifadiscovery-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ifadiscovery-com/security/ifadiscovery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifadiscovery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ifadiscovery.com/
- group: company
  title: ''
  type: Blog
  url: https://ifadiscovery.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ifadiscovery.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ifadiscovery.com/terms
coverage:
  checked: '2026-11-12'
  detail: Front page returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://ifadiscovery.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Ifá Discovery offers personalized Yorùbá spiritual orientation reports, providing individuals with tailored cosmological insights based on traditional Yorùbá teachings. Founded by Pris, a Yorùbá native raised in the UK, the service aims to honor the tradition with integrity, avoiding sensationalism and exploitation. Users answer a series of questions and receive a detailed report within an hour, covering aspects such as personal Ori, Òrìṣà energies, and life guidance.
image: https://www.ifadiscovery.com/logo-cowrie.png
layout: provider
modified: '2026-11-12'
name: Ifá Discovery
nav: Providers
network: true
overview: 'Ifá Discovery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spirituality, Personalization, Yoruba, and Reports.


  Ifá Discovery''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifadiscovery-com/ifadiscovery-com-2026-12-08T215903.png
security:
- kind: domain-security
  name: Ifá Discovery Domain Security
  slug: ifadiscovery-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ifadiscovery-com
tags:
- Company
- Spirituality
- Personalization
- Yoruba
- Reports
website: https://ifadiscovery.com/
---
