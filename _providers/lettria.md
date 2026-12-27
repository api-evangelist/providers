---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/lettria/plans/lettria-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lettria-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lettria/hosts/lettria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lettria-hosts.yml
- group: other
  href: https://artifacts.apis.io/lettria/vendors/lettria-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lettria-vendors.yml
- group: build
  href: https://artifacts.apis.io/lettria/packages/lettria-packages.yml
  title: ''
  type: SDKs
  url: packages/lettria-packages.yml
- group: build
  href: https://artifacts.apis.io/lettria/packages/lettria-packages.yml
  title: ''
  type: Packages
  url: packages/lettria-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lettria.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.lettria.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lettria.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lettria.com/pricing-lettria
- group: other
  title: ''
  type: Leadership
  url: https://www.lettria.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.lettria.com/blog
- group: auth
  href: https://artifacts.apis.io/lettria/security/lettria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lettria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lettria.com/
- group: other
  title: ''
  type: x-coverage
  url: https://lettria.com/
- group: other
  href: https://artifacts.apis.io/lettria/privacy/lettria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lettria-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://lettria.com/
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: Lettria provides advanced natural language processing APIs that extract semantic information from French text. Their services include entity extraction, sentiment analysis, relationship detection, and text classification, enabling developers to build intelligent applications such as chatbots, content moderation tools, and data analytics platforms. Lettria’s platform is designed for scalability and offers both RESTful endpoints and SDKs for multiple programming languages, supporting high-volume processing with robust performance and compliance with data privacy standards.
image: https://cdn.prod.website-files.com/62e2b9ca46af9a61f6c19666/6a8db0c2a467ff2069fe16d4_Capture%20d%27%C3%A9cran%202026-08-25%20171137.png
layout: provider
modified: '2026-10-20'
name: Lettria
nav: Providers
network: true
overview: 'Lettria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Natural Language Processing, Artificial Intelligence, Text Analysis, and French.


  Lettria''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Lettria Plans Pricing
  plan_count: 3
  slug: lettria-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lettria/lettria-2026-11-03T134821.png
security:
- kind: domain-security
  name: Lettria Domain Security
  slug: lettria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lettria
tags:
- Company
- Natural Language Processing
- Artificial Intelligence
- Text Analysis
- French
website: https://lettria.com/
---
