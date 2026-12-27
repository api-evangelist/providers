---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
api_count: 1
apis:
- description: Agently provides an AI Work OS API documented at https://agently.dev/docs/mcp-authentication
  name: Agently API
  slug: agently-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/agently-dev/plans/agently-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agently-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/agently-dev/authentication/agently-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agently-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agently-dev/llms/agently-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agently-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/agently-dev/well-known/agently-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agently-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agently-dev/hosts/agently-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agently-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agently-dev/vendors/agently-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agently-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agently.dev/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://agently.dev/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agently.dev/privacy-policy
- group: auth
  href: https://artifacts.apis.io/agently-dev/security/agently-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agently-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agently.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://agently.dev/docs/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://agently.dev/docs/brain
- group: commercial
  title: ''
  type: Pricing
  url: https://agently.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://agently.dev/blog
- group: operate
  title: ''
  type: Changelog
  url: https://agently.dev/changelog
- group: commercial
  href: https://artifacts.apis.io/agently-dev/terms/agently-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agently-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agently-dev/privacy/agently-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agently-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agently-dev/eligibility/agently-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agently-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agently-dev/ai-preferences/agently-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agently-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agently-dev/data-license/agently-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agently-dev-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI or other contract, and no spec could be discovered despite probing known locations.
  evidence:
  - status: 404
    url: https://agently.dev/openapi.json
  - status: 404
    url: https://api.agently.dev/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Agently is an AI Work OS that acts as a chief of staff for companies, learning from connected tools to automate tasks like drafting replies, chasing invoices, and managing deals. It offers a free tier and a Pro plan at $99/month with credits, storage, and team members, ensuring data is encrypted in transit and at rest, never used to train models.
image: https://agently.dev/assets/og.png
layout: provider
modified: '2026-11-01'
name: Agently
nav: Providers
network: true
overview: 'Agently is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Productivity, Software-as-a-Service, and Chief-of-Staff.


  Agently''s developer surface includes authentication, support, documentation, getting-started guide, pricing, engineering blog, changelog, and 14 more developer resources.'
plans:
- name: Agently Plans Pricing
  plan_count: 2
  slug: agently-dev-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 26.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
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
screenshot: https://apis.io/screenshots/agently-dev/agently-dev-2026-12-08T091738.png
security:
- kind: authentication
  name: Agently Authentication
  slug: agently-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agently Domain Security
  slug: agently-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agently-dev
tags:
- Artificial Intelligence
- Automation
- Productivity
- Software-as-a-Service
- Chief-of-Staff
website: https://agently.dev/
---
