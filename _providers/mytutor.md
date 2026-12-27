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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/mytutor/well-known/mytutor-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mytutor-blog-security.txt
- group: auth
  href: https://artifacts.apis.io/mytutor/security/mytutor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mytutor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mytutor/well-known/mytutor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mytutor-security.txt
- group: auth
  href: https://artifacts.apis.io/mytutor/well-known/mytutor-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mytutor-help-security.txt
- group: agent
  href: https://artifacts.apis.io/mytutor/well-known/mytutor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mytutor-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mytutor.co.uk/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.mytutor.co.uk/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mytutor.co.uk/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mytutor.co.uk/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.mytutor.co.uk/press/
- group: start
  title: ''
  type: Login
  url: https://www.mytutor.co.uk/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mytutor.co.uk/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.mytutor.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://help.mytutor.co.uk/
- group: auth
  href: https://artifacts.apis.io/mytutor/security/mytutor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mytutor-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/mytutor/hosts/mytutor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mytutor-hosts.yml
- group: other
  href: https://artifacts.apis.io/mytutor/vendors/mytutor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mytutor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mytutor/security/mytutor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mytutor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mytutor.co.uk
coverage:
  checked: '2026-12-16'
  detail: 'Identity guard (roadmap#1203): the record names MyTutor, but the body the pass wrote describes a different business -- the recorded name ''MyTutor'' was replaced with ''Summit Educational Group'', which shares nothing with it'
  evidence:
  - status: 200
    url: https://www.mytutor.com/
  reason: domain-reassigned
  state: none
created: '2026-12-16'
description: 'MyTutor is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-16'
name: MyTutor
nav: Providers
network: true
overview: 'MyTutor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  MyTutor''s developer surface includes support, pricing, getting-started guide, engineering blog, documentation, and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 17.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.7
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 39.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyTutor Domain Security
  slug: mytutor-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MyTutor Vulnerability Disclosure
  slug: mytutor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mytutor
tags:
- Company
website: https://www.mytutor.co.uk
---
