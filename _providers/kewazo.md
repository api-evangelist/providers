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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/kewazo/hosts/kewazo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kewazo-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kewazo.com/blog/news-bauma2025
- group: auth
  href: https://artifacts.apis.io/kewazo/security/kewazo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kewazo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kewazo.com
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.kewazo.com/legal_notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kewazo.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kewazo.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/kewazo/terms/kewazo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kewazo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kewazo/privacy/kewazo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kewazo-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kewazo/data-license/kewazo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kewazo-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: KEWAZO's website provides product information but no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.kewazo.com
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Kewazo builds autonomous lifting robots (LiftBot) that combine robotics and artificial intelligence to automate material transport in industrial and construction environments. Their solutions reduce crane time, manual handling, and hazardous hours, delivering faster, safer turnarounds for capital projects, maintenance, and heavy‑industry operations. By offering battery‑powered, remote‑controlled robots, Kewazo helps customers improve productivity, lower costs, and enhance workplace safety.
image: https://framerusercontent.com/images/RBWNCksWxfUID38YObx6ybK5eQ.png?width=455&height=151
layout: provider
modified: '2026-10-29'
name: Kewazo
nav: Providers
network: true
overview: 'Kewazo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Artificial Intelligence, Industrial Automation, Material Handling, and Lift Bot.


  Kewazo''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Kewazo Plans Pricing
  plan_count: 0
  slug: kewazo-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Kewazo Rate Limits
  slug: kewazo-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kewazo/kewazo-2026-11-03T134404.png
security:
- kind: authentication
  name: Kewazo Authentication
  slug: kewazo-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Kewazo Domain Security
  slug: kewazo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kewazo
tags:
- Robotics
- Artificial Intelligence
- Industrial Automation
- Material Handling
- Lift Bot
website: https://kewazo.com
---
