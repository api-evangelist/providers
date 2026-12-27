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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/welocalize/well-known/welocalize-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/welocalize-status-security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://trust.welocalize.com/
- group: agent
  href: https://artifacts.apis.io/welocalize/well-known/welocalize-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/welocalize-well-known.yml
- group: other
  href: https://artifacts.apis.io/welocalize/hosts/welocalize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/welocalize-hosts.yml
- group: other
  href: https://artifacts.apis.io/welocalize/vendors/welocalize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/welocalize-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.welocalize.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.welocalize.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/welocalize/security/welocalize-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/welocalize-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/welocalize/security/welocalize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welocalize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welocalize.com/
coverage:
  checked: '2026-10-27'
  detail: No public developer documentation or API reference pages were found for Opal by Welocalize.
  evidence:
  - status: 200
    url: https://www.welocalize.com/wp-signup.php?new=welocalize.com
  reason: no-developer-program
  state: none
created: '2026-10-27'
description: Opal by Welocalize provides AI‑enhanced language services and the Opal platform, a cloud‑based solution for translation, localization, and content adaptation. The company leverages machine learning to accelerate multilingual content delivery for enterprises, offering APIs for translation, terminology management, and workflow automation. Welocalize serves global brands across technology, finance, and life‑sciences sectors, emphasizing data security and compliance.
image: https://www.welocalize.com/wp-content/uploads/2026/04/Welocalize-WeloGlobalPrimary-Full-Color-Dark.png
layout: provider
modified: '2026-10-27'
name: Opal by Welocalize
nav: Providers
network: true
overview: Opal by Welocalize is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Localization, Artificial Intelligence, Translation, and Enterprise.
random_paper: 31
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 8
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
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/welocalize/welocalize-2026-11-03T150123.png
security:
- kind: domain-security
  name: Opal by Welocalize Domain Security
  slug: welocalize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opal by Welocalize Trust Center
  slug: welocalize-trust-center
  summary_line: ISO 27001, GDPR
slug: welocalize
tags:
- Company
- Localization
- Artificial Intelligence
- Translation
- Enterprise
website: https://welocalize.com/
---
