---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/workgrounds/plans/workgrounds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workgrounds-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://workgrounds.com/trust
- group: agent
  href: https://artifacts.apis.io/workgrounds/llms/workgrounds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workgrounds-llms.txt
- group: auth
  href: https://artifacts.apis.io/workgrounds/well-known/workgrounds-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workgrounds-help-security.txt
- group: agent
  href: https://artifacts.apis.io/workgrounds/well-known/workgrounds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workgrounds-well-known.yml
- group: other
  href: https://artifacts.apis.io/workgrounds/hosts/workgrounds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workgrounds-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.workgrounds.com/en/
- group: start
  title: ''
  type: Login
  url: https://workgrounds.com/login
- group: auth
  href: https://artifacts.apis.io/workgrounds/security/workgrounds-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workgrounds-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workgrounds/security/workgrounds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workgrounds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workgrounds.com
- group: docs
  title: ''
  type: Documentation
  url: https://workgrounds.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://workgrounds.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://workgrounds.com/onboard
- group: commercial
  title: ''
  type: Pricing
  url: https://workgrounds.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workgrounds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workgrounds.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://workgrounds.com/blog
- group: commercial
  href: https://artifacts.apis.io/workgrounds/terms/workgrounds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workgrounds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workgrounds/privacy/workgrounds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workgrounds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workgrounds/compliance/workgrounds-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workgrounds-compliance.yml
- group: other
  href: https://artifacts.apis.io/workgrounds/eligibility/workgrounds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workgrounds-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workgrounds/ai-preferences/workgrounds-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workgrounds-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workgrounds/data-license/workgrounds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workgrounds-data-license.yml
created: '2026-10-24'
description: Workgrounds provides an AI-powered platform that automates hotel room block sourcing, booking, and management for corporate travel. By integrating with Slack, Claude, and ChatGPT, Worky enables teams to request, compare, and secure hotel rooms at negotiated rates, reducing planning time by up to 30% and cutting travel costs. The service supports large group trips, offers real-time bidding from hotels, and streamlines expense tracking, making corporate travel more efficient and cost-effective.
image: https://workgrounds.com/assets/og-preview.png
layout: provider
modified: '2026-10-24'
name: Workgrounds
nav: Providers
network: true
overview: 'Workgrounds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Travel, Hotels, and Automation.


  Workgrounds'' developer surface includes support, documentation, getting-started guide, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Workgrounds Plans Pricing
  plan_count: 2
  slug: workgrounds-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/workgrounds/workgrounds-2026-11-03T150237.png
security:
- kind: domain-security
  name: Workgrounds Domain Security
  slug: workgrounds-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Workgrounds Trust Center
  slug: workgrounds-trust-center
  summary_line: SOC 2, GDPR
slug: workgrounds
tags:
- Company
- Artificial Intelligence
- Travel
- Hotels
- Automation
- Corporate
website: https://workgrounds.com
---
