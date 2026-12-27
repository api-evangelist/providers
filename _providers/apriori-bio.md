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
api_count: 1
apis:
- description: GraphQL endpoint providing access to Apriori Bio data models.
  name: Apriori Bio GraphQL API
  slug: apriori-bio-graphql-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/apriori-bio/hosts/apriori-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apriori-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/apriori-bio/vendors/apriori-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apriori-bio-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aprioribio.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://aprioribio.com/news
- group: auth
  href: https://artifacts.apis.io/apriori-bio/security/apriori-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apriori-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aprioribio.com/
- group: other
  href: https://artifacts.apis.io/apriori-bio/privacy/apriori-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apriori-bio-privacy-policy.yml
created: '2026-09-25'
description: Apriori Bio is a pioneering biotech company founded in 2020, developing AI‑enabled vaccine design platforms. Leveraging its Octavia™ platform, Apriori Bio predicts viral evolution to create prospective vaccines, aiming to stay ahead of emerging health threats. The company focuses on innovative immunology, AI/ML integration, and collaborative research to accelerate vaccine development and improve global health outcomes.
image: https://storage.googleapis.com/apriori_assets/a/large_apriori-logo-social.png
layout: provider
modified: '2026-09-25'
name: Apriori Bio
nav: Providers
network: true
overview: Apriori Bio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 37
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apriori-bio/apriori-bio-2026-10-11T100031.png
security:
- kind: domain-security
  name: Apriori Bio Domain Security
  slug: apriori-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apriori-bio
tags:
- Company
website: https://aprioribio.com/
---
