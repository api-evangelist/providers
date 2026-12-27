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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/linum/hosts/linum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linum-hosts.yml
- group: build
  href: https://artifacts.apis.io/linum/integrations/linum-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linum/vendors/linum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linum-vendors.yml
- group: build
  href: https://artifacts.apis.io/linum/packages/linum-packages.yml
  title: ''
  type: SDKs
  url: packages/linum-packages.yml
- group: build
  href: https://artifacts.apis.io/linum/packages/linum-packages.yml
  title: ''
  type: Packages
  url: packages/linum-packages.yml
- group: auth
  href: https://artifacts.apis.io/linum/security/linum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linum.ai/
- group: company
  title: ''
  type: About
  url: https://www.linum.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.linum.ai/field-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Linum-AI
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/Linum-AI
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/linuminc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linum.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linum.ai/privacy
created: '2026-12-23'
description: Linum, Inc. is a San Francisco research lab, backed by Y Combinator, that trains generative text-to-video and text-to-image models from scratch, with the goal of making animation accessible to anyone with a story. It publishes open model weights (Linum v2, Apache 2.0) on Hugging Face and research write-ups in its Field Notes. No public developer API is documented on its site.
image: https://linum.ai/icon.png
layout: provider
modified: '2026-12-23'
name: Linum
nav: Providers
network: true
overview: 'Linum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Open Models.


  Linum''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Linum Plans Pricing
  plan_count: 0
  slug: linum-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Linum Rate Limits
  slug: linum-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 10.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Linum Domain Security
  slug: linum-domain-security
  summary_line: TLSv1.3 · HSTS
slug: linum
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Open Models
- Machine Learning
- Animation
website: https://www.linum.ai/
---
