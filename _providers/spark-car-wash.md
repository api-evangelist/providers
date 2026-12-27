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
  href: https://artifacts.apis.io/spark-car-wash/security/spark-car-wash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-car-wash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkcarwash.com/
- group: company
  title: ''
  type: Blog
  url: https://sparkcarwash.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://sparkcarwash.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://sparkcarwash.com/faq-old2/
- group: start
  title: ''
  type: SignUp
  url: https://sparkcw.patheon.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkcarwash.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkcarwash.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spark-car-wash
- group: agent
  href: https://artifacts.apis.io/spark-car-wash/llms/spark-car-wash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spark-car-wash-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spark-car-wash/terms/spark-car-wash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spark-car-wash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spark-car-wash/privacy/spark-car-wash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spark-car-wash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spark-car-wash/eligibility/spark-car-wash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spark-car-wash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spark-car-wash/ai-preferences/spark-car-wash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spark-car-wash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spark-car-wash/data-license/spark-car-wash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spark-car-wash-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Spark Car Wash operates physical express-tunnel car wash sites in NJ/PA/NY and sells unlimited-wash memberships through a third-party portal at sparkcw.patheon.app; its own WordPress site 404s on every OpenAPI, GraphQL, llms.txt and /.well-known/ path, so there is no developer program or contract to profile.
  evidence:
  - status: 404
    url: https://sparkcarwash.com/openapi.json
  - status: 404
    url: https://sparkcarwash.com/graphql
  - status: 404
    url: https://sparkcarwash.com/.well-known/agent-card.json
  - status: 404
    url: https://sparkcarwash.com/llms.txt
  - status: 404
    url: https://sparkcarwash.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-28'
description: 'Spark Car Wash is an express-tunnel car wash operator running a network of high-throughput drive-thru locations across New Jersey, Pennsylvania and New York. The company pairs a conveyorized tunnel — neoglide washers, custom non-acidic cleaning formulas, high-intensity dryers, and a closed-loop water reclamation and filtration system — with self-service "Spark Park" terminals offering multi-nozzle vacuums, anti-scratch towels and automated mat cleaners. Revenue is driven by unlimited-wash memberships sold in Standard, Select and Signature tiers, with additional-vehicle discounts, alongside single-wash purchases. Membership signup and account management run on a third-party hosted portal rather than a Spark-operated application. Spark Car Wash is a physical services operator: it publishes no developer program, no public API, no SDKs and no machine-readable contract of any kind.'
image: https://sparkcarwash.com/wp-content/uploads/2023/11/SPARK-Footer-Logo.png
layout: provider
modified: '2026-08-28'
name: Spark Car Wash
nav: Providers
network: true
overview: 'Spark Car Wash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Car Wash, Automotive Services, Consumer Services, and Retail.


  Spark Car Wash''s developer surface includes engineering blog, support, FAQ, signup flow, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spark-car-wash/spark-car-wash-2026-09-02T160332.png
security:
- kind: domain-security
  name: Spark Car Wash Domain Security
  slug: spark-car-wash-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spark-car-wash
tags:
- Company
- Car Wash
- Automotive Services
- Consumer Services
- Retail
- Subscription
- Membership
- New Jersey
- United States
website: https://sparkcarwash.com/
---
