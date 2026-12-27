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
- description: Public API suite for Plentific offering client and contractor endpoints as documented on the developer portal.
  name: Plentific API
  slug: plentific-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.plentific.com/security/
- group: auth
  href: https://artifacts.apis.io/plentific/well-known/plentific-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plentific-help-security.txt
- group: auth
  href: https://artifacts.apis.io/plentific/well-known/plentific-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plentific-app-security.txt
- group: agent
  href: https://artifacts.apis.io/plentific/well-known/plentific-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plentific-well-known.yml
- group: other
  href: https://artifacts.apis.io/plentific/hosts/plentific-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plentific-hosts.yml
- group: other
  href: https://artifacts.apis.io/plentific/vendors/plentific-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plentific-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plentific.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.plentific.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plentific.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.plentific.com/resource-center/webinars/on-demand/damp-and-mould/register/
- group: auth
  title: ''
  type: Security
  url: https://www.plentific.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plentific.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.plentific.com/resource-center/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.plentific.com/resource-center/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.plentific.com/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://dev.plentific.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plentific
- group: auth
  href: https://artifacts.apis.io/plentific/security/plentific-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plentific-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plentific/security/plentific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plentific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plentific.com/
created: '2026-12-19'
description: Plentific Ltd is a property technology platform that provides end‑to‑end solutions for property owners, managers and contractors. Their SaaS suite automates work order management, contractor coordination, resident engagement, compliance, and analytics, enabling streamlined operations across the housing sector. The company offers a public API for integration with third‑party services and supports developers through comprehensive documentation and sandbox environments.
image: https://a.storyblok.com/f/233758/2400x1260/875d013f8d/og.jpg
layout: provider
modified: '2026-12-19'
name: Plentific
nav: Providers
network: true
overview: 'Plentific is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Tech, Software-as-a-Service, Real Estate, and Automation.


  Plentific''s developer surface includes support, signup flow, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 23.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plentific Domain Security
  slug: plentific-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Plentific Trust Center
  slug: plentific-trust-center
  summary_line: ISO 27001, GDPR
slug: plentific
tags:
- Property Tech
- Software-as-a-Service
- Real Estate
- Automation
website: https://www.plentific.com/
---
