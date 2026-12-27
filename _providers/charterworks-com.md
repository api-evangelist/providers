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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/charterworks-com/plans/charterworks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charterworks-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/charterworks-com/hosts/charterworks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/charterworks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/charterworks-com/vendors/charterworks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/charterworks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.charterworks.com/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://www.charterworks.com/pro/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charterworks.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.charterworks.com/pro/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.charterworks.com/tag/leadership
- group: auth
  href: https://artifacts.apis.io/charterworks-com/security/charterworks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charterworks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.charterworks.com/
- group: commercial
  href: https://artifacts.apis.io/charterworks-com/terms/charterworks-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/charterworks-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/charterworks-com/privacy/charterworks-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charterworks-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/charterworks-com/eligibility/charterworks-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/charterworks-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/charterworks-com/ai-preferences/charterworks-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/charterworks-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/charterworks-com/data-license/charterworks-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/charterworks-com-data-license.yml
coverage:
  checked: '2026-10-25'
  detail: No API documentation or contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.charterworks.com/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Charter is a media and research platform focused on the future of work, AI, management, and hybrid workplace strategies. It provides newsletters, research reports, playbooks, case studies, and tools to help organizations navigate workplace trends, improve leadership, and adopt AI responsibly. With a community of over 100k readers, Charter offers insights, webinars, and consulting services to drive strategic decision‑making in modern enterprises.
image: https://storage.ghost.io/c/8f/cc/8fccfa65-0986-47a8-8ece-f28e425835ce/content/images/2021/06/profile.png
layout: provider
modified: '2026-10-25'
name: Charter
nav: Providers
network: true
overview: 'Charter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Future Of Work, Artificial Intelligence, Management, and Hybrid Workplace.


  Charter''s developer surface includes signup flow, pricing, and 13 more developer resources.'
plans:
- name: Charter Plans Pricing
  plan_count: 2
  slug: charterworks-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charterworks-com/charterworks-com-2026-11-03T123910.png
security:
- kind: domain-security
  name: Charter Domain Security
  slug: charterworks-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: charterworks-com
tags:
- Company
- Future Of Work
- Artificial Intelligence
- Management
- Hybrid Workplace
website: https://www.charterworks.com/
---
