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
- group: agent
  href: https://artifacts.apis.io/referwell/llms/referwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/referwell-llms.txt
- group: other
  href: https://artifacts.apis.io/referwell/hosts/referwell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/referwell-hosts.yml
- group: other
  href: https://artifacts.apis.io/referwell/vendors/referwell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/referwell-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engage.referwell.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engage.referwell.com/privacy
- group: auth
  href: https://artifacts.apis.io/referwell/security/referwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/referwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engage.referwell.com
coverage:
  checked: '2026-12-20'
  detail: Referwell provides a digital health platform but does not publish a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://engage.referwell.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Referwell provides a digital health platform that streamlines patient referrals, care coordination, and scheduling between health plans, providers, and health systems. Their solutions aim to close care gaps, improve quality scores, and ensure patients reach appointments efficiently. The company offers tools like ReferWell Connect and ReferWell Engage to empower healthcare organizations with real‑time scheduling and referral management capabilities.
image: https://engage.referwell.com/wp-content/uploads/2026/03/ReferWell-MaximizingPatientValue-blog-social-v1-WEBSITE.jpg
layout: provider
modified: '2026-12-20'
name: Referwell
nav: Providers
network: true
overview: Referwell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Referral Management, Digital Health, Care Coordination, and Scheduling.
random_paper: 8
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Referwell Domain Security
  slug: referwell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: referwell
tags:
- Healthcare
- Referral Management
- Digital Health
- Care Coordination
- Scheduling
website: https://engage.referwell.com
---
