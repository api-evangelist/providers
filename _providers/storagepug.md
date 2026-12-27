---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - tag:No Public API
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/storagepug/security/storagepug-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storagepug-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storagepug.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/storagepug
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.storagepug.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.storagepug.com/blog/tag/api-integration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/storagepug
- group: commercial
  href: https://artifacts.apis.io/storagepug/plans/storagepug-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storagepug-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.storagepug.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/storagepug/llms/storagepug-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storagepug-llms.txt
- group: operate
  href: https://artifacts.apis.io/storagepug/rate-limits/storagepug-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storagepug-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.storagepug.com/partnership
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storagepug.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storagepug.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.storagepug.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.storagepug.com/contact
- group: company
  title: ''
  type: About
  url: https://www.storagepug.com/about
- group: commercial
  href: https://artifacts.apis.io/storagepug/terms/storagepug-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/storagepug-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/storagepug/privacy/storagepug-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/storagepug-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/storagepug/eligibility/storagepug-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/storagepug-eligibility.yml
coverage:
  checked: '2026-08-14'
  detail: StoragePug sells self-storage websites and the Insights dashboard as an end-user product only - the live backend at api.storagepug.com answers every path with a custom application 404 and serves no spec, no /.well-known/ document and no docs, and the whole 130-article help center indexed by its own llms.txt is operator-facing with no developer or API section.
  evidence:
  - status: 404
    url: https://api.storagepug.com/openapi.json
  - status: 404
    url: https://api.storagepug.com/graphql
  - status: 404
    url: https://www.storagepug.com/developers
  - status: 404
    url: https://www.storagepug.com/.well-known/agent-card.json
  - status: 200
    url: https://help.storagepug.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-03'
description: 'StoragePug builds marketing websites, online rental/reservation flows, and lead-management dashboards for self-storage facility operators. StoragePug has no public, self-service developer portal, no published REST/GraphQL API reference, and no OpenAPI specification of its own. Its documented programmatic surface runs the other direction: StoragePug is a licensed integration partner that consumes property-management-system APIs - primarily SiteLink''s API, with additional PMS partners such as CallPotential and OpenTech Alliance/StorageTreasures - to pull unit rates, availability, and tenant data into the facility websites it builds, and to push back online rentals, reservations, and payments. No webhook system, API key management screen, or Zapier app for StoragePug itself was found. Contract discovery on 2026-08-14 did find a live first-party backend host, api.storagepug.com, which serves the Insights dashboard at app.storagepug.com; it is undocumented, publishes no OpenAPI,
  GraphQL, MCP or /.well-known/ document, and is not offered to third-party developers. This entry is documented as a stub because there is no public API to catalog.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storagepug.png
layout: provider
modified: '2026-08-14'
name: StoragePug
nav: Providers
network: true
overview: 'StoragePug is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Self Storage, Marketing Websites, Lead Generation, Property Management Software, and SiteLink Integration.


  StoragePug''s developer surface includes documentation, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: StoragePug Plans Pricing
  plan_count: 4
  slug: storagepug-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: StoragePug Rate Limits
  slug: storagepug-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.2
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
screenshot: https://apis.io/screenshots/storagepug/storagepug-2026-09-02T160925.png
security:
- kind: domain-security
  name: StoragePug Domain Security
  slug: storagepug-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storagepug
tags:
- Self Storage
- Marketing Websites
- Lead Generation
- Property Management Software
- SiteLink Integration
website: https://www.storagepug.com
---
