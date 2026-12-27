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
- group: commercial
  href: https://artifacts.apis.io/directshifts/plans/directshifts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/directshifts-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/directshifts/llms/directshifts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/directshifts-llms.txt
- group: other
  href: https://artifacts.apis.io/directshifts/hosts/directshifts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/directshifts-hosts.yml
- group: other
  href: https://artifacts.apis.io/directshifts/vendors/directshifts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/directshifts-vendors.yml
- group: auth
  href: https://artifacts.apis.io/directshifts/security/directshifts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/directshifts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.directshifts.com/
- group: company
  title: ''
  type: About
  url: https://www.directshifts.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.directshifts.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.directshifts.com/clinician-resources
- group: start
  title: ''
  type: SignUp
  url: https://app.directshifts.com/users/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.directshifts.com/policy?tab=toslink
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.directshifts.com/policy?tab=policylink
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/directshifts
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@directshifts
created: '2026-12-15'
description: DirectShifts is a Y Combinator-backed healthcare staffing platform that connects clinicians (physicians, nurse practitioners, nurses and allied health professionals) directly with hospitals and healthcare facilities for short-term, locum tenens, telehealth and permanent clinical work. Alongside its job board it offers employers staffing, credentialing, licensing, payer enrollment, scheduling and timesheet services. No public developer API or API documentation was found on its site.
image: https://cdn.prod.website-files.com/5abebcf1b3e0cb4bb9718bba/64afd680fa0b799cb21576ae_Open-graph-img.jpg
layout: provider
modified: '2026-12-15'
name: DirectShifts
nav: Providers
network: true
overview: 'DirectShifts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Healthcare Staffing, Locum Tenens, and Telehealth.


  DirectShifts'' developer surface includes support, engineering blog, signup flow, YouTube channel, and 10 more developer resources.'
plans:
- name: DirectShifts Plans Pricing
  plan_count: 5
  slug: directshifts-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: DirectShifts Rate Limits
  slug: directshifts-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DirectShifts Domain Security
  slug: directshifts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: directshifts
tags:
- Company
- Healthcare
- Healthcare Staffing
- Locum Tenens
- Telehealth
- Credentialing
- Job Board
website: https://www.directshifts.com/
---
