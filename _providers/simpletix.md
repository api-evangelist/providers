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
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 2.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Helpdesk documentation provides guides for creating accounts, events, and managing settings.
  name: SimpleTix Helpdesk API
  slug: simpletix-helpdesk-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/simpletix/plans/simpletix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpletix-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/simpletix/llms/simpletix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpletix-llms.txt
- group: other
  href: https://artifacts.apis.io/simpletix/a2a/simpletix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/simpletix-a2a.yml
- group: agent
  href: https://artifacts.apis.io/simpletix/well-known/simpletix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simpletix-well-known.yml
- group: other
  href: https://artifacts.apis.io/simpletix/hosts/simpletix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simpletix-hosts.yml
- group: other
  href: https://artifacts.apis.io/simpletix/vendors/simpletix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simpletix-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.simpletix.com/category/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.simpletix.com/docs/getting-started/creating-account
- group: auth
  href: https://artifacts.apis.io/simpletix/security/simpletix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpletix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simpletix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.simpletix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simpletix.com/pricing.php
- group: company
  title: ''
  type: Blog
  url: https://www.simpletix.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.simpletix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simpletix.com/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simpletix.com/Privacy.php
- group: commercial
  href: https://artifacts.apis.io/simpletix/terms/simpletix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simpletix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simpletix/privacy/simpletix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simpletix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simpletix/eligibility/simpletix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simpletix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simpletix/ai-preferences/simpletix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simpletix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simpletix/data-license/simpletix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simpletix-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.simpletix.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.simpletix.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-27'
  detail: Helpdesk site renders documentation via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://help.simpletix.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: SimpleTix provides an online ticketing platform for attractions, farms, festivals, and events. It offers customizable ticket sales, season passes, and integration with payment processors, aiming to reduce fees compared to competitors. The service includes a manager portal, support resources, and pricing plans for various organization sizes.
image: https://www.simpletix.com/assets/images/logo/logo-gradient.webp
layout: provider
modified: '2026-10-27'
name: SimpleTix
nav: Providers
network: true
overview: 'SimpleTix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Software-as-a-Service, and Online Payments.


  SimpleTix''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: SimpleTix Plans Pricing
  plan_count: 4
  slug: simpletix-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 26.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.2
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simpletix/simpletix-2026-11-03T143226.png
security:
- kind: domain-security
  name: SimpleTix Domain Security
  slug: simpletix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simpletix
tags:
- Company
- Ticketing
- Event
- Software-as-a-Service
- Online Payments
website: https://simpletix.com/
---
