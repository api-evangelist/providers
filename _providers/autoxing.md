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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/autoxing/hosts/autoxing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoxing-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoxing.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoxing.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://autoxing.com/news/category/news
- group: docs
  title: ''
  type: Documentation
  url: https://doc.autoxing.com/
- group: auth
  href: https://artifacts.apis.io/autoxing/security/autoxing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoxing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoxing.com
- group: commercial
  href: https://artifacts.apis.io/autoxing/terms/autoxing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoxing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoxing/privacy/autoxing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoxing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autoxing/eligibility/autoxing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autoxing-eligibility.yml
coverage:
  checked: 2026-09-26
  detail: Documentation at https://doc.autoxing.com/ provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://doc.autoxing.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: AutoXing is a leading provider of intelligent robot services based on autonomous driving technology. The company focuses on AGV and AMR robots for factories, logistics, restaurants, and hotels, aiming to empower smart retail and improve efficiency through AI-driven navigation and big data integration. AutoXing’s mission is to use smart technology to enable a better life, offering a range of autonomous delivery vehicles, robot chassis, and customized solutions for various industries.
layout: provider
modified: '2026-09-26'
name: Autoxing
nav: Providers
network: true
overview: 'Autoxing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Automation, Artificial Intelligence, Logistics, and Manufacturing.


  Autoxing''s developer surface includes documentation and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoxing/autoxing-2026-10-11T101118.png
security:
- kind: domain-security
  name: Autoxing Domain Security
  slug: autoxing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: autoxing
tags:
- Robotics
- Automation
- Artificial Intelligence
- Logistics
- Manufacturing
- Company
website: https://autoxing.com
---
