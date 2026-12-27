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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/responsibid/plans/responsibid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/responsibid-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/responsibid/well-known/responsibid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/responsibid-well-known.yml
- group: other
  href: https://artifacts.apis.io/responsibid/hosts/responsibid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/responsibid-hosts.yml
- group: other
  href: https://artifacts.apis.io/responsibid/vendors/responsibid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/responsibid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://responsibid.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://responsibid.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://responsibid.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://bids.responsibid.com/Login
- group: company
  title: ''
  type: Blog
  url: https://blog.responsibid.com/
- group: auth
  href: https://artifacts.apis.io/responsibid/security/responsibid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/responsibid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://responsibid.com/
- group: commercial
  href: https://artifacts.apis.io/responsibid/terms/responsibid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/responsibid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/responsibid/privacy/responsibid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/responsibid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/responsibid/eligibility/responsibid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/responsibid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/responsibid/ai-preferences/responsibid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/responsibid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/responsibid/data-license/responsibid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/responsibid-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: ResponsiBid's website provides no developer portal or API documentation, indicating no public API program.
  evidence:
  - status: 200
    url: https://responsibid.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: ResponsiBid provides a modern pricing and sales software platform designed for home service businesses. Their solution streamlines the sales process, offering tools for quoting, invoicing, and customer management, helping companies improve efficiency and close deals faster. The platform emphasizes ease of use, integration capabilities, and tailored features for service‑oriented enterprises.
layout: provider
modified: '2026-10-28'
name: ResponsiBid
nav: Providers
network: true
overview: 'ResponsiBid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pricing, Sales Software, Home Services, and Software-as-a-Service.


  ResponsiBid''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: ResponsiBid Plans Pricing
  plan_count: 3
  slug: responsibid-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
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
  previous_composite: 20.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/responsibid/responsibid-2026-11-03T142225.png
security:
- kind: domain-security
  name: ResponsiBid Domain Security
  slug: responsibid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: responsibid
tags:
- Company
- Pricing
- Sales Software
- Home Services
- Software-as-a-Service
website: https://responsibid.com/
---
