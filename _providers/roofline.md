---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
- group: company
  title: ''
  type: Website
  url: https://www.roofline.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.roofline.ai/news
- group: operate
  title: ''
  type: Support
  url: https://www.roofline.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.roofline.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RooflineAI
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roofline.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/roofline/llms/roofline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roofline-llms.txt
- group: build
  href: https://artifacts.apis.io/roofline/packages/roofline-packages.yml
  title: ''
  type: Packages
  url: packages/roofline-packages.yml
- group: commercial
  href: https://artifacts.apis.io/roofline/plans/roofline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roofline-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/roofline/security/roofline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roofline-domain-security.yml
- group: other
  href: https://artifacts.apis.io/roofline/privacy/roofline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roofline-privacy-policy.yml
coverage:
  checked: '2026-08-17'
  detail: All three Roofline products — SDK, Runtime and Performance Dashboard — end at the same sentence, "Just reach out through our Contact Us form", and the only "view docs" link on those pages resolves to github.com/RooflineAI, an org whose own profile README disclaims its repos as "not a Roofline AI product".
  evidence:
  - status: 200
    url: https://www.roofline.ai/product-sdk
  - status: 200
    url: https://www.roofline.ai/contact-us
  - status: 404
    url: https://www.roofline.ai/pricing
  - status: 404
    url: https://www.roofline.ai/openapi.json
  - status: 404
    url: https://www.roofline.ai/.well-known/agent-card.json
  - status: 0
    url: https://docs.roofline.ai/
  reason: sales-gate
  state: gated
created: '2026-08-17'
description: 'Roofline (RooflineAI GmbH, Köln, Germany) is a 2024 RWTH Aachen University spin-off building a retargetable AI compiler stack for edge deployment. Its three products are an SDK that compiles models ahead of time from any framework — the product page shows a single Python call, attic.compile(model, (input,)) — a lightweight C runtime with Python bindings that executes the compiled model and orchestrates heterogeneous SoCs, and a Performance Dashboard fed by a roofbench command-line tool running nightly benchmarks across hundreds of models for latency, throughput and memory footprint. The stack is built on open-source MLIR and IREE with proprietary hardware-specific optimization on top, and targets NPUs, MCUs and heterogeneous SoCs with quantization (INT8, blocked, symmetric, asymmetric, dynamic), dynamic shapes for on-device LLMs and mixture-of-experts support. Published work includes NXP eIQ Neutron NPU LLM enablement, Vulkan 1.3 and Arm SVE support in IREE, and day-0 support
  for Liquid AI LFM2. Roofline is a strategic partner of the Edge AI Foundation and raised a seed round from Serena and First Momentum Ventures. It sells compiler licenses to hardware vendors and embedded software teams: there is no developer program, no public API, no documentation host and no registry-published package. Every product page ends at a Contact Sales form, and the only machine-readable document Roofline publishes anywhere is an llms.txt on its marketing site.'
image: https://cdn.prod.website-files.com/691c3b22c31ce2676bca90d5/691c3b22c31ce2676bca9100_roofline.svg
layout: provider
modified: '2026-08-17'
name: Roofline
nav: Providers
network: true
overview: 'Roofline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Data, Edge AI, AI Compiler, and MLIR.


  Roofline''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
plans:
- name: Roofline Plans Pricing
  plan_count: 0
  slug: roofline-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roofline/roofline-2026-09-02T154110.png
security:
- kind: domain-security
  name: Roofline Domain Security
  slug: roofline-domain-security
  summary_line: TLSv1.3 · HSTS
slug: roofline
tags:
- Company
- Ai Data
- Edge AI
- AI Compiler
- MLIR
- IREE
- Machine Learning
- Model Deployment
- Embedded
- NPU
- Quantization
- On-Device LLM
- Developer Tools
- Germany
website: https://www.roofline.ai/
---
