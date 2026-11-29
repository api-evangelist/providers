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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/builditomi-com/vendors/builditomi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/builditomi-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/builditomi-com/plans/builditomi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/builditomi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/builditomi-com/llms/builditomi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builditomi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/builditomi-com/hosts/builditomi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/builditomi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/builditomi-com/packages/builditomi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/builditomi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/builditomi-com/packages/builditomi-com-packages.yml
  title: ''
  type: Packages
  url: packages/builditomi-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.builditomi.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://builditomi.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.builditomi.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.builditomi.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://builditomi.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://api.builditomi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://builditomi.com/news
- group: start
  title: ''
  type: Login
  url: https://auth.builditomi.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://builditomi.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.builditomi.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://api.builditomi.com/quickstart
- group: auth
  href: https://artifacts.apis.io/builditomi-com/security/builditomi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builditomi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.builditomi.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.builditomi.com/docs
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://api.builditomi.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: 'BuildItOmi is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://builditomi.com/og-1200x630.png
layout: provider
modified: '2026-11-21'
name: BuildItOmi
nav: Providers
network: true
overview: 'BuildItOmi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include App Builder, AI Gateway, and Usage Credits.


  BuildItOmi''s developer surface includes support, pricing, changelog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: BuildItOmi Plans Pricing
  plan_count: 19
  slug: builditomi-com-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 29.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 29.0
    catalog_earned_first_party: 12.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 42.9
    discoverability: 39.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BuildItOmi Domain Security
  slug: builditomi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: builditomi-com
tags:
- App Builder
- AI Gateway
- Usage Credits
website: https://api.builditomi.com
---
