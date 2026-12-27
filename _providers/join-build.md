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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/join-build/changelog/join-build-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/join-build-changelog.yml
- group: design
  href: https://artifacts.apis.io/join-build/conformance/join-build-conformance.yml
  title: ''
  type: Conformance
  url: conformance/join-build-conformance.yml
- group: agent
  href: https://artifacts.apis.io/join-build/well-known/join-build-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/join-build-well-known.yml
- group: other
  href: https://artifacts.apis.io/join-build/hosts/join-build-hosts.yml
  title: ''
  type: Hosts
  url: hosts/join-build-hosts.yml
- group: other
  href: https://artifacts.apis.io/join-build/vendors/join-build-vendors.yml
  title: ''
  type: Vendors
  url: vendors/join-build-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://join.build/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://join.build/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://join.build/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://join.build/news/
- group: company
  title: ''
  type: Blog
  url: https://join.build/news/category/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://success.join.build/en/knowledge/getting-started-for-owners-milestones
- group: docs
  title: ''
  type: Documentation
  url: https://dev.join.build/
- group: auth
  href: https://artifacts.apis.io/join-build/security/join-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/join-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://join.build/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.join.build/mcp
  - status: 200
    url: https://join.build/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Join provides preconstruction and design phase management software for the construction industry. Founded in 2017, the venture‑backed platform enables general contractors, owners, and design teams to collaborate on project planning, cost analysis, risk management, and schedule coordination through a shared, cloud‑based system of record. It offers modules for stakeholder engagement, validation and programming, design management, preconstruction intelligence, cost analysis, transition to operations, and procurement, helping firms streamline decision‑making and improve project outcomes at scale.
image: https://join.build/wp-content/uploads/2026/03/Homepage_Header-Image_Outlines2.svg
layout: provider
modified: '2026-12-17'
name: Join
nav: Providers
network: true
overview: 'Join is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Preconstruction Software, Design Management, Cost Analysis, Stakeholder Engagement, and Project Visibility.


  Join''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Join Domain Security
  slug: join-build-domain-security
  summary_line: TLSv1.3 · DMARC
slug: join-build
tags:
- Preconstruction Software
- Design Management
- Cost Analysis
- Stakeholder Engagement
- Project Visibility
website: https://join.build/
---
