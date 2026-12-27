---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/istraresearch-com/well-known/istraresearch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/istraresearch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/istraresearch-com/vendors/istraresearch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/istraresearch-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/istraresearch-com/hosts/istraresearch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/istraresearch-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://istrallc.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://istrallc.com/news/
- group: company
  title: ''
  type: Website
  url: http://www.istraresearch.com
- group: auth
  href: https://artifacts.apis.io/istraresearch-com/security/istraresearch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/istraresearch-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/istraresearch-com/privacy/istraresearch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/istraresearch-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website does not present any API documentation or machine-readable contract.
  evidence:
  - status: 200
    url: https://istrallc.com
  reason: not-a-software-company
  state: none
created: '2026-10-29'
description: Istra Research is a technology-focused research organization that provides data-driven insights and advanced analytics solutions to businesses and investors. Founded as part of a venture-backed portfolio, the company specializes in market intelligence, predictive modeling, and strategic consulting across multiple sectors, leveraging cutting‑edge AI and machine‑learning techniques to deliver actionable recommendations. The firm maintains a strong commitment to open data standards and collaborates with partners to foster innovation in research methodologies.
image: https://via.placeholder.com/150
layout: provider
modified: '2026-10-29'
name: Istra Research
nav: Providers
network: true
overview: Istra Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Technology, Data, and Analytics.
plans:
- name: Istra Research Plans Pricing
  plan_count: 0
  slug: istraresearch-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Istra Research Rate Limits
  slug: istraresearch-com-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/istraresearch-com/istraresearch-com-2026-11-03T134053.png
security:
- kind: authentication
  name: Istra Research Authentication
  slug: istraresearch-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Istra Research Domain Security
  slug: istraresearch-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: istraresearch-com
tags:
- Company
- Research
- Technology
- Data
- Analytics
website: http://www.istraresearch.com
---
