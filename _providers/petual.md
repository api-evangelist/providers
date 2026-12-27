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
  href: https://artifacts.apis.io/petual/security/petual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://petual.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petual.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petual.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://petual.com/contact
- group: other
  href: https://artifacts.apis.io/petual/privacy/petual-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/petual-privacy-policy.yml
created: '2026-07-17'
description: Petual is a direct-to-consumer pet wellness brand offering functional soft chews for dogs. The company sells six formulas — Thrive (daily longevity), Steady (calm & stress), Nourish (digestive & gut health), Soothe (skin & allergy), Spring (mobility & joint), and Lean (healthy weight & metabolism) — each an apothecary-style canister of 90 chews (9.5 oz) positioned as a daily ritual for a longer, healthier canine life. Backed by a16z and Cowboy Ventures. Petual publishes a consumer storefront only — no public API, developer portal, documentation, SDKs, OpenAPI, well-known discovery, or agent surface was found. This profile tracks the company as a network lead and will be enriched if and when a developer program appears.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petual.png
layout: provider
modified: '2026-07-20'
name: Petual
nav: Providers
network: true
overview: 'Petual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Health and Wellness, Direct to Consumer, and E-Commerce.


  Petual''s developer surface includes support and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petual/petual-2026-09-02T151122.png
security:
- kind: domain-security
  name: Petual Domain Security
  slug: petual-domain-security
  summary_line: TLSv1.3 · DMARC
slug: petual
tags:
- Company
- Pet Care
- Health and Wellness
- Direct to Consumer
- E-Commerce
- Consumer
- Supplements
- Dogs
website: https://petual.com
---
