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
- group: auth
  href: https://artifacts.apis.io/spothopper/security/spothopper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spothopper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spothopperapp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spothopperapp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.spothopperapp.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spothopperapp.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spothopperapp.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpotHopperLLC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spothopper/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/spothopperapp/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/spothopper_official/
- group: agent
  href: https://artifacts.apis.io/spothopper/llms/spothopper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spothopper-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spothopper/plans/spothopper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spothopper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spothopper/rate-limits/spothopper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spothopper-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spothopper/terms/spothopper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spothopper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spothopper/privacy/spothopper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spothopper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spothopper/eligibility/spothopper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spothopper-eligibility.yml
coverage:
  checked: '2026-08-29'
  detail: 'SpotHopper ships its restaurant marketing platform only as an end-user product — its own FAQ says guests are linked out to OpenTable, Yelp and UberEats with "no integrations needed" — and there is no developer page, API reference or spec on any host it controls: www.spothopperapp.com and api.spotapps.co (which, despite the "api." label, resolves to the same 34.194.50.185 marketing application) answer every spec path with the 171,924-byte single-page-application homepage, while /api returns a hard 404.'
  evidence:
  - status: 404
    url: https://www.spothopperapp.com/api
  - status: 404
    url: https://api.spotapps.co/api/v1
  - status: 200
    url: https://api.spotapps.co/openapi.json
  - status: 200
    url: https://www.spothopperapp.com/developers
  - status: 200
    url: https://www.spothopperapp.com/faq
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: SpotHopper is a Milwaukee, Wisconsin based restaurant marketing and web technology company, founded in 2015, selling an all-in-one, AI-assisted platform to independent restaurants and multi-location restaurant groups. The platform bundles restaurant website design and hosting (customer sites are served from the spotapps.co domain), SEO and Google Business Profile syncing, menu / specials / event publishing, automated social posting to Facebook and Instagram, email and SMS campaigns, review generation and reputation management, and link-outs to reservation and ordering partners such as OpenTable, Yelp and UberEats. The company markets itself as powering more than 20,000 restaurants. As of the 2026-08-29 enrichment probe SpotHopper publishes no developer portal, no API reference, and no machine-readable API contract on any host it controls.
image: https://spothopper-static.s3.us-east-1.amazonaws.com/assets/landing-page/meta-default.jpg
layout: provider
modified: '2026-08-29'
name: SpotHopper
nav: Providers
network: true
overview: 'SpotHopper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Marketing, and Websites.


  SpotHopper''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: SpotHopper Plans Pricing
  plan_count: 0
  slug: spothopper-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: SpotHopper Rate Limits
  slug: spothopper-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spothopper/spothopper-2026-09-02T160552.png
security:
- kind: domain-security
  name: SpotHopper Domain Security
  slug: spothopper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spothopper
tags:
- Company
- Restaurant
- Hospitality
- Marketing
- Websites
- SEO
- Reviews
- Social Media
- Email Marketing
- SMS
- Small Business
website: https://www.spothopperapp.com/
---
