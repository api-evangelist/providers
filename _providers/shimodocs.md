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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Shimodocs self‑hosted office suite
  name: Shimodocs API
  slug: shimodocs-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/shimodocs/plans/shimodocs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shimodocs-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://shimodocs.com/security
- group: agent
  href: https://artifacts.apis.io/shimodocs/llms/shimodocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shimodocs-llms.txt
- group: other
  href: https://artifacts.apis.io/shimodocs/hosts/shimodocs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shimodocs-hosts.yml
- group: other
  href: https://artifacts.apis.io/shimodocs/vendors/shimodocs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shimodocs-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://shimodocs.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/shimodocs/shimodocs/releases/latest
- group: start
  title: ''
  type: GettingStarted
  url: https://shimodocs.com/docs/deployment/getting-started/high-availability-kubernetes
- group: auth
  href: https://artifacts.apis.io/shimodocs/security/shimodocs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shimodocs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shimodocs/security/shimodocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shimodocs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shimodocs.com
- group: docs
  title: ''
  type: Documentation
  url: https://shimodocs.com/docs
- group: company
  title: ''
  type: Blog
  url: https://shimodocs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://shimodocs.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://shimodocs.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shimodocs.com/legal-page/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shimodocs.com/legal-page/terms-conditions
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://shimodocs.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Shimodocs provides a self‑hosted office suite with AI‑enhanced document collaboration, offering real‑time editing of docs, spreadsheets, presentations, forms and tables. Deployed on‑premises or in private clouds, it supports air‑gapped environments, Kubernetes installations, and integrates with existing middleware. The platform targets enterprises seeking secure, customizable productivity tools without reliance on public SaaS.
image: https://shimodocs.com/og-image.png
layout: provider
modified: '2026-12-21'
name: Shimodocs
nav: Providers
network: true
overview: 'Shimodocs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Self-Hosted, Office Suite, Artificial Intelligence, and Collaboration.


  Shimodocs'' developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: Shimodocs Plans Pricing
  plan_count: 2
  slug: shimodocs-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 26.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shimodocs Domain Security
  slug: shimodocs-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Shimodocs Trust Center
  slug: shimodocs-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: shimodocs
tags:
- Company
- Self-Hosted
- Office Suite
- Artificial Intelligence
- Collaboration
website: https://shimodocs.com
---
