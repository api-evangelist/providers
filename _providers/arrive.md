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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/arrive/llms/arrive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arrive-llms.txt
- group: agent
  href: https://artifacts.apis.io/arrive/well-known/arrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/arrive/hosts/arrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrive/vendors/arrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrive-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://arrive.com/en/newsroom
- group: company
  title: ''
  type: Blog
  url: https://arrive.com/en/newsroom/blog/white-paper
- group: docs
  title: ''
  type: Documentation
  url: https://developer.arrive.com/
- group: auth
  href: https://artifacts.apis.io/arrive/security/arrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arrive.com
- group: operate
  title: ''
  type: Support
  url: https://arrive.com/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arrive.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arrive.com/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/arrive/terms/arrive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arrive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arrive/privacy/arrive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arrive/eligibility/arrive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arrive-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arrive/data-license/arrive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arrive-data-license.yml
coverage:
  checked: '2026-09-26'
  detail: Access to the developer documentation requires a login, preventing retrieval of the OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.arrive.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-09-26'
description: Arrive provides smart mobility solutions for cities, helping operators, decision‑makers and businesses improve urban transportation through smarter parking, public transit integration, and fleet management. Their platform enables cities to reduce congestion, enhance user experience, and optimize mobility services, delivering data‑driven insights and seamless payment experiences across parking operators and transport providers.
image: https://a.storyblok.com/f/333594/4500x3000/2568baf1c1/22-square_05-article.png/m/1200x630/filters:quality(75)
layout: provider
modified: '2026-09-26'
name: Arrive
nav: Providers
network: true
overview: 'Arrive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobility, Smart Cities, Parking, Transportation, and Software-as-a-Service.


  Arrive''s developer surface includes engineering blog, documentation, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arrive/arrive-2026-10-11T100349.png
security:
- kind: domain-security
  name: Arrive Domain Security
  slug: arrive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arrive
tags:
- Mobility
- Smart Cities
- Parking
- Transportation
- Software-as-a-Service
- Company
website: https://arrive.com
---
