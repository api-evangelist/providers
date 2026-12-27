---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ichi/plans/ichi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ichi-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ichiplan.com/security
- group: other
  href: https://artifacts.apis.io/ichi/hosts/ichi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ichi-hosts.yml
- group: other
  href: https://artifacts.apis.io/ichi/vendors/ichi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ichi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ichiplan.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ichiplan.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ichiplan.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ichiplan.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ichiplan.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.ichiplan.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ichiplan.com/
- group: auth
  href: https://artifacts.apis.io/ichi/security/ichi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ichi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ichi/security/ichi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ichi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ichiplan.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.ichiplan.com/mcp
  - status: 403
    url: https://status.ichiplan.com/mcp
  - status: 200
    url: https://www.ichiplan.com
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Ichi is the AI workforce for construction, providing an agentic platform that enables jurisdictions, consultants, and design teams to run plan review, permit intake, QA/QC, and code compliance. Leveraging licensed building codes, Ichi automates document processing, improves accuracy, and accelerates project timelines across the construction industry.
image: https://www.ichiplan.com/og/index.png
layout: provider
modified: '2026-12-17'
name: Ichi
nav: Providers
network: true
overview: 'Ichi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Construction, Plan Review, and Automation.


  Ichi''s developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Ichi Plans Pricing
  plan_count: 3
  slug: ichi-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 23.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ichi Domain Security
  slug: ichi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ichi Trust Center
  slug: ichi-trust-center
  summary_line: SOC 2, ISO 27001
slug: ichi
tags:
- Company
- Artificial Intelligence
- Construction
- Plan Review
- Automation
website: https://www.ichiplan.com
---
