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
  href: https://artifacts.apis.io/oasis-lms/plans/oasis-lms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oasis-lms-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/oasis-lms/hosts/oasis-lms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oasis-lms-hosts.yml
- group: other
  href: https://artifacts.apis.io/oasis-lms/vendors/oasis-lms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oasis-lms-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oasis-lms.com/
- group: auth
  href: https://artifacts.apis.io/oasis-lms/security/oasis-lms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oasis-lms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oasis-lms.com/
- group: company
  title: ''
  type: Blog
  url: https://oasis-lms.com/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://oasis-lms.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oasis-lms.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oasis-lms.com/service-agreement-list
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://oasis-lms.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Oasis LMS provides a cloud‑based learning management system tailored for associations, healthcare organizations, and continuing education providers. Founded in 2010, the privately owned company offers features such as online and hybrid course delivery, CE/CME tracking, certification, e‑commerce tools, and integrations with AMS and CRM platforms. It serves over 200 organizations worldwide, emphasizing mission‑driven learning, compliance, and scalable education solutions.
layout: provider
modified: '2026-11-16'
name: Oasis LMS
nav: Providers
network: true
overview: 'Oasis LMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include LMS, Associations, Healthcare, Continuing Education, and CE compliance.


  Oasis LMS''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: Oasis LMS Plans Pricing
  plan_count: 5
  slug: oasis-lms-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oasis LMS Domain Security
  slug: oasis-lms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oasis-lms
tags:
- LMS
- Associations
- Healthcare
- Continuing Education
- CE compliance
- E-Commerce
- Mobile App
- Assessment
website: https://oasis-lms.com/
---
