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
- group: company
  title: ''
  type: Website
  url: https://www.turbineone.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TurbineOne
- group: company
  title: ''
  type: Blog
  url: https://www.turbineone.com/company/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.turbineone.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turbineone.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.turbineone.com/legal/terms-conditions
- group: auth
  href: https://artifacts.apis.io/turbineone/security/turbineone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbineone-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/turbineone/terms/turbineone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/turbineone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/turbineone/privacy/turbineone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turbineone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/turbineone/eligibility/turbineone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/turbineone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/turbineone/ai-preferences/turbineone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/turbineone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/turbineone/data-license/turbineone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/turbineone-data-license.yml
created: '2026-07-17'
description: TurbineOne builds a frontline AI/ML platform that turns raw sensor data into real-time detection, classification, and targeting at the edge for defense and national-security missions. Its product suite spans Frontline Perception (edge computer vision on live sensor feeds), Frontline Command, Frontline Autonomy, a Model Hub for managing and deploying ML models, and EdgeWorks, a program that brings warfighters, mission teams, and engineers together to develop and validate mission capabilities for contested, disconnected environments. The company was founded on expertise in artificial intelligence, mesh networking, and sensing technology, and positions its work as "Responsible AI for our nation's heroes." It is backed by Bessemer Venture Partners. TurbineOne publishes no public developer API, SDK, or documentation surface; this profile captures its public identity, GitHub organization, and a live domain-security probe.
image: https://cdn.prod.website-files.com/69f94a0425fe30a00ea5e46b/69f990beea049aca680a6c11_82816e379c9b4dc31fe342ac854eb402_logo.svg
layout: provider
modified: '2026-07-21'
name: TurbineOne
nav: Providers
network: true
overview: 'TurbineOne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Defense, Edge AI, and Computer Vision.


  TurbineOne''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 4.8
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turbineone/turbineone-2026-09-02T164530.png
security:
- kind: domain-security
  name: TurbineOne Domain Security
  slug: turbineone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turbineone
tags:
- Company
- Artificial Intelligence
- Defense
- Edge AI
- Computer Vision
- Machine Learning
- National Security
- Autonomy
website: https://www.turbineone.com/
---
