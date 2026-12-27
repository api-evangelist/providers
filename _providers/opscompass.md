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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpsCompass provides cloud security SaaS with a public API (documentation available) but no machine‑readable contract was found.
  name: OpsCompass API
  slug: opscompass-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/opscompass/plans/opscompass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opscompass-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opscompass/changelog/opscompass-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opscompass-changelog.yml
- group: agent
  href: https://artifacts.apis.io/opscompass/well-known/opscompass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opscompass-well-known.yml
- group: other
  href: https://artifacts.apis.io/opscompass/hosts/opscompass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opscompass-hosts.yml
- group: other
  href: https://artifacts.apis.io/opscompass/vendors/opscompass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opscompass-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opscompass.com/
- group: other
  title: ''
  type: Leadership
  url: https://opscompass.com/company/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://opscompass.com/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://opscompass.com/resources/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpsCompass
- group: auth
  href: https://artifacts.apis.io/opscompass/security/opscompass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opscompass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opscompass.com/
- group: company
  title: ''
  type: Blog
  url: https://opscompass.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://opscompass.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opscompass.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opscompass.com/privacy-policy/
coverage:
  checked: '2026-12-17'
  detail: API spec endpoint redirects (302) to an authentication page, indicating the contract is behind auth.
  evidence:
  - status: 302
    url: https://api.opscompass.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-17'
description: OpsCompass provides cloud and database asset intelligence, offering real‑time visibility, configuration‑drift detection, license management and compliance monitoring across hybrid and multi‑cloud environments. The platform helps IT teams track changes, reduce costs, and stay audit‑ready with automated discovery and actionable insights.
image: https://opscompass.com/wp-content/uploads/opscompass-wordpress-featured-image-2025.jpg
layout: provider
modified: '2026-12-17'
name: OpsCompass
nav: Providers
network: true
overview: 'OpsCompass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, Cloud Security, Database Security, Compliance, and Configuration Drift.


  OpsCompass'' developer surface includes changelog, getting-started guide, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: OpsCompass Plans Pricing
  plan_count: 3
  slug: opscompass-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpsCompass Domain Security
  slug: opscompass-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opscompass
tags:
- Asset Management
- Cloud Security
- Database Security
- Compliance
- Configuration Drift
- Multi‑Cloud Visibility
- License Management
website: https://opscompass.com/
---
