---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  href: https://artifacts.apis.io/viralgains/security/viralgains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viralgains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viralgains.com
- group: company
  title: ''
  type: Blog
  url: https://www.viralgains.com/resources/press-blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viralgains.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viralgains.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.viralgains.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ViralGains
- group: build
  href: https://artifacts.apis.io/viralgains/packages/viralgains-packages.yml
  title: ''
  type: Packages
  url: packages/viralgains-packages.yml
- group: agent
  href: https://artifacts.apis.io/viralgains/llms/viralgains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viralgains-llms.txt
- group: design
  href: https://artifacts.apis.io/viralgains/conformance/viralgains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viralgains-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.viralgains.com/ccpa-compliance/
- group: commercial
  href: https://artifacts.apis.io/viralgains/plans/viralgains-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viralgains-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/viralgains/rate-limits/viralgains-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viralgains-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/viralgains/terms/viralgains-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viralgains-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viralgains/privacy/viralgains-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viralgains-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viralgains/eligibility/viralgains-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viralgains-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/viralgains/ai-preferences/viralgains-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viralgains-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/viralgains/data-license/viralgains-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viralgains-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: ViralGains runs a WordPress marketing site and nothing else — api., developer., developers. and docs.viralgains.com are all NXDOMAIN, the 41-URL Yoast page sitemap contains no developer, API, docs or pricing page, and the FAQ routes all implementation questions to 800-501-2763 and hello@viralgains.com because media is activated through third-party DSPs and SSPs rather than a ViralGains API.
  evidence:
  - status: 0
    url: https://api.viralgains.com/
  - status: 404
    url: https://www.viralgains.com/openapi.json
  - status: 404
    url: https://www.viralgains.com/.well-known/agent-card.json
  - status: 404
    url: https://www.viralgains.com/llms.txt
  - status: 404
    url: https://www.viralgains.com/pricing
  - status: 200
    url: https://www.viralgains.com/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: ViralGains is an advertising technology platform that collects consumer feedback directly within digital ad units as zero-party data, then combines that real-time, consented consumer input with its VoiceAlike AI to build higher-quality audiences and deliver more relevant, privacy-respecting advertising for brands and agencies. The platform spans zero-party data collection, brand lift measurement, and a dedicated health and pharma offering (VG Health). ViralGains was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. As of this enrichment pass the company publishes a marketing and product website but no public developer program, API documentation, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viralgains.png
layout: provider
modified: '2026-08-12'
name: ViralGains
nav: Providers
network: true
overview: 'ViralGains is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Zero-Party Data, and Marketing.


  ViralGains'' developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: ViralGains Plans Pricing
  plan_count: 0
  slug: viralgains-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: ViralGains Rate Limits
  slug: viralgains-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    base: 16.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viralgains/viralgains-2026-09-02T165953.png
security:
- kind: domain-security
  name: ViralGains Domain Security
  slug: viralgains-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viralgains
tags:
- Company
- Advertising
- AdTech
- Zero-Party Data
- Marketing
- Brand Lift
- Consumer Insights
- Health and Pharma
website: https://viralgains.com
---
