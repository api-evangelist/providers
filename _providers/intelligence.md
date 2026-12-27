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
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://intelligence.ai/security
- group: design
  href: https://artifacts.apis.io/intelligence/conformance/intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intelligence-conformance.yml
- group: other
  href: https://artifacts.apis.io/intelligence/hosts/intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/intelligence/vendors/intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intelligence-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intelligence.ai/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://intelligence.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intelligence.ai/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://intelligence.ai/developers/apply
- group: operate
  title: ''
  type: ChangeLog
  url: https://intelligence.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://intelligence.ai/blog
- group: auth
  href: https://artifacts.apis.io/intelligence/security/intelligence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intelligence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intelligence/security/intelligence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intelligence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intelligence/security/intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intelligence.ai/
created: '2026-12-17'
description: Intelligence is an AI‑powered platform that enables creators to build, share, and monetize a wide range of digital assets, from code and 3D models to videos and text‑to‑speech. The service offers a leaderboard of community‑generated AI models, a marketplace for assets, and tools for rapid prototyping across web, mobile, and game development. Founded in 2024, Intelligence focuses on democratizing access to generative AI, providing an integrated suite of APIs for content generation, model comparison, and workflow automation.
image: https://intelligence.ai/api/og
layout: provider
modified: '2026-12-17'
name: Intelligence
nav: Providers
network: true
overview: 'Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Content Generation, Marketplace, and Developer Tools.


  Intelligence''s developer surface includes changelog, engineering blog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 20.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Intelligence Domain Security
  slug: intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Intelligence Vulnerability Disclosure
  slug: intelligence-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Intelligence Trust Center
  slug: intelligence-trust-center
  summary_line: SOC 2, ISO 27001
slug: intelligence
tags:
- Artificial Intelligence
- Platform
- Content Generation
- Marketplace
- Developer Tools
website: https://www.intelligence.ai/
---
