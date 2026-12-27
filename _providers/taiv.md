---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/taiv/well-known/taiv-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taiv-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/taiv/plans/taiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taiv-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://taiv.tv/security-policy
- group: agent
  href: https://artifacts.apis.io/taiv/llms/taiv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taiv-llms.txt
- group: auth
  href: https://artifacts.apis.io/taiv/well-known/taiv-taiv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taiv-taiv-security.txt
- group: auth
  href: https://artifacts.apis.io/taiv/well-known/taiv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taiv-security.txt
- group: agent
  href: https://artifacts.apis.io/taiv/well-known/taiv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taiv-well-known.yml
- group: other
  href: https://artifacts.apis.io/taiv/hosts/taiv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/taiv-hosts.yml
- group: other
  href: https://artifacts.apis.io/taiv/vendors/taiv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/taiv-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.taiv.tv/advertise/guides
- group: auth
  href: https://artifacts.apis.io/taiv/security/taiv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taiv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taiv/security/taiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taiv.tv/
- group: company
  title: ''
  type: Blog
  url: https://www.taiv.tv/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.taiv.tv/venues/getting-started/
- group: start
  title: ''
  type: Login
  url: https://www.taiv.tv/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taiv.tv/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taiv.tv/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taiv.tv/legal/
- group: operate
  title: ''
  type: Support
  url: https://www.taiv.tv/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.taiv.tv/faqs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taivbox
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.taiv.tv/privacy/
coverage:
  checked: '2026-12-24'
  detail: Taiv's site, llms.txt index, FAQ, pricing and legal pages describe a managed in-venue TV advertising product with no developer API or docs, and its ads-platform and venues apps redirect to a Keycloak login at auth.taiv.tv for customers only.
  evidence:
  - status: 200
    url: https://www.taiv.tv/llms.txt
  - status: 404
    url: https://www.taiv.tv/integrations/
  - status: 200
    url: https://ads-platform.taiv.tv/
  - status: 200
    url: https://www.taiv.tv/pricing/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Taiv runs targeted advertising and venue promotions during live TV commercial breaks in bars, restaurants, gyms, hotels, casinos and retail stores. A small Taiv box attached to each cable box detects commercial breaks and replaces them with brand ads, venue specials, digital signage, trivia or streaming content, while venues control their screens, block competitor ads and earn a revenue share. Advertisers buy live-sports audiences targeted by venue, geography, sport and moment. Taiv is a Y Combinator company; it publishes no public developer API, and its venue and advertiser dashboards sit behind a Keycloak single sign-on at auth.taiv.tv.
image: https://www.taiv.tv/og/taiv-default.png
layout: provider
modified: '2026-12-24'
name: Taiv
nav: Providers
network: true
overview: 'Taiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Business TV, Venue Advertising, In-venue Media, Live Sports Advertising, and Retail Media.


  Taiv''s developer surface includes documentation, engineering blog, getting-started guide, pricing, support, FAQ, and 17 more developer resources.'
plans:
- name: Taiv Plans Pricing
  plan_count: 3
  slug: taiv-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Taiv Rate Limits
  slug: taiv-rate-limits
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taiv Domain Security
  slug: taiv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taiv Vulnerability Disclosure
  slug: taiv-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taiv
tags:
- Business TV
- Venue Advertising
- In-venue Media
- Live Sports Advertising
- Retail Media
- Digital Signage
- Advertising
website: https://www.taiv.tv/
---
