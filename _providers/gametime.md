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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/gametime/hosts/gametime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gametime-hosts.yml
- group: other
  href: https://artifacts.apis.io/gametime/vendors/gametime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gametime-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.gametime.co/
- group: company
  title: ''
  type: Website
  url: https://gametime.co
- group: operate
  title: ''
  type: Support
  url: https://support.gametime.co/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.gametime.co/
- group: company
  title: ''
  type: Blog
  url: https://gametime.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gametimesf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gametime.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gametime.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/gametime/security/gametime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gametime-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gametime/llms/gametime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gametime-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gametime/terms/gametime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gametime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gametime/privacy/gametime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gametime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gametime/eligibility/gametime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gametime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gametime/ai-preferences/gametime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gametime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gametime/data-license/gametime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gametime-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gametimesf/open-trove
coverage:
  checked: '2026-12-12'
  detail: Provider's website has no public API docs and the only found OpenAPI spec belongs to a different product (Trove) not owned by Gametime.
  evidence:
  - status: 404
    url: https://gametime.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Gametime is a mobile-first ticket marketplace for last-minute tickets to live sports, concerts, comedy, and theater across the United States and Canada. Founded in 2012 by Brad Griffith and headquartered in San Francisco, Gametime United, Inc. lets fans buy tickets up to roughly 90 minutes after an event begins, with all-in (fee-inclusive) pricing, a two-tap checkout, mobile ticket delivery, and buyer guarantees (Lowest Price Guarantee and lightning refunds). The company is backed by Accel, GV, and others. Gametime does not publish a public developer API; it runs a B2B "API Seller" program for professional point-of-sale sellers. This profile was added to the API Evangelist network as a portfolio-lead stub and enriched with identity and domain-security data.
image: https://assets.gametime.co/web/message-preview.png?auto=webp&format=pjpg&width=1200&height=1200
layout: provider
modified: '2026-07-19'
name: Gametime
nav: Providers
network: true
overview: 'Gametime is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Ticketing, Event, and Ticketing Marketplace.


  Gametime''s developer surface includes support, engineering blog, and 16 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gametime/gametime-2026-07-25T215427.png
security:
- kind: domain-security
  name: Gametime Domain Security
  slug: gametime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gametime
tags:
- Company
- Consumer
- Ticketing
- Event
- Ticketing Marketplace
- Sports
- Live Entertainment
- Mobile
website: https://gametime.co
---
