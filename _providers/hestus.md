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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/hestus/integrations/hestus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hestus-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/hestus/changelog/hestus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hestus-changelog.yml
- group: other
  href: https://artifacts.apis.io/hestus/hosts/hestus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hestus-hosts.yml
- group: other
  href: https://artifacts.apis.io/hestus/vendors/hestus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hestus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hestus/security/hestus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hestus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hestus.co/
- group: company
  title: ''
  type: Blog
  url: https://www.hestus.co/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hestus.co/releasenotes
- group: other
  title: ''
  type: Download
  url: https://www.hestus.co/download
- group: operate
  title: ''
  type: Support
  url: https://www.hestus.co/contact
- group: other
  title: ''
  type: Leadership
  url: https://www.hestus.co/team
- group: company
  title: ''
  type: Newsroom
  url: https://www.hestus.co/media
- group: company
  title: ''
  type: Careers
  url: https://www.hestus.co/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hestus.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hestus.co/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hestus-inc
created: '2026-12-16'
description: 'Hestus (Hestus, Inc.) builds "Autocomplete for CAD": an AI copilot that runs inside Autodesk Fusion and SolidWorks, understands a designer''s intent while they sketch, and finishes constraints, dimensions and cleanup one keystroke at a time. It ships as a downloadable desktop add-in for Mac and Windows that is free to try. Backed by Insight Partners. No public developer API, API documentation or machine-readable contract is published on hestus.co.'
image: https://www.hestus.co/assets/shared/og-card.png
layout: provider
modified: '2026-12-16'
name: Hestus
nav: Providers
network: true
overview: 'Hestus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, CAD, Engineering, and Design Tools.


  Hestus'' developer surface includes changelog, engineering blog, support, and 13 more developer resources.'
plans:
- name: Hestus Plans Pricing
  plan_count: 0
  slug: hestus-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Hestus Rate Limits
  slug: hestus-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hestus Domain Security
  slug: hestus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hestus
tags:
- Company
- Artificial Intelligence
- CAD
- Engineering
- Design Tools
- Copilot
website: https://www.hestus.co/
---
