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
- group: other
  href: https://artifacts.apis.io/circles/hosts/circles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circles-hosts.yml
- group: other
  href: https://artifacts.apis.io/circles/vendors/circles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circles-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circles.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/circles/security/circles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://circles.co/
- group: other
  href: https://artifacts.apis.io/circles/privacy/circles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circles-privacy-policy.yml
coverage:
  checked: '2026-10-19'
  detail: No developer documentation or API reference pages were found on the company's website.
  evidence:
  - status: 200
    url: https://circles.co/
  reason: no-developer-program
  state: none
created: '2026-10-19'
description: Circles empowers telecommunications operators worldwide to accelerate their transformation from traditional telco to AI-native techco. Through a platform of services, consulting, and talent development, Circles helps operators innovate, personalize, and modernize networks across 14 countries and 6 continents, fostering growth and leadership in the evolving telecom landscape.
image: https://cdn.prod.website-files.com/659ce1b9958d26f71fdaec7f/66d1b94ec4997d734ec6d581_Circles%20Open%20Graph-2.png
layout: provider
modified: '2026-10-19'
name: Circles
nav: Providers
network: true
overview: Circles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Artificial Intelligence, Platform, and Consulting.
random_paper: 21
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.18
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circles/circles-2026-11-03T124214.png
security:
- kind: domain-security
  name: Circles Domain Security
  slug: circles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: circles
tags:
- Company
- Telecommunications
- Artificial Intelligence
- Platform
- Consulting
website: https://circles.co/
---
