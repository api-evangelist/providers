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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/marley-spoon/security/marley-spoon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marley-spoon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/marley-spoon/well-known/marley-spoon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marley-spoon-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://marleyspoon.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marleyspoon
- group: operate
  title: ''
  type: Support
  url: https://support.marleyspoon.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://marleyspoon.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://marleyspoon.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marleyspoon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marleyspoon.com/privacy
- group: commercial
  href: https://artifacts.apis.io/marley-spoon/terms/marley-spoon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marley-spoon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marley-spoon/privacy/marley-spoon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marley-spoon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marley-spoon/eligibility/marley-spoon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marley-spoon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/marley-spoon/data-license/marley-spoon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marley-spoon-data-license.yml
created: '2026-07-17'
description: 'Marley Spoon is a direct-to-consumer meal-kit and grocery company that delivers weekly recipe boxes with pre-portioned ingredients to households, operating the Marley Spoon and Dinnerly brands across markets in the United States, Australia, and Europe. It runs a consumer web and mobile storefront for menu selection, subscription management, and delivery; there is no public developer portal, API documentation, or partner API program. The company''s public GitHub organization hosts only a few internal Ruby infrastructure forks (no client SDKs or specs). Enrichment surfaced no API surface: no /.well-known discovery documents, no security.txt, and no llms.txt. This profile was added to the API Evangelist network as a VC-portfolio lead and remains a company stub with security/identity signals probed rather than an active API provider.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marley-spoon.png
layout: provider
modified: '2026-07-20'
name: Marley Spoon
nav: Providers
network: true
overview: 'Marley Spoon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Kit, Food Delivery, Direct to Consumer, and Grocery.


  Marley Spoon''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.3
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
screenshot: https://apis.io/screenshots/marley-spoon/marley-spoon-2026-07-25T230244.png
security:
- kind: domain-security
  name: Marley Spoon Domain Security
  slug: marley-spoon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marley-spoon
tags:
- Company
- Meal Kit
- Food Delivery
- Direct to Consumer
- Grocery
- Subscription
- E-Commerce
- Consumer
website: https://marleyspoon.com
---
