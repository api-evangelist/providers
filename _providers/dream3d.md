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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/dream3d/llms/dream3d-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dream3d-llms.txt
- group: other
  href: https://artifacts.apis.io/dream3d/a2a/dream3d-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dream3d-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dream3d/well-known/dream3d-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dream3d-well-known.yml
- group: other
  href: https://artifacts.apis.io/dream3d/hosts/dream3d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dream3d-hosts.yml
- group: other
  href: https://artifacts.apis.io/dream3d/vendors/dream3d-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dream3d-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dream3d/security/dream3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dream3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dream3d.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dream3d.com/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dream3d.com/quickstart
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.dream3d.com/llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://hkqvoariw92.typeform.com/signup
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/CKQUXfazUp
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/dream_3_d
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/dream3d/jobs
created: '2026-12-15'
description: 'Dream3D, Inc. is a New York City software startup, founded in 2022 and backed by Y Combinator, that describes itself as a team of researchers building foundation models that transform data into interactive simulations ("frontier AI models"). Its documented product is a browser-based 3D scene editor and renderer: users create projects, remix existing renders or start from a blank scene, upload their own 3D models, use an asset library, apply styles and generate assets with text-to-3D, then render the scene from a chosen camera angle. The public documentation covers the product UI; no public API reference is published.'
image: https://mintcdn.com/dream3d/v5bcUPZPA8ka7x7w/logos/dream3d-black-solid.svg
layout: provider
modified: '2026-12-15'
name: Dream3D
nav: Providers
network: true
overview: 'Dream3D is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Foundation Models, 3D Rendering, and Text-to-3D.


  Dream3D''s developer surface includes documentation, getting-started guide, signup flow, and 11 more developer resources.'
plans:
- name: Dream3D Plans Pricing
  plan_count: 0
  slug: dream3d-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Dream3D Rate Limits
  slug: dream3d-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 17.9
      score: 2.6
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dream3D Domain Security
  slug: dream3d-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dream3d
tags:
- Company
- Artificial Intelligence
- Foundation Models
- 3D Rendering
- Text-to-3D
- Simulation
- Generative AI
website: https://dream3d.com
---
