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
- description: BuildJet provides managed performance runners for GitHub Actions. Documentation is at https://buildjet.com/for-github-actions/docs.
  name: BuildJet API
  slug: buildjet-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/buildjet/security/buildjet-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/buildjet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buildjet/well-known/buildjet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buildjet-security.txt
- group: agent
  href: https://artifacts.apis.io/buildjet/well-known/buildjet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buildjet-well-known.yml
- group: other
  href: https://artifacts.apis.io/buildjet/hosts/buildjet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildjet-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildjet/vendors/buildjet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildjet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buildjet.com/for-github-actions/docs/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildjet.com/for-github-actions/docs/about/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildjet
- group: start
  title: ''
  type: GettingStarted
  url: https://buildjet.com/for-github-actions/docs/getting-started/troubleshooting
- group: auth
  href: https://artifacts.apis.io/buildjet/security/buildjet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buildjet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buildjet/security/buildjet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildjet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildjet.com
- group: docs
  title: ''
  type: Documentation
  url: https://buildjet.com/for-github-actions/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://buildjet.com/for-github-actions/docs/about/pricing
- group: company
  title: ''
  type: Blog
  url: https://buildjet.com/for-github-actions/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.buildjet.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/buildjet
created: '2026-12-13'
description: BuildJet provides managed performance runners for GitHub Actions, offering faster and cheaper builds with configurable CPU and RAM options. The service targets developers and organizations seeking to accelerate CI workflows, featuring secure isolated VMs, automatic data wipe after jobs, and audited access. BuildJet is backed by Y Combinator and serves customers worldwide, emphasizing performance, security, and cost efficiency.
layout: provider
modified: '2026-12-13'
name: BuildJet
nav: Providers
network: true
overview: 'BuildJet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  BuildJet''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BuildJet Domain Security
  slug: buildjet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BuildJet Vulnerability Disclosure
  slug: buildjet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: buildjet
tags:
- Company
website: https://buildjet.com
---
