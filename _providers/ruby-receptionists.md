---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/ruby-receptionists/well-known/ruby-receptionists-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ruby-receptionists-well-known.yml
- group: other
  href: https://artifacts.apis.io/ruby-receptionists/hosts/ruby-receptionists-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ruby-receptionists-hosts.yml
- group: other
  href: https://artifacts.apis.io/ruby-receptionists/vendors/ruby-receptionists-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ruby-receptionists-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ruby-receptionists/security/ruby-receptionists-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruby-receptionists-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruby.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ruby.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://rubyhelpcenter.helpjuice.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ruby.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ruby.com/plans-and-pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ruby.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ruby.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://my.call-ruby.com/
- group: commercial
  href: https://artifacts.apis.io/ruby-receptionists/terms/ruby-receptionists-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ruby-receptionists-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ruby-receptionists/privacy/ruby-receptionists-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ruby-receptionists-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ruby-receptionists/eligibility/ruby-receptionists-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ruby-receptionists-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ruby-receptionists/ai-preferences/ruby-receptionists-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ruby-receptionists-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ruby-receptionists/data-license/ruby-receptionists-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ruby-receptionists-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Ruby Receptionists provides virtual receptionist services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.ruby.com/
  reason: not-a-software-company
  state: none
created: '2026-10-28'
description: Ruby Receptionists offers 24/7 live virtual receptionist support and live chat services for small businesses, ensuring every call is answered by a trained human, not a bot. Their solutions capture leads, schedule appointments, and integrate with existing tools across industries such as legal, home services, and financial services. With customizable coverage, businesses can choose full call handling or backup support, improving customer engagement and reducing missed opportunities.
image: https://www.ruby.com/wp-content/uploads/2022/07/On-Dark.svg
layout: provider
modified: '2026-10-28'
name: Ruby Receptionists
nav: Providers
network: true
overview: 'Ruby Receptionists is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Receptionist, Live Chat, 24 7 Support, Small Business, and Call Answering.


  Ruby Receptionists'' developer surface includes getting-started guide, support, engineering blog, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Ruby Receptionists Plans Pricing
  plan_count: 0
  slug: ruby-receptionists-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Ruby Receptionists Rate Limits
  slug: ruby-receptionists-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    conformance: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ruby-receptionists/ruby-receptionists-2026-11-03T142512.png
security:
- kind: authentication
  name: Ruby Receptionists Authentication
  slug: ruby-receptionists-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ruby Receptionists Domain Security
  slug: ruby-receptionists-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruby-receptionists
tags:
- Virtual Receptionist
- Live Chat
- 24 7 Support
- Small Business
- Call Answering
website: https://ruby.com/
---
