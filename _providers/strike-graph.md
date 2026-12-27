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
- description: API documented on the Strike Graph website, but no machine‑readable contract was found.
  name: Strike Graph API
  slug: strike-graph-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/strike-graph/plans/strike-graph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strike-graph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/strike-graph/changelog/strike-graph-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strike-graph-changelog.yml
- group: agent
  href: https://artifacts.apis.io/strike-graph/llms/strike-graph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strike-graph-llms.txt
- group: other
  href: https://artifacts.apis.io/strike-graph/hosts/strike-graph-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strike-graph-hosts.yml
- group: other
  href: https://artifacts.apis.io/strike-graph/vendors/strike-graph-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/strike-graph-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.strikegraph.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strikegraph.com/terms-of-service-endnov2026
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.strikegraph.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strikegraph.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strikegraph.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.strikegraph.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.strikegraph.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.strikegraph.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.strikegraph.com/articles/1776310-getting-started-with-strike-graph
- group: docs
  title: ''
  type: Documentation
  url: https://help.strikegraph.com/
- group: auth
  href: https://artifacts.apis.io/strike-graph/security/strike-graph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strike-graph-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.strikegraph.com/
created: '2026-12-22'
description: Strike Graph provides an AI‑native compliance management platform that helps enterprises design, implement, and maintain security programs across frameworks such as CMMC, HIPAA, ISO 27001, and SOC 2. Their solution includes automated risk assessments, policy generation, audit evidence collection, and continuous monitoring, enabling organizations to reduce compliance overhead and accelerate certifications.
image: https://www.strikegraph.com/hubfs/Website%20Images/Home/hero-homepage.webp
layout: provider
modified: '2026-12-22'
name: Strike Graph
nav: Providers
network: true
overview: 'Strike Graph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, AI-native, GRC, Security, and Enterprise.


  Strike Graph''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Strike Graph Plans Pricing
  plan_count: 2
  slug: strike-graph-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Strike Graph Domain Security
  slug: strike-graph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: strike-graph
tags:
- Compliance
- AI-native
- GRC
- Security
- Enterprise
- Automation
- Integration
- Certification
website: https://www.strikegraph.com/
---
