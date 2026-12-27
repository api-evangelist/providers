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
  href: https://artifacts.apis.io/varaha/hosts/varaha-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/varaha-hosts.yml
- group: other
  href: https://artifacts.apis.io/varaha/vendors/varaha-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/varaha-vendors.yml
- group: auth
  href: https://artifacts.apis.io/varaha/security/varaha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varaha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.varaha.earth/
- group: company
  title: ''
  type: Blog
  url: https://blog.varaha.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.varaha.earth/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.varaha.earth/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.varaha.earth/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/varaha-carbontech/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/varaha
created: '2026-12-24'
description: Varaha is a climate-tech company headquartered in Gurugram, India, that helps smallholder farmers earn carbon credits through regenerative agriculture, biochar, enhanced rock weathering, agroforestry and other nature-based carbon removal projects across India, Bangladesh and Nepal. It develops, measures and sells high-integrity carbon removal credits from the Global South. The company publishes no public developer API or developer documentation on its website.
image: https://www.varaha.earth/favicon.png
layout: provider
modified: '2026-12-24'
name: Varaha
nav: Providers
network: true
overview: 'Varaha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Carbon Credits, Carbon Removal, and Regenerative Agriculture.


  Varaha''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Varaha Plans Pricing
  plan_count: 0
  slug: varaha-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Varaha Rate Limits
  slug: varaha-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Varaha Domain Security
  slug: varaha-domain-security
  summary_line: TLSv1.3 · DMARC
slug: varaha
tags:
- Company
- Climate Tech
- Carbon Credits
- Carbon Removal
- Regenerative Agriculture
- Biochar
- Sustainability
- India
website: https://www.varaha.earth/
---
