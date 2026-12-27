---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
  href: https://artifacts.apis.io/vendelux/security/vendelux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendelux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendelux.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vendelux.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendelux.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendelux.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://vendelux.com/help
- group: company
  title: ''
  type: Blog
  url: https://vendelux.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://developers.vendelux.com/feed/
- group: start
  title: ''
  type: Login
  url: https://vendelux.com/app/events/search
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vendelux
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.vendelux.com/
- group: auth
  href: https://artifacts.apis.io/vendelux/conformance/vendelux-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vendelux-conformance.yml
- group: design
  href: https://artifacts.apis.io/vendelux/conformance/vendelux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vendelux-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/vendelux/plans/vendelux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vendelux-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vendelux/rate-limits/vendelux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vendelux-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/vendelux/llms/vendelux-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendelux-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vendelux/terms/vendelux-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vendelux-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vendelux/privacy/vendelux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vendelux-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vendelux/eligibility/vendelux-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vendelux-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vendelux/ai-preferences/vendelux-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vendelux-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vendelux/data-license/vendelux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vendelux-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: 'Vendelux ships an end-user event-marketing web app and nothing else: developers.vendelux.com is an engineering hiring blog rather than a developer portal, api.vendelux.com resolves but its origin 502s on every path, the public GitHub org has zero repositories, no `vendelux` package exists on npm/PyPI/RubyGems/crates.io/Packagist, and the only programmatic surface sold is Vendelux acting as the OAuth client into a customer''s Salesforce or HubSpot tenant.'
  evidence:
  - status: 502
    url: https://api.vendelux.com/openapi.json
  - status: 404
    url: https://developers.vendelux.com/openapi.json
  - status: 404
    url: https://vendelux.com/llms.txt
  - status: 200
    url: https://github.com/Vendelux
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: 'Vendelux is an AI-native event marketing and B2B event intelligence platform that helps go-to-market teams decide which conferences and trade shows to attend, pre-book qualified meetings before an event starts, and attribute pipeline back to specific events. It maintains a proprietary database of 250,000+ global B2B events, enriched from first-party conference-organizer feeds and monitoring of 185,000+ sources, and pushes attendee, lead and ROI data into customer CRMs. Product surfaces are Event Discovery, Meetings, Segments/List Builder and CRM Integration (Salesforce and HubSpot). Founded in 2021 by Alex Reynolds and Stefan Deeran, headquartered in New York City, and backed by FirstMark Capital, Cervin Ventures, Tenacity Ventures and Tri-Valley Ventures. Vendelux publishes no public developer API: as of this profile its programmatic surface consists of OAuth connections Vendelux makes INTO a customer''s Salesforce or HubSpot tenant, not an API, SDK, webhook catalog or machine-readable
  contract it exposes to developers.'
image: https://vendelux.com/wp-content/themes/astra-child/assets/images/logo.svg
layout: provider
modified: '2026-09-02'
name: Vendelux
nav: Providers
network: true
overview: 'Vendelux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event Intelligence, Event Marketing, B2B Events, Marketing Intelligence, and Sales Intelligence.


  Vendelux''s developer surface includes pricing, support, engineering blog, and 18 more developer resources.'
plans:
- name: Vendelux Plans Pricing
  plan_count: 3
  slug: vendelux-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Vendelux Rate Limits
  slug: vendelux-rate-limits
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vendelux/vendelux-2026-10-11T132810.png
security:
- kind: domain-security
  name: Vendelux Domain Security
  slug: vendelux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vendelux Trust Center
  slug: vendelux-trust-center
  summary_line: trust center published
slug: vendelux
tags:
- Event Intelligence
- Event Marketing
- B2B Events
- Marketing Intelligence
- Sales Intelligence
- Event Data
- CRM Integration
- Demand Generation
- Field Marketing
- Conference Data
website: https://vendelux.com/
---
