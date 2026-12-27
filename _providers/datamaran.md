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
api_count: 1
apis:
- description: Datamaran provides an AI‑powered governance platform with APIs accessible via its developer portal.
  name: Datamaran API
  slug: datamaran-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/datamaran/hosts/datamaran-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datamaran-hosts.yml
- group: other
  href: https://artifacts.apis.io/datamaran/vendors/datamaran-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datamaran-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datamaran.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datamaran.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.datamaran.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.datamaran.com/
- group: auth
  href: https://artifacts.apis.io/datamaran/security/datamaran-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datamaran-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datamaran.com
- group: company
  title: ''
  type: AboutUs
  url: https://datamaran.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://datamaran.com/blog
- group: company
  title: ''
  type: Press
  url: https://datamaran.com/press
- group: company
  title: ''
  type: Careers
  url: https://datamaran.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://datamaran.com/contact-us
coverage:
  checked: '2026-11-30'
  detail: Developer portal pages are JavaScript‑rendered shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://portal.datamaran.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Datamaran provides an AI‑powered governance platform that transforms regulatory, market and stakeholder signals into decision‑ready intelligence. It offers cross‑functional workflows for risk monitoring, compliance, ESG reporting and strategic planning across more than 190 countries. The solution helps enterprises build defensible strategies, stay on top of emerging regulations, and benchmark against peers, delivering actionable insights for sustainability and corporate governance.
image: https://cdn.prod.website-files.com/6a73400a8580dc74f0e0db4b/6a8d8b069c4e0305f22ff1ce_Open%20Graph%20Image.png
layout: provider
modified: '2026-11-30'
name: Datamaran
nav: Providers
network: true
overview: 'Datamaran is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Governance, ESG, and Risk Management.


  Datamaran''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datamaran Domain Security
  slug: datamaran-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datamaran
tags:
- Company
- Artificial Intelligence
- Governance
- ESG
- Risk Management
website: https://datamaran.com
---
