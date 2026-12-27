---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- group: company
  title: ''
  type: Blog
  url: https://www.getspiffy.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.getspiffy.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/get-spiffy/security/get-spiffy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/get-spiffy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getspiffy.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.getspiffy.com/
- group: operate
  title: ''
  type: Support
  url: https://www.getspiffy.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getspiffy.com/spiffy-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getspiffy.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/get-spiffy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getspiffy.com/
- group: agent
  href: https://artifacts.apis.io/get-spiffy/llms/get-spiffy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/get-spiffy-llms.txt
- group: design
  href: https://artifacts.apis.io/get-spiffy/lifecycle/get-spiffy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/get-spiffy-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/get-spiffy/packages/get-spiffy-packages.yml
  title: ''
  type: Packages
  url: packages/get-spiffy-packages.yml
- group: commercial
  href: https://artifacts.apis.io/get-spiffy/plans/get-spiffy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/get-spiffy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/get-spiffy/rate-limits/get-spiffy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/get-spiffy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/get-spiffy/terms/get-spiffy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/get-spiffy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/get-spiffy/privacy/get-spiffy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/get-spiffy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/get-spiffy/eligibility/get-spiffy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/get-spiffy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/get-spiffy/ai-preferences/get-spiffy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/get-spiffy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/get-spiffy/data-license/get-spiffy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/get-spiffy-data-license.yml
coverage:
  checked: '2026-08-21'
  detail: Get Spiffy sells a turnkey dealer mobile-service program (software plus vans, devices and training) with no developer program of any kind — no developer/docs/api subdomain resolves, the company's own llms.txt enumerates every key page and names no API, and the only API that exists is the undocumented, credentialed Fleet portal backend at my.getspiffy.com/api/fleet/v1/ found in Spiffy's public JavaScript bundle, which returns 404 for every spec path.
  evidence:
  - status: 200
    url: https://www.getspiffy.com/llms.txt
  - status: 404
    url: https://my.getspiffy.com/api/fleet/v1/
  - status: 404
    url: https://my.getspiffy.com/openapi.json
  - status: 404
    url: https://www.getspiffy.com/.well-known/api-catalog
  - status: 200
    url: https://github.com/get-spiffy
  reason: no-developer-program
  state: none
created: '2026-08-21'
description: Get Spiffy, Inc. (Spiffy) is a B2B SaaS and operations company that sells a mobile service operating system to franchise car dealerships. Its core product, Mobile 360, is an enterprise platform covering scheduling, dispatch, route optimization, technician management, digital vehicle inspections, DMS integration and customer communication, sold as a turnkey program alongside van upfits, connected devices (Easy Tread, Easy Flow, Smart Tumbler) and technician training. Spiffy also runs fleet and Amazon DSP service programs, and operates a customer booking portal and a fleet portal. Founded in 2014 and headquartered in Apex, North Carolina, the company has raised more than $90M and reports over 4 million completed services, with OEM work including a Hyundai Motor America pilot. Spiffy publishes no public developer program, API reference or machine-readable specification; its Fleet portal API is an internal, credentialed surface with no published contract.
image: https://2762956.fs1.hubspotusercontent-na1.net/hubfs/2762956/Spiffy-Logo-Master.svg
layout: provider
modified: '2026-10-06'
name: Spiffy
nav: Providers
network: true
overview: 'Spiffy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Mobile Vehicle Service, Dealership Software, and Fleet Management.


  Spiffy''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Spiffy Plans Pricing
  plan_count: 0
  slug: get-spiffy-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Spiffy Rate Limits
  slug: get-spiffy-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.1
  provenance: null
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
screenshot: https://apis.io/screenshots/get-spiffy/get-spiffy-2026-09-02T145606.png
security:
- kind: domain-security
  name: Spiffy Domain Security
  slug: get-spiffy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: get-spiffy
tags:
- Company
- Automotive
- Mobile Vehicle Service
- Dealership Software
- Fleet Management
- Field Service Management
- Vehicle Inspection
- Scheduling and Dispatch
- B2B SaaS
website: https://www.getspiffy.com/
---
