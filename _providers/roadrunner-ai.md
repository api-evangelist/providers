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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/roadrunner-ai/well-known/roadrunner-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roadrunner-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/roadrunner-ai/hosts/roadrunner-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roadrunner-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/roadrunner-ai/vendors/roadrunner-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roadrunner-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roadrunner.ai/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roadrunner.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roadrunner.ai/legal/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://roadrunner.ai/team
- group: docs
  title: ''
  type: Documentation
  url: https://docs.roadrunner.ai/
- group: auth
  href: https://artifacts.apis.io/roadrunner-ai/security/roadrunner-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roadrunner-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roadrunner.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roadrunner.ai/product
- group: company
  title: ''
  type: Blog
  url: https://roadrunner.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://roadrunner.ai/contact
- group: commercial
  title: ''
  type: Legal
  url: https://roadrunner.ai/legal
- group: start
  title: ''
  type: GettingStarted
  url: https://roadrunner.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://roadrunner.ai/product
- group: commercial
  href: https://artifacts.apis.io/roadrunner-ai/terms/roadrunner-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roadrunner-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roadrunner-ai/privacy/roadrunner-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roadrunner-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roadrunner-ai/eligibility/roadrunner-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roadrunner-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/roadrunner-ai/data-license/roadrunner-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roadrunner-ai-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Docs require login at https://docs.roadrunner.ai/login, blocking access to API specifications.
  evidence:
  - status: 200
    url: https://docs.roadrunner.ai/login
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Roadrunner provides an AI-native CPQ platform that enables users to create, configure, and approve quotes using natural language prompts. The solution automates pricing rules, licensing models, and approval workflows, integrating with existing tech stacks and CRMs. Backed by Founders Fund and Kleiner Perkins, Roadrunner aims to simplify complex quoting processes for sales, finance, and RevOps teams.
image: https://roadrunner.ai/site/photos/og-image.jpg
layout: provider
modified: '2026-10-29'
name: Roadrunner
nav: Providers
network: true
overview: 'Roadrunner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, CPQ, Software-as-a-Service, and Quoting.


  Roadrunner''s developer surface includes documentation, engineering blog, support, legal docs, getting-started guide, pricing, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/roadrunner-ai/roadrunner-ai-2026-11-03T142341.png
security:
- kind: domain-security
  name: Roadrunner Domain Security
  slug: roadrunner-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roadrunner-ai
tags:
- Company
- Artificial Intelligence
- CPQ
- Software-as-a-Service
- Quoting
website: https://roadrunner.ai/
---
