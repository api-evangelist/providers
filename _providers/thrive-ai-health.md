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
- description: API documentation hosted on the provider's help site.
  name: Thrive AI Health API
  slug: thrive-ai-health-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thrive-ai-health/llms/thrive-ai-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thrive-ai-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/thrive-ai-health/well-known/thrive-ai-health-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thrive-ai-health-help-security.txt
- group: agent
  href: https://artifacts.apis.io/thrive-ai-health/well-known/thrive-ai-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thrive-ai-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/thrive-ai-health/hosts/thrive-ai-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thrive-ai-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/thrive-ai-health/vendors/thrive-ai-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thrive-ai-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thriveaihealth.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.thriveaihealth.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thriveaihealth.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.thriveaihealth.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.thriveaihealth.com/en/articles/11648681-creating-your-account-and-profile-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.thriveaihealth.com/
- group: auth
  href: https://artifacts.apis.io/thrive-ai-health/security/thrive-ai-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrive-ai-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thriveaihealth.com
coverage:
  checked: '2026-12-18'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://help.thriveaihealth.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Thrive AI Health provides an AI‑powered personal health coach that unifies data from wearables, health apps and wellness sources into a single, adaptive program. Users can set goals, track activity, nutrition, sleep and stress, and receive real‑time guidance and chat support from the AI coach. The platform offers free onboarding, integrates with popular devices, and aims to empower individuals to improve their health outcomes through personalized, data‑driven insights.
image: https://cdn.prod.website-files.com/6776d3d9ecd929e7c8292f18/686ded51ff19168ec35df477_opengraph.jpg
layout: provider
modified: '2026-12-17'
name: Thrive AI Health
nav: Providers
network: true
overview: 'Thrive AI Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Sleep, Stress Management, and Motivational Interviewing.


  Thrive AI Health''s developer surface includes support, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thrive AI Health Domain Security
  slug: thrive-ai-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thrive-ai-health
tags:
- Nutrition
- Sleep
- Stress Management
- Motivational Interviewing
website: https://thriveaihealth.com
---
