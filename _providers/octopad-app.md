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
- description: Octopad provides a developer API documented at the Discover page, covering workspace management, AI assistant integration, and billing.
  name: Octopad API
  slug: octopad-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/octopad-app/plans/octopad-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octopad-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/octopad-app/hosts/octopad-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octopad-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/octopad-app/vendors/octopad-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octopad-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/octopad-app/security/octopad-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octopad-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octopad.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.octopad.ai/discover
- group: commercial
  title: ''
  type: Pricing
  url: https://www.octopad.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.octopad.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.octopad.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.octopad.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.octopad.ai/support
- group: start
  title: ''
  type: GettingStarted
  url: https://www.octopad.ai/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.octopad.app/signup
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://octopad.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Octopad provides an AI‑powered workspace platform that lets teams create, organize, and share AI‑driven content and workflows. The service includes secure workspace storage, collaboration tools, and integrations, while committing not to use customer data to train external AI models. Operating under UAE law, Octopad emphasizes data ownership, privacy, and compliance, offering flexible billing and a clear cancellation policy.
image: https://octopad.app/og-image.png
layout: provider
modified: '2026-11-19'
name: Octopad
nav: Providers
network: true
overview: 'Octopad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Octopad''s developer surface includes documentation, pricing, engineering blog, support, getting-started guide, signup flow, and 7 more developer resources.'
plans:
- name: Octopad Plans Pricing
  plan_count: 4
  slug: octopad-app-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Octopad Domain Security
  slug: octopad-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: octopad-app
tags:
- Company
website: https://octopad.app/
---
