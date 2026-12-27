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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/teselagen/plans/teselagen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teselagen-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teselagen/conformance/teselagen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teselagen-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teselagen/llms/teselagen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teselagen-llms.txt
- group: other
  href: https://artifacts.apis.io/teselagen/hosts/teselagen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teselagen-hosts.yml
- group: other
  href: https://artifacts.apis.io/teselagen/vendors/teselagen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teselagen-vendors.yml
- group: build
  href: https://artifacts.apis.io/teselagen/packages/teselagen-packages.yml
  title: ''
  type: SDKs
  url: packages/teselagen-packages.yml
- group: build
  href: https://artifacts.apis.io/teselagen/packages/teselagen-packages.yml
  title: ''
  type: Packages
  url: packages/teselagen-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.teselagen.com
- group: other
  title: ''
  type: Leadership
  url: https://teselagen.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TeselaGen
- group: auth
  href: https://artifacts.apis.io/teselagen/security/teselagen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teselagen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teselagen.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teselagen.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://teselagen.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://teselagen.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://teselagen.com/blog
- group: company
  title: ''
  type: Careers
  url: https://teselagen.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teselagen.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teselagen.com/terms-of-service
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://teselagen.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Teselagen Biotechnology, Inc. provides an AI‑native biology platform that automates the design‑build‑test‑learn cycle for biotech research. Their platform integrates machine‑learning‑driven library design, automated protocol generation, data acquisition, and analytics to accelerate discovery in areas like protein engineering, metabolic engineering, vaccine development, and fermentation. Founded by scientists from Stanford, Harvard, and UC, Teselagen serves enterprise labs with secure, compliant cloud services and offers a free Community Edition.
image: https://teselagen.com/og/home.png?v=3
layout: provider
modified: '2026-12-23'
name: Teselagen
nav: Providers
network: true
overview: 'Teselagen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Artificial Intelligence, Platform, Lab Automation, and Bioinformatics.


  Teselagen''s developer surface includes support, documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Teselagen Plans Pricing
  plan_count: 3
  slug: teselagen-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 25.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teselagen Domain Security
  slug: teselagen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teselagen
tags:
- Biotechnology
- Artificial Intelligence
- Platform
- Lab Automation
- Bioinformatics
- Company
website: https://teselagen.com
---
