---
access_model:
  confidence: medium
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/docdriven/plans/docdriven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docdriven-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/docdriven/authentication/docdriven-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docdriven-authentication.yml
- group: other
  href: https://artifacts.apis.io/docdriven/hosts/docdriven-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docdriven-hosts.yml
- group: other
  href: https://artifacts.apis.io/docdriven/vendors/docdriven-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docdriven-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.docdriven.com/docs/changes/changelog
- group: auth
  href: https://artifacts.apis.io/docdriven/security/docdriven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docdriven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docdriven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.docdriven.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docdriven.com/pricing
- group: company
  title: ''
  type: About
  url: https://docdriven.com/about
- group: start
  title: ''
  type: SignUp
  url: https://app.docdriven.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.docdriven.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docdriven.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docdriven.com/terms.html
- group: commercial
  href: https://artifacts.apis.io/docdriven/terms/docdriven-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docdriven-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docdriven/privacy/docdriven-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docdriven-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docdriven/eligibility/docdriven-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docdriven-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docdriven/ai-preferences/docdriven-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docdriven-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docdriven/data-license/docdriven-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docdriven-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: Documentation pages are rendered via JavaScript SPA, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.docdriven.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: DocDriven provides a visual API design platform powered by AI, enabling frontend and backend teams to collaboratively create, document, and evolve APIs. The tool offers real‑time collaboration, AI‑assisted code generation, and a unified workspace to keep API specifications, documentation, and implementations in sync, reducing miscommunication and accelerating development cycles.
image: https://docdriven.com/opengraph-image.png?378ab788e4772537
layout: provider
modified: '2026-10-16'
name: DocDriven
nav: Providers
network: true
overview: 'DocDriven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Design, Artificial Intelligence, Collaboration, and Documentation.


  DocDriven''s developer surface includes authentication, changelog, documentation, pricing, signup flow, and 14 more developer resources.'
plans:
- name: DocDriven Plans Pricing
  plan_count: 3
  slug: docdriven-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docdriven/docdriven-2026-11-03T130829.png
security:
- kind: authentication
  name: DocDriven Authentication
  slug: docdriven-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DocDriven Domain Security
  slug: docdriven-domain-security
  summary_line: TLSv1.3 · DMARC
slug: docdriven
tags:
- Company
- API Design
- Artificial Intelligence
- Collaboration
- Documentation
- Platform
website: https://docdriven.com/
---
