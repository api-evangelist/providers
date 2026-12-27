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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imachines.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imachines.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.imachines.com/blog
- group: other
  href: https://artifacts.apis.io/intuitionmachinesinc/hosts/intuitionmachinesinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/intuitionmachinesinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/intuitionmachinesinc/vendors/intuitionmachinesinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/intuitionmachinesinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/intuitionmachinesinc/security/intuitionmachinesinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intuitionmachinesinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imachines.com
coverage:
  checked: '2026-12-23'
  detail: the provider's website is reachable but offers no machine‑readable API specification or documentation
  evidence:
  - status: 200
    url: https://www.imachines.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Intuition Machines provides privacy‑preserving AI/ML platforms and services, including the IM Perception Platform, hCaptcha security suite, and Risk Insights signal enrichment. Their products are used by large online service providers and enterprises to automate training, detect fraud and abuse, and maintain model accuracy over time. The company focuses on active learning, semi‑supervised evolutionary strategies, and compliance with global privacy regulations.
image: https://www.imachines.com/images/61c1c75d9cebccd153ee3e21_im-opengraph-img.jpg
layout: provider
modified: '2026-12-04'
name: Intuitionmachinesinc
nav: Providers
network: true
overview: 'Intuitionmachinesinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Privacy, Security, Fraud Prevention, and CAPTCHA.


  Intuitionmachinesinc''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intuitionmachinesinc/intuitionmachinesinc-2026-12-08T221026.png
security:
- kind: domain-security
  name: Intuitionmachinesinc Domain Security
  slug: intuitionmachinesinc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: intuitionmachinesinc
tags:
- Artificial Intelligence
- Privacy
- Security
- Fraud Prevention
- CAPTCHA
- Enterprise
website: https://imachines.com
---
