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
api_count: 1
apis:
- description: B2B Referral API providing campaign statistics and information.
  name: Referral API
  slug: referral-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/privacyhawk/plans/privacyhawk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/privacyhawk-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://privacyhawk.com/trust
- group: agent
  href: https://artifacts.apis.io/privacyhawk/llms/privacyhawk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privacyhawk-llms.txt
- group: auth
  href: https://artifacts.apis.io/privacyhawk/well-known/privacyhawk-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/privacyhawk-support-security.txt
- group: agent
  href: https://artifacts.apis.io/privacyhawk/well-known/privacyhawk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/privacyhawk-well-known.yml
- group: other
  href: https://artifacts.apis.io/privacyhawk/hosts/privacyhawk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/privacyhawk-hosts.yml
- group: other
  href: https://artifacts.apis.io/privacyhawk/vendors/privacyhawk-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/privacyhawk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privacyhawk.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.privacyhawk.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacyhawk.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://privacyhawk.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrivacyHawk
- group: auth
  href: https://artifacts.apis.io/privacyhawk/security/privacyhawk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/privacyhawk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/privacyhawk/security/privacyhawk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privacyhawk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privacyhawk.com/
created: '2026-12-19'
description: PrivacyHawk, founded in 2021 and based in Los Angeles, California, provides personal data protection services. It helps consumers automatically opt out of data broker collections, delete personal data, and unsubscribe from unwanted communications. The mission‑driven team of engineers and privacy experts offers tools, guides, and enterprise solutions to safeguard privacy against data breaches and misuse.
image: https://cdn.prod.website-files.com/684af25775821b4c87252c30/6854737268e0955811dfff8e_aeba3f54978ebfd893c171d17cda25dd_Privacy%20Hawk.svg
layout: provider
modified: '2026-12-19'
name: PrivacyHawk
nav: Providers
network: true
overview: 'PrivacyHawk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Data Protection, Consumer Tools, and Software-as-a-Service.


  PrivacyHawk''s developer surface includes support, pricing, and 13 more developer resources.'
plans:
- name: PrivacyHawk Plans Pricing
  plan_count: 8
  slug: privacyhawk-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 83.9
    operational_transparency: 14.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PrivacyHawk Domain Security
  slug: privacyhawk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PrivacyHawk Trust Center
  slug: privacyhawk-trust-center
  summary_line: SOC 2
slug: privacyhawk
tags:
- Company
- Privacy
- Data Protection
- Consumer Tools
- Software-as-a-Service
website: https://privacyhawk.com/
---
