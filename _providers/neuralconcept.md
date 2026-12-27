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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-first engineering platform API (no public machine-readable contract found).
  name: Neural Concept API
  slug: neural-concept-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neuralconcept/llms/neuralconcept-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuralconcept-llms.txt
- group: agent
  href: https://artifacts.apis.io/neuralconcept/well-known/neuralconcept-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuralconcept-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuralconcept/hosts/neuralconcept-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuralconcept-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.neuralconcept.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neuralconcept.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neuralconcept.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.neuralconcept.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://www.neuralconcept.com/get-started
- group: auth
  href: https://artifacts.apis.io/neuralconcept/security/neuralconcept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuralconcept-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neuralconcept.com
coverage:
  checked: '2026-12-16'
  detail: Provider's docs are public but no machine‑readable spec for Neural Concept's API was found.
  evidence:
  - status: 200
    url: https://ai-gateway.neuralconcept.com/openapi.json
  - status: 200
    url: https://www.neuralconcept.com/get-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Neural Concept is an AI‑first engineering platform that builds engineering intelligence to accelerate the design of complex physical products. Founded in 2019 from a leading AI research lab in Switzerland, the company offers a platform that integrates AI‑driven design, simulation, and optimization for industries such as automotive, aerospace, energy, and semiconductor equipment. It aims to bend the curve of hardware innovation by providing tools for engineers to create better products faster, supporting use cases from cars and aircraft to fusion reactors and quantum computers.
image: https://www.neuralconcept.com/media/neural-concept-og.jpg
layout: provider
modified: '2026-12-16'
name: Neural Concept
nav: Providers
network: true
overview: 'Neural Concept is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Platform, and Design.


  Neural Concept''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neural Concept Domain Security
  slug: neuralconcept-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuralconcept
tags:
- Company
- Artificial Intelligence
- Engineering
- Platform
- Design
- Simulation
website: https://www.neuralconcept.com
---
