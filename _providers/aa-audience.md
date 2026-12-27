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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aa-audience/security/aa-audience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aa-audience-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aa-audience/plans/aa-audience-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aa-audience-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aa-audience/llms/aa-audience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aa-audience-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aaaudi.com
coverage:
  checked: '2026-08-12'
  detail: AA Audience ships no software to integrate with - the whole product is delivered through third-party DSPs and DMPs, and its five-page S3-hosted marketing site (homepage unchanged since March 2018) has no developer page, no docs, no spec at any path, and a Login link that is a dead href="#" button on a page with no form.
  evidence:
  - status: 200
    url: https://aaaudi.com/
  - status: 403
    url: https://aaaudi.com/openapi.json
  - status: 403
    url: https://aaaudi.com/.well-known/agent-card.json
  - status: 403
    url: https://aaaudi.com/llms.txt
  - status: 0
    url: https://docs.aaaudi.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AA Audience is an adtech and data company that estimates a mobile user's credit score from their online activity using proprietary machine learning models. It collects data from partner mobile apps and ad networks, analyzes it, and connects with popular DSPs and DMPs so its clients - banks, credit card companies, and financial services firms - can target audiences interested in credit cards, loans, and financial services with guaranteed ROI. Publishers integrate a JavaScript header-bidding tag to enrich their bid stream; advertisers buy segments into their own DMP or as a DealID for their DSP, from a stated floor of $1 CPM. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network. No public API, developer portal, documentation, specification, SDK, or public repository was found during enrichment - the site is five static HTML pages served from an S3 bucket whose homepage has not changed since March 2018, and the Login link in the navigation is a
  dead button on a page with no form.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aa-audience.png
layout: provider
modified: '2026-08-12'
name: AA Audience
nav: Providers
network: true
overview: AA Audience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Data, Machine Learning, and Credit Scoring.
plans:
- name: AA Audience Plans Pricing
  plan_count: 0
  slug: aa-audience-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aa-audience/aa-audience-2026-07-25T181314.png
security:
- kind: domain-security
  name: AA Audience Domain Security
  slug: aa-audience-domain-security
  summary_line: TLSv1.3
slug: aa-audience
tags:
- Company
- Advertising
- Data
- Machine Learning
- Credit Scoring
- Financial Services
- Audience Targeting
- AdTech
website: https://aaaudi.com
---
