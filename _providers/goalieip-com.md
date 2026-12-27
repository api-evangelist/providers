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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/goalieip-com/plans/goalieip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goalieip-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/goalieip-com/security/goalieip-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/goalieip-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/goalieip-com/llms/goalieip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goalieip-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/goalieip-com/well-known/goalieip-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goalieip-com-security.txt
- group: auth
  href: https://artifacts.apis.io/goalieip-com/well-known/goalieip-com-goalieip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goalieip-com-goalieip-security.txt
- group: agent
  href: https://artifacts.apis.io/goalieip-com/well-known/goalieip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goalieip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goalieip-com/hosts/goalieip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goalieip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goalieip-com/vendors/goalieip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goalieip-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goalieip.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goalieip.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.goalieip.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.goalieip.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.goalieip.com/blog
- group: auth
  href: https://artifacts.apis.io/goalieip-com/security/goalieip-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goalieip-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goalieip-com/security/goalieip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goalieip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goalieip.com/
- group: commercial
  href: https://artifacts.apis.io/goalieip-com/terms/goalieip-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goalieip-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goalieip-com/privacy/goalieip-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goalieip-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goalieip-com/eligibility/goalieip-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goalieip-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goalieip-com/ai-preferences/goalieip-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goalieip-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goalieip-com/data-license/goalieip-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goalieip-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are rendered via Next.js JavaScript, providing no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.goalieip.com/trademark-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Goalie IP provides intellectual property monitoring and enforcement services, built by registered patent attorneys. It offers continuous US trademark, copyright, and patent monitoring, reporting, and a developer API over USPTO trademark data, enabling AI assistants to search federal trademark records via a robust API and MCP.
image: https://www.goalieip.com/opengraph-image?b0a71330059ea528
layout: provider
modified: '2026-10-30'
name: goalieip-com
nav: Providers
network: true
overview: 'goalieip-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Intellectual Property, Trademarks, and Monitoring.


  goalieip-com''s developer surface includes documentation, engineering blog, and 19 more developer resources.'
plans:
- name: goalieip-com Plans Pricing
  plan_count: 2
  slug: goalieip-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goalieip-com/goalieip-com-2026-11-03T132902.png
security:
- kind: domain-security
  name: goalieip-com Domain Security
  slug: goalieip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: goalieip-com Vulnerability Disclosure
  slug: goalieip-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: goalieip-com
tags:
- Company
- Intellectual Property
- Trademarks
- Monitoring
website: https://www.goalieip.com/
---
