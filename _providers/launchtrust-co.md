---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/launchtrust-co/plans/launchtrust-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchtrust-co-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/launchtrust-co/security/launchtrust-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/launchtrust-co-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/launchtrust-co/llms/launchtrust-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchtrust-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/launchtrust-co/well-known/launchtrust-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/launchtrust-co-security.txt
- group: agent
  href: https://artifacts.apis.io/launchtrust-co/well-known/launchtrust-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchtrust-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchtrust-co/hosts/launchtrust-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/launchtrust-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchtrust-co/vendors/launchtrust-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/launchtrust-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/launchtrust-co/security/launchtrust-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/launchtrust-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/launchtrust-co/security/launchtrust-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchtrust-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchtrust.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://launchtrust.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchtrust.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchtrust.co/privacy
- group: operate
  title: ''
  type: Support
  url: https://launchtrust.co/contact
coverage:
  detail: LaunchTrust provides a launch listing platform and does not expose a software API.
  evidence:
  - status: 200
    url: https://launchtrust.co/
  reason: not-a-software-company
  state: none
created: '2026-11-14'
description: LaunchTrust is a platform that showcases indie developers' daily launches, providing a curated board of new apps, tools, and makers. It aggregates launch data, offers verification badges, compliance guides, and monitoring features, helping developers gain visibility and trust signals across categories like AI, productivity, lifestyle, games, and utilities.
image: https://launchtrust.co/og-image.png
layout: provider
modified: '2026-11-14'
name: LaunchTrust
nav: Providers
network: true
overview: 'LaunchTrust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Indie, Launches, Developers, and Community.


  LaunchTrust''s developer surface includes pricing, support, and 12 more developer resources.'
plans:
- name: LaunchTrust Plans Pricing
  plan_count: 5
  slug: launchtrust-co-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 19.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchtrust-co/launchtrust-co-2026-12-08T224022.png
security:
- kind: domain-security
  name: LaunchTrust Domain Security
  slug: launchtrust-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LaunchTrust Vulnerability Disclosure
  slug: launchtrust-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: launchtrust-co
tags:
- Platform
- Indie
- Launches
- Developers
- Community
website: https://launchtrust.co/
---
