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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for VibeDoctor code‑health platform, referenced from the pricing page.
  name: VibeDoctor API
  slug: vibedoctor-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vibedoctor-io/plans/vibedoctor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibedoctor-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vibedoctor-io/security/vibedoctor-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vibedoctor-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/vibedoctor-io/llms/vibedoctor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibedoctor-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/vibedoctor-io/well-known/vibedoctor-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibedoctor-io-security.txt
- group: agent
  href: https://artifacts.apis.io/vibedoctor-io/well-known/vibedoctor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibedoctor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibedoctor-io/hosts/vibedoctor-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibedoctor-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibedoctor-io/vendors/vibedoctor-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibedoctor-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.vibedoctor.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VibeDoctor-io
- group: auth
  href: https://artifacts.apis.io/vibedoctor-io/security/vibedoctor-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibedoctor-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vibedoctor-io/security/vibedoctor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibedoctor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibedoctor.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://vibedoctor.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibedoctor.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibedoctor.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://vibedoctor.io/blog
created: '2026-11-28'
description: VibeDoctor is a code‑health service from CodeShant Technologies, founded in March 2026. It scans AI‑generated applications for security vulnerabilities, performance issues, and code‑quality problems. By analyzing GitHub repositories and live sites, it runs over 149 automated checks across 21 areas, providing actionable fixes and continuous monitoring. The platform offers products like Vibe Check, Agent Check, Vibe X‑Ray, and Vibe Story, and integrates with CI pipelines for automated scans on each push.
image: https://vibedoctor.io/og-image.png?v=1793781443
layout: provider
modified: '2026-11-28'
name: VibeDoctor
nav: Providers
network: true
overview: 'VibeDoctor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Code Health, Artificial Intelligence, Security, Performance, and Code Quality.


  VibeDoctor''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: VibeDoctor Plans Pricing
  plan_count: 4
  slug: vibedoctor-io-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VibeDoctor Domain Security
  slug: vibedoctor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VibeDoctor Vulnerability Disclosure
  slug: vibedoctor-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vibedoctor-io
tags:
- Code Health
- Artificial Intelligence
- Security
- Performance
- Code Quality
website: https://vibedoctor.io/
---
