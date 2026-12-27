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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Reve creative AI platform
  name: Reve API
  slug: reve-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.reve.com/
- group: agent
  href: https://artifacts.apis.io/reve/well-known/reve-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reve-well-known.yml
- group: other
  href: https://artifacts.apis.io/reve/hosts/reve-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reve-hosts.yml
- group: build
  href: https://artifacts.apis.io/reve/packages/reve-packages.yml
  title: ''
  type: SDKs
  url: packages/reve-packages.yml
- group: build
  href: https://artifacts.apis.io/reve/packages/reve-packages.yml
  title: ''
  type: Packages
  url: packages/reve-packages.yml
- group: auth
  href: https://artifacts.apis.io/reve/security/reve-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reve-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reve/security/reve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reve.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.reve.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.reve.com/
coverage:
  checked: '2026-12-24'
  detail: Main site returns a JavaScript shell with no machine‑readable API spec
  evidence:
  - status: 200
    url: https://reve.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Reve is a creative AI platform that enables users to generate, edit, and design images, videos, and other visual content using advanced machine learning models. The service offers a web‑based interface for exploring ideas, a suite of tools for model training and inference, and a blog that showcases use‑cases, tutorials, and product updates. Reve positions itself as a collaborative space for designers, marketers, and developers to bring visual concepts to life quickly and at scale.
layout: provider
modified: '2026-12-20'
name: Reve
nav: Providers
network: true
overview: 'Reve is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative, Design, Image Generation, and Video Generation.


  Reve''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 17.9
      score: 11.6
      weight: 0.15
    base: 11.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reve Domain Security
  slug: reve-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Reve Trust Center
  slug: reve-trust-center
  summary_line: SOC 2
slug: reve
tags:
- Artificial Intelligence
- Creative
- Design
- Image Generation
- Video Generation
website: https://reve.com
---
