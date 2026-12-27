---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sparefoot/security/sparefoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparefoot-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sparefoot
- group: company
  title: ''
  type: Website
  url: https://www.sparefoot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.sparefoot.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sparefoot.com/
- group: commercial
  href: https://artifacts.apis.io/sparefoot/plans/sparefoot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparefoot-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sparefoot/llms/sparefoot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparefoot-llms.txt
- group: build
  href: https://artifacts.apis.io/sparefoot/packages/sparefoot-packages.yml
  title: ''
  type: Packages
  url: packages/sparefoot-packages.yml
- group: design
  href: https://artifacts.apis.io/sparefoot/lifecycle/sparefoot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sparefoot-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.storable.com/
- group: design
  href: https://artifacts.apis.io/sparefoot/conformance/sparefoot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparefoot-conformance.yml
- group: operate
  href: https://artifacts.apis.io/sparefoot/rate-limits/sparefoot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sparefoot-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sparefoot.com/self-storage/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpareFoot
- group: start
  title: ''
  type: SignUp
  url: https://my.sparefoot.com/signup-start
- group: start
  title: ''
  type: Login
  url: https://my.sparefoot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storable.com/privacy/sparefoot-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storable.com/privacy/sparefoot-privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/sparefoot/terms/sparefoot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sparefoot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sparefoot/privacy/sparefoot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sparefoot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sparefoot/eligibility/sparefoot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sparefoot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sparefoot/ai-preferences/sparefoot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sparefoot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sparefoot/data-license/sparefoot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sparefoot-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: SpareFoot's own knowledge base markets a facility "data feed (API)" and the Storable status page tracks sibling brands' integration APIs as named components ("SiteLink API", "Storable Edge API", "Storable Easy API") but ships no SpareFoot equivalent - the only route in is SpareFoot/Storable's integrations team, with no endpoint, schema, base URL, or auth scheme published anywhere.
  evidence:
  - status: 200
    url: https://support.sparefoot.com/sparefoot-marketplace/account-management/marketplace-integrations/integration-with-storable-marketplace/integration-with-storable-marketplace-overview~7603116932556493992
  - status: 200
    url: https://status.storable.com/api/v2/summary.json
  - status: 403
    url: https://www.sparefoot.com/openapi.json
  - status: 403
    url: https://docs.sparefoot.com/
  reason: sales-gate
  state: gated
created: '2026-07-03'
description: SpareFoot is the largest online marketplace for finding and reserving self-storage units, owned by Storable (the same parent that owns the storEDGE and SiteLink property-management systems, cataloged separately at api-evangelist/storable). SpareFoot itself does not publish a developer portal, API reference, or self-serve API keys for third parties to call. Instead, storage facilities' pricing, unit availability, and promotions reach SpareFoot through one-way, partner-gated data-feed integrations built by property-management software vendors - Storable Edge (storEDGE), SiteLink Web Edition, Storable Easy, Self Storage Manager (E-SoftSys), eDOMICO, and DoorSwap - each of which pushes its own facilities' inventory into the marketplace and receives reservation/lead data back. No endpoint list, request/response schema, or authentication scheme for this feed mechanism is publicly documented; a facility operator or software vendor must go through SpareFoot/Storable's integrations team
  to be onboarded. This entry documents that access model honestly rather than fabricating an API surface. The one machine-readable document SpareFoot does serve is an llms.txt at the site root - a crawler-directive-and-attribution file aimed at language models rather than a developer contract - alongside a robots.txt that allows GPTBot while disallowing ChatGPT-User, CCBot, anthropic-ai and Claude-Web.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sparefoot.png
layout: provider
modified: '2026-08-14'
name: SpareFoot
nav: Providers
network: true
overview: 'SpareFoot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Self Storage, Marketplace, Storage Unit Listings, Lead Generation, and Reservations.


  SpareFoot''s developer surface includes documentation, support, engineering blog, signup flow, and 19 more developer resources.'
plans:
- name: SpareFoot Plans Pricing
  plan_count: 3
  slug: sparefoot-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: SpareFoot Rate Limits
  slug: sparefoot-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 24.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 25.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sparefoot/sparefoot-2026-09-02T160322.png
security:
- kind: domain-security
  name: SpareFoot Domain Security
  slug: sparefoot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sparefoot
tags:
- Self Storage
- Marketplace
- Storage Unit Listings
- Lead Generation
- Reservations
- Partner Integration
- Data Feed
- Storable
- Site Link
- storEDGE
website: https://www.sparefoot.com/
---
