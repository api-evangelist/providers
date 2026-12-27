---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The LocalImpact API provides programmatic access to locations, reviews, contacts, and webhooks.
  name: LocalImpact API
  slug: localimpact-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/localimpact/plans/localimpact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localimpact-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localimpact/conventions/localimpact-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localimpact-conventions.yml
- group: auth
  href: https://artifacts.apis.io/localimpact/authentication/localimpact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localimpact-authentication.yml
- group: design
  href: https://artifacts.apis.io/localimpact/conformance/localimpact-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localimpact-conformance.yml
- group: other
  href: https://artifacts.apis.io/localimpact/hosts/localimpact-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localimpact-hosts.yml
- group: other
  href: https://artifacts.apis.io/localimpact/vendors/localimpact-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localimpact-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localimpact.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localimpact.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.localimpact.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://localimpact.com/api#/#getting-started
- group: auth
  href: https://artifacts.apis.io/localimpact/security/localimpact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localimpact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localimpact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://localimpact.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://localimpact.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://localimpact.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://localimpact.com/help
- group: operate
  title: ''
  type: Contact
  url: https://localimpact.com/contact
- group: commercial
  href: https://artifacts.apis.io/localimpact/terms/localimpact-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/localimpact-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/localimpact/privacy/localimpact-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/localimpact-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/localimpact/eligibility/localimpact-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/localimpact-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/localimpact/ai-preferences/localimpact-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/localimpact-ai-preferences.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://localimpact.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: LocalImpact provides review management software for local businesses, agencies, and multi‑location brands. It helps collect more 5‑star reviews, showcase them where customers decide, and build trust without bloated enterprise pricing. Founded by Vitaly, the platform offers review collection, AI‑driven replies, social sharing, and agency workflows, focusing on usability, affordability, and real results.
image: https://localimpact.com/assets/site/images/LocalImpact-dashboard@2x.webp
layout: provider
modified: '2026-11-03'
name: LocalImpact
nav: Providers
network: true
overview: 'LocalImpact is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Review, Software-as-a-Service, Local Business, Reputation, and Software.


  LocalImpact''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: LocalImpact Plans Pricing
  plan_count: 3
  slug: localimpact-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/localimpact/localimpact-2026-12-08T225117.png
security:
- kind: authentication
  name: LocalImpact Authentication
  slug: localimpact-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LocalImpact Domain Security
  slug: localimpact-domain-security
  summary_line: TLSv1.3 · DMARC
slug: localimpact
tags:
- Review
- Software-as-a-Service
- Local Business
- Reputation
- Software
website: https://localimpact.com/
---
