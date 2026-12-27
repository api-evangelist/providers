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
api_count: 1
apis:
- description: Vymo's enterprise platform API, used by banks, insurers and asset managers to push leads into Vymo, sync users and hierarchies, read activity and engagement records, and connect Vymo to CRM and core s
  name: Vymo Platform API
  slug: vymo-platform-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/vymo/security/vymo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vymo-domain-security.yml
- group: build
  href: https://artifacts.apis.io/vymo/packages/vymo-packages.yml
  title: ''
  type: Packages
  url: packages/vymo-packages.yml
- group: agent
  href: https://artifacts.apis.io/vymo/llms/vymo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vymo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vymo/plans/vymo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vymo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vymo/rate-limits/vymo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vymo-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.vymo.com
- group: company
  title: ''
  type: Blog
  url: https://vymo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://vymo.com/resources/
- group: operate
  title: ''
  type: HelpCenter
  url: https://getvymo.com/help-and-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vymo-Inc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vymo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vymo.com/privacy/
- group: other
  href: https://artifacts.apis.io/vymo/privacy/vymo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vymo-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: Vymo's API reference is hosted on a private Read the Docs Business site at docs.getvymo.com, which serves anonymous requests a "Log in to view this documentation" page and 302s them to app.readthedocs.com/accounts/login/, while the API host app.lms.getvymo.com returns {"authentication_error":"unauthorized"} on every path.
  evidence:
  - status: 200
    url: https://docs.getvymo.com/en/latest/
  - status: 200
    url: https://app.lms.getvymo.com/openapi.json
  - status: 404
    url: https://getvymo.com/developers
  - note: soft-404 HTML shell, not a document
    status: 200
    url: https://www.vymo.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Vymo is a sales-engagement and distribution-management platform for financial institutions — banks, insurers, and asset managers — helping field sales and collections teams manage leads, allocate and prioritize activities, and capture engagement in a mobile-first app. It layers AI-driven nudges, activity capture, and analytics on top of CRM and core systems, and integrates with existing enterprise ecosystems. Vymo does not publish a self-serve public developer API or documentation portal; its integrations are delivered through enterprise/partner connections. Backed by Emergence Capital and headquartered in Sunnyvale, California.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vymo.png
layout: provider
modified: '2026-08-13'
name: Vymo
nav: Providers
network: true
overview: 'Vymo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Tech, Sales Engagement, Financial Services, and Insurance.


  Vymo''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Vymo Plans Pricing
  plan_count: 0
  slug: vymo-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Vymo Rate Limits
  slug: vymo-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vymo/vymo-2026-09-02T170342.png
security:
- kind: domain-security
  name: Vymo Domain Security
  slug: vymo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vymo
tags:
- Company
- Sales Tech
- Sales Engagement
- Financial Services
- Insurance
- Distribution Management
- CRM
- Collection
website: https://www.vymo.com
---
