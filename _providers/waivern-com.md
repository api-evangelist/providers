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
api_count: 1
apis:
- description: Provides compliance automation and advisory services via the Waivern platform. Documentation is available at the developer portal.
  name: Waivern Compliance API
  slug: waivern-compliance-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waivern.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/waivern-com/plans/waivern-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waivern-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/waivern-com/conformance/waivern-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waivern-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/waivern-com/hosts/waivern-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waivern-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/waivern-com/vendors/waivern-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waivern-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.waivern.com/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/waivern-com/security/waivern-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waivern-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waivern.com/
- group: company
  title: ''
  type: Blog
  url: https://www.waivern.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.waivern.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waivern.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.waivern.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.waivern.com/
- group: operate
  title: ''
  type: Support
  url: https://www.waivern.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waivern-compliance
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are rendered via JavaScript and contain no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.waivern.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Waivern provides compliance automation and advisory services for startups and scale‑ups, offering AI‑powered risk analysis, automated evidence gathering, and expert review across GDPR, EU AI Act, ISO 27001 and other regulations. Their platform connects read‑only to codebases, cloud infrastructure and policy documents, delivering continuous monitoring, documentation generation and audit‑ready evidence without the need for extensive spreadsheets or manual questionnaires.
layout: provider
modified: '2026-11-28'
name: Waivern
nav: Providers
network: true
overview: 'Waivern is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, Automation, Startups, GDPR, and Artificial Intelligence.


  Waivern''s developer surface includes engineering blog, pricing, documentation, support, and 11 more developer resources.'
plans:
- name: Waivern Plans Pricing
  plan_count: 4
  slug: waivern-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 25.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Waivern Domain Security
  slug: waivern-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waivern-com
tags:
- Compliance
- Automation
- Startups
- GDPR
- Artificial Intelligence
website: https://waivern.com/
---
