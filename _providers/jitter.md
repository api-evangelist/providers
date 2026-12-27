---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Jitter provides a collaborative motion design platform with web‑based tools for creating animations.
  name: Jitter API
  slug: jitter-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/jitter/plans/jitter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jitter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jitter/changelog/jitter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jitter-changelog.yml
- group: auth
  href: https://artifacts.apis.io/jitter/security/jitter-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jitter-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jitter/llms/jitter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jitter-llms.txt
- group: auth
  href: https://artifacts.apis.io/jitter/well-known/jitter-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jitter-help-security.txt
- group: agent
  href: https://artifacts.apis.io/jitter/well-known/jitter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jitter-well-known.yml
- group: other
  href: https://artifacts.apis.io/jitter/hosts/jitter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jitter-hosts.yml
- group: other
  href: https://artifacts.apis.io/jitter/vendors/jitter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jitter-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.jitter.video/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jitter.video/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.jitter.video/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jitter.video/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://jitter.video/pricing/
- group: start
  title: ''
  type: Login
  url: https://jitter.video/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://jitter.video/changelog/
- group: company
  title: ''
  type: Blog
  url: https://blog.jitter.video/
- group: docs
  title: ''
  type: Documentation
  url: https://help.jitter.video/
- group: auth
  href: https://artifacts.apis.io/jitter/security/jitter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jitter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jitter/security/jitter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jitter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jitter.video
coverage:
  checked: '2026-12-17'
  detail: The provider's site returns HTML for typical OpenAPI URLs (e.g., https://jitter.video/openapi.json) with no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://jitter.video/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Jitter is a collaborative motion design tool that lets users create professional animations in minutes, regardless of experience. It offers a fast, simple web‑based platform for motion design, supporting teams to work together in real time with an intuitive interface and powerful features.
image: https://jitter.video/assets/homepage-2026-DXrOP74Y.png
layout: provider
modified: '2026-12-17'
name: Jitter
nav: Providers
network: true
overview: 'Jitter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Motion Graphics, Collaboration, Web App, and Animation Tool.


  Jitter''s developer surface includes changelog, support, pricing, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Jitter Plans Pricing
  plan_count: 2
  slug: jitter-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 27.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jitter Domain Security
  slug: jitter-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Jitter Vulnerability Disclosure
  slug: jitter-vulnerability-disclosure
  summary_line: no policy recorded
slug: jitter
tags:
- Company
- Motion Graphics
- Collaboration
- Web App
- Animation Tool
website: https://jitter.video
---
