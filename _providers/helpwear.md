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
    rate_limit_signal: documented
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
- group: other
  href: https://artifacts.apis.io/helpwear/hosts/helpwear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helpwear-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://helpwear.ca/
- group: auth
  href: https://artifacts.apis.io/helpwear/security/helpwear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpwear-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://helpwear.ca/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpwear.ca/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://helpwear.ca/careers/
- group: operate
  title: ''
  type: Contact
  url: https://helpwear.ca/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/helpwear
created: '2026-12-16'
description: HelpWear is a Y Combinator-backed medical device company building hardware for telemedicine. Its HeartWatch ambulatory ECG monitor uses a dry-electrode, non-adhesive design intended for extended, medical-grade continuous wear, helping physicians detect and treat cardiac arrhythmias in patients such as cryptogenic stroke and syncope patients. The device is investigational in the United States. The company publishes no public developer API, documentation or developer portal on helpwear.ca.
image: https://helpwear.ca/wp-content/uploads/2024/04/Screen-Shot-2024-04-21-at-2.46.22-PM.jpg
layout: provider
modified: '2026-12-16'
name: HelpWear
nav: Providers
network: true
overview: HelpWear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and ECG Monitoring.
plans:
- name: HelpWear Plans Pricing
  plan_count: 0
  slug: helpwear-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: HelpWear Rate Limits
  slug: helpwear-rate-limits
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 12.1
      score: 3.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HelpWear Domain Security
  slug: helpwear-domain-security
  summary_line: TLSv1.3
slug: helpwear
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- ECG Monitoring
- Wearables
- Telehealth
website: https://helpwear.ca/
---
