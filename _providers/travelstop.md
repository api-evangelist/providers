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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.wegopro.com/rss/
- group: company
  title: ''
  type: Website
  url: https://www.wegopro.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wegopro.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.wegopro.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.wegopro.com/
- group: auth
  title: ''
  type: Security
  url: https://www.wegopro.com/security/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/travelstop/security/travelstop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/travelstop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/travelstop/security/travelstop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelstop-domain-security.yml
created: '2026-07-17'
description: Travelstop (rebranded WegoPro) is a modern corporate travel and expense management platform founded in Singapore and backed by Accel. Companies use it to book flights and hotels from multiple supply partners, enforce travel policy and approval workflows, and automate expense reporting with receipt scanning (OCR), duplicate detection, and fraud prevention. Expense and accounting data syncs to Xero and QuickBooks, and native iOS and Android apps support travelers on the move. The product exposes prebuilt in-app accounting integrations rather than a public, self-serve developer API; this profile enriches its public web, security, and identity surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/travelstop.png
layout: provider
modified: '2026-10-06'
name: Travelstop
nav: Providers
network: true
overview: 'Travelstop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Corporate Travel, and Expense Management.


  Travelstop''s developer surface includes pricing, signup flow, engineering blog, and 5 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Travelstop Domain Security
  slug: travelstop-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Travelstop Vulnerability Disclosure
  slug: travelstop-vulnerability-disclosure
  summary_line: no policy recorded
slug: travelstop
tags:
- Company
- Consumer
- Travel
- Corporate Travel
- Expense Management
- Spend Management
- Fintech
- Software-as-a-Service
- Accounting Integration
website: https://www.wegopro.com
---
