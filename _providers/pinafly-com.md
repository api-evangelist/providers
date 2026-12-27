---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for the Pinafly review platform.
  name: Pinafly API
  slug: pinafly-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/pinafly-com/mcp/pinafly-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/pinafly-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/pinafly-com/plans/pinafly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinafly-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pinafly-com/well-known/pinafly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinafly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinafly-com/hosts/pinafly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinafly-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pinafly-com/security/pinafly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinafly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinafly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pinafly.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pinafly.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://pinafly.com/docs/agents/connect-your-agent
- group: operate
  title: ''
  type: Support
  url: https://pinafly.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pinafly.com/pricing
- group: other
  title: ''
  type: SignIn
  url: https://pinafly.com/session/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinafly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinafly.com/privacy
- group: commercial
  href: https://artifacts.apis.io/pinafly-com/terms/pinafly-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pinafly-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pinafly-com/privacy/pinafly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinafly-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pinafly-com/eligibility/pinafly-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pinafly-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pinafly-com/ai-preferences/pinafly-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pinafly-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pinafly-com/data-license/pinafly-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pinafly-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation is delivered as a JavaScript‑rendered single‑page app, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://pinafly.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Pinafly provides a platform for website and web app reviews, enabling teams to gather consolidated feedback on real pages. Users can give precise, AI‑assisted feedback to improve products. The service is free to start and does not require an account for reviewers, focusing on collaborative evaluation and AI‑driven insights for developers and product teams.
image: https://pinafly.com/og.png
layout: provider
modified: '2026-10-30'
name: pinafly-com
nav: Providers
network: true
overview: 'pinafly-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Review, Artificial Intelligence, Collaboration, Feedback, and Web App.


  pinafly-com''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 14 more developer resources.'
plans:
- name: pinafly-com Plans Pricing
  plan_count: 3
  slug: pinafly-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: pinafly-com Rate Limits
  slug: pinafly-com-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pinafly-com/pinafly-com-2026-11-03T141218.png
security:
- kind: authentication
  name: pinafly-com Authentication
  slug: pinafly-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: pinafly-com Domain Security
  slug: pinafly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinafly-com
tags:
- Review
- Artificial Intelligence
- Collaboration
- Feedback
- Web App
website: https://pinafly.com/
---
