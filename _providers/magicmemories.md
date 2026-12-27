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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/magicmemories/llms/magicmemories-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicmemories-llms.txt
- group: agent
  href: https://artifacts.apis.io/magicmemories/well-known/magicmemories-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicmemories-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicmemories/hosts/magicmemories-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicmemories-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicmemories/vendors/magicmemories-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicmemories-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://shop.magicmemories.com/sign-up?tab=login
- group: company
  title: ''
  type: Newsroom
  url: https://www.magicmemories.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.magicmemories.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magicmemories
- group: auth
  href: https://artifacts.apis.io/magicmemories/security/magicmemories-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicmemories-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magicmemories.com
- group: operate
  title: ''
  type: Contact
  url: https://www.magicmemories.com/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.magicmemories.com/need-help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magicmemories.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magicmemories.com/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://www.magicmemories.com/join-our-team
coverage:
  checked: '2026-12-15'
  detail: The provider's documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.magicmemories.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Magic Memories is a brand‑engagement platform that creates personalized content and memorable experiences for customers of partner attractions. The site outlines its services, privacy policy, terms of use, career opportunities, and sales partnership options, emphasizing a mission to make people smile and enhance customer experiences with a touch of magic.
image: https://static.wixstatic.com/media/664a65_f22a270b764e49ff989beacced63764f%7Emv2.png/v1/fit/w_2500,h_1330,al_c/664a65_f22a270b764e49ff989beacced63764f%7Emv2.png
layout: provider
modified: '2026-12-15'
name: Magicmemories
nav: Providers
network: true
overview: 'Magicmemories is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Brand Engagement, Personalized Content, Attractions, Customer Experience, and Partner Services.


  Magicmemories'' developer surface includes signup flow, documentation, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magicmemories Domain Security
  slug: magicmemories-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magicmemories
tags:
- Brand Engagement
- Personalized Content
- Attractions
- Customer Experience
- Partner Services
website: https://www.magicmemories.com
---
