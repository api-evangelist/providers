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
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/stuffthatworks/security/stuffthatworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stuffthatworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stuffthatworks.health/
- group: company
  title: ''
  type: Blog
  url: https://www.stuffthatworks.health/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.stuffthatworks.health/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stuffthatworks.health/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stuffthatworks.health/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/stuffthatworks/terms/stuffthatworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stuffthatworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stuffthatworks/privacy/stuffthatworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stuffthatworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stuffthatworks/eligibility/stuffthatworks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stuffthatworks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stuffthatworks/ai-preferences/stuffthatworks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stuffthatworks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stuffthatworks/data-license/stuffthatworks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stuffthatworks-data-license.yml
created: '2026-07-17'
description: StuffThatWorks is a community-driven health research platform where patients with chronic conditions share their real-world experiences to figure out, together, which treatments work best. Members complete structured surveys about their diagnoses, symptoms, and treatment outcomes, and the platform applies collective-intelligence and machine-learning models to turn thousands of patient reports into comparative, condition-by-condition treatment rankings across hundreds of chronic illnesses such as fibromyalgia, IBS, migraine, PCOS, and endometriosis. Founded in 2018 and headquartered in Tel Aviv, StuffThatWorks is backed by Bessemer Venture Partners. The consumer product is delivered as a web and mobile (PWA / Capacitor) application; probing the public domain surfaced no public developer API, SDK, OpenAPI, or developer portal at this time — only the SPA's private backend under /api/.
image: https://www.stuffthatworks.health/blog/wp-content/uploads/2020/06/favicon-310-300x300.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.stuffthatworks.health over HTTP.
  name: StuffThatWorks MCP Server
  slug: stuffthatworks
modified: '2026-07-21'
name: StuffThatWorks
nav: Providers
network: true
overview: 'StuffThatWorks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Patient Community, and Chronic Conditions.


  StuffThatWorks'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stuffthatworks/stuffthatworks-2026-09-02T161040.png
security:
- kind: domain-security
  name: StuffThatWorks Domain Security
  slug: stuffthatworks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stuffthatworks
tags:
- Company
- Healthcare
- Health
- Patient Community
- Chronic Conditions
- Crowdsourcing
- Medical Research
- Collective Intelligence
website: https://www.stuffthatworks.health/
---
