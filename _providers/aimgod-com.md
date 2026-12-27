---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aimgod-com/llms/aimgod-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimgod-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimgod-com/well-known/aimgod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimgod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimgod-com/hosts/aimgod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aimgod-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimgod-com/vendors/aimgod-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aimgod-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aimgod-com/security/aimgod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimgod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimgod.com/
- group: company
  title: ''
  type: Blog
  url: https://aimgod.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aimgod.com/premium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimgod.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimgod.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://aimgod.com/support
- group: commercial
  href: https://artifacts.apis.io/aimgod-com/terms/aimgod-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aimgod-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aimgod-com/privacy/aimgod-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimgod-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aimgod-com/eligibility/aimgod-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aimgod-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aimgod-com/ai-preferences/aimgod-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aimgod-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aimgod-com/data-license/aimgod-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aimgod-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public developer documentation or API reference pages were found on the company's website.
  evidence:
  - status: 200
    url: https://aimgod.com/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Aimgod offers a personal day planner with built-in AI, helping users organize tasks, goals, and focus sessions. The platform provides a web app and iPhone application, integrates with calendars, and includes free forever plans without requiring a credit card. It emphasizes productivity through AI‑assisted planning and team collaboration features.
image: https://aimgod.com/landing/og.jpg
layout: provider
modified: '2026-11-01'
name: Aimgod
nav: Providers
network: true
overview: 'Aimgod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Artificial Intelligence, Planner, Team Collaboration, and Personal.


  Aimgod''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/aimgod-com/aimgod-com-2026-12-08T092205.png
security:
- kind: domain-security
  name: Aimgod Domain Security
  slug: aimgod-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimgod-com
tags:
- Productivity
- Artificial Intelligence
- Planner
- Team Collaboration
- Personal
website: https://aimgod.com/
---
