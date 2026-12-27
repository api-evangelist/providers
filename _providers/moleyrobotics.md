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
- description: API for Moley Robotics cloud services and robot control
  name: Moley Robotics API
  slug: moley-robotics-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/moleyrobotics/conformance/moleyrobotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moleyrobotics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moleyrobotics/llms/moleyrobotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moleyrobotics-llms.txt
- group: other
  href: https://artifacts.apis.io/moleyrobotics/hosts/moleyrobotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moleyrobotics-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.moley.com/news/
- group: auth
  href: https://artifacts.apis.io/moleyrobotics/security/moleyrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moleyrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moley.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.moley.com/catalog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moley.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moley.com/terms-and-conditions/
coverage:
  checked: '2026-12-16'
  detail: API spec endpoints on api.moley.com return HTTP 500/503, no OpenAPI or other machine-readable contract found.
  evidence:
  - status: 500
    url: https://api.moley.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Moley Robotics develops the world’s first fully robotic kitchen, integrating advanced AI, robotics, and cloud services to enable automated cooking experiences for residential and commercial environments. The company focuses on sustainable, high‑tech culinary solutions, offering modular robotic arms, smart appliances, and a cloud platform for recipe management, remote monitoring, and data analytics. Moley aims to transform how meals are prepared, reducing labor, waste, and cooking time while delivering consistent, high‑quality results.
layout: provider
modified: '2026-12-16'
name: Moleyrobotics
nav: Providers
network: true
overview: 'Moleyrobotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Kitchen, Artificial Intelligence, and Automation.


  Moleyrobotics'' developer surface includes documentation and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moleyrobotics Domain Security
  slug: moleyrobotics-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: moleyrobotics
tags:
- Company
- Robotics
- Kitchen
- Artificial Intelligence
- Automation
website: https://www.moley.com
---
