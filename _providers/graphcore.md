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
- group: auth
  href: https://artifacts.apis.io/graphcore/security/graphcore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphcore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.graphcore.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.graphcore.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.graphcore.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.graphcore.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/graphcore
- group: operate
  title: ''
  type: Support
  url: https://www.graphcore.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.graphcore.ai/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.graphcore.ai/privacy
- group: other
  title: ''
  type: Downloads
  url: https://www.graphcore.ai/downloads
- group: build
  href: https://artifacts.apis.io/graphcore/packages/graphcore-packages.yml
  title: ''
  type: Packages
  url: packages/graphcore-packages.yml
- group: build
  href: https://artifacts.apis.io/graphcore/packages/graphcore-packages.yml
  title: ''
  type: SDKs
  url: packages/graphcore-packages.yml
- group: agent
  href: https://artifacts.apis.io/graphcore/well-known/graphcore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graphcore-well-known.yml
- group: agent
  href: https://artifacts.apis.io/graphcore/llms/graphcore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphcore-llms.txt
- group: commercial
  href: https://artifacts.apis.io/graphcore/terms/graphcore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graphcore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graphcore/privacy/graphcore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graphcore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graphcore/eligibility/graphcore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graphcore-eligibility.yml
created: '2026-07-17'
description: Graphcore is a semiconductor and AI-computing company that designs the Intelligence Processing Unit (IPU), a processor purpose-built for machine intelligence workloads, along with the IPU-Machine, IPU-POD and Bow systems that scale it. Its developer surface is the Poplar SDK software stack -- Poplar, PopART (Poplar Advanced Runtime), PopTorch (a PyTorch interface for the IPU) and PopLibs -- distributed as open-source components on GitHub and as prebuilt wheels in the Poplar SDK download. Graphcore targets training and inference for deep-learning models and integrates with standard frameworks such as PyTorch, TensorFlow and ONNX. Founded in Bristol, UK, Graphcore became part of SoftBank Group in 2024. It exposes no public REST API; this profile catalogs its software developer surface. Surfaced originally as a portfolio company of Atomico, Balderton Capital and DCVC and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graphcore.png
layout: provider
modified: '2026-07-19'
name: Graphcore
nav: Providers
network: true
overview: 'Graphcore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Semiconductors, and AI Accelerators.


  Graphcore''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graphcore/graphcore-2026-07-25T220232.png
security:
- kind: domain-security
  name: Graphcore Domain Security
  slug: graphcore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: graphcore
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Semiconductors
- AI Accelerators
- Hardware
- Deep Learning
- SDK
- Developer Tools
website: https://www.graphcore.ai
---
