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
- group: other
  href: https://artifacts.apis.io/unyoked/vendors/unyoked-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unyoked-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unyoked/security/unyoked-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unyoked-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unyoked/well-known/unyoked-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unyoked-help-security.txt
- group: agent
  href: https://artifacts.apis.io/unyoked/well-known/unyoked-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unyoked-well-known.yml
- group: other
  href: https://artifacts.apis.io/unyoked/hosts/unyoked-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unyoked-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.unyoked.co/
- group: auth
  href: https://artifacts.apis.io/unyoked/security/unyoked-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unyoked-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unyoked/security/unyoked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unyoked-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unyoked.co/
- group: company
  title: ''
  type: Blog
  url: https://unyoked.co/journal
- group: operate
  title: ''
  type: Support
  url: https://unyoked.co/faq
- group: operate
  title: ''
  type: Contact
  url: https://unyoked.co/contact
- group: company
  title: ''
  type: About
  url: https://unyoked.co/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unyoked.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unyoked.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unyoked/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/unyoked.co/
created: '2026-12-24'
description: Unyoked runs off-grid wilderness cabin stays that people book online in Australia, the United Kingdom and New Zealand. The company places small cabins on private land near cities such as Sydney, Melbourne, Brisbane, London and Auckland, and sells them through its own booking site. It also sells gift cards and runs a hosting program for landowners, a cabin quiz, a journal and a merchandise store. The company frames its stays around time in nature and wellbeing. Unyoked does not publish a public developer API or developer documentation.
image: https://images.ctfassets.net/xd67wv0u4k8n/5wzte88m0E3gAO1OmCN7Uh/7f8007958ae5919022157452966543d8/Forever_refreshing_Instagram_-__538.jpg
layout: provider
modified: '2026-12-24'
name: Unyoked
nav: Providers
network: true
overview: 'Unyoked is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hospitality, Accommodation, and Booking.


  Unyoked''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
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
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unyoked Domain Security
  slug: unyoked-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Unyoked Vulnerability Disclosure
  slug: unyoked-vulnerability-disclosure
  summary_line: no policy recorded
slug: unyoked
tags:
- Company
- Travel
- Hospitality
- Accommodation
- Booking
- Outdoors
- Wellness
website: https://unyoked.co/
---
