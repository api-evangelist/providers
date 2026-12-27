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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Odin API provides model serving capabilities via custom resources on Kubernetes.
  name: Odin API
  slug: odin-api
- description: Moreh API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Moreh API
  slug: moreh-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/moreh/rules/moreh-rules.yml
  title: ''
  type: Spectral
  url: rules/moreh-rules.yml
- group: design
  href: https://artifacts.apis.io/moreh/json-ld/moreh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moreh-context.jsonld
- group: design
  href: https://artifacts.apis.io/moreh/vocabulary/moreh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moreh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moreh/data-model/moreh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moreh-data-model.yml
- group: design
  href: https://artifacts.apis.io/moreh/conformance/moreh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moreh-conformance.yml
- group: other
  href: https://artifacts.apis.io/moreh/hosts/moreh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moreh-hosts.yml
- group: other
  href: https://artifacts.apis.io/moreh/vendors/moreh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moreh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moreh.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moreh.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://moreh.io/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moreh-io
- group: company
  title: ''
  type: Blog
  url: https://moreh.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moreh.io/docs/dev/getting-started/prerequisites/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moreh.io/
- group: auth
  href: https://artifacts.apis.io/moreh/security/moreh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moreh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moreh.io
created: '2026-12-16'
description: Moreh provides full‑stack inference software that optimizes large language model (LLM) execution across a wide range of accelerators, including AMD GPUs and Tenstorrent chips. Their platform delivers end‑to‑end solutions—from the MoAI Inference Framework and Performance Gateway to the MoAI Fabric and specialized vLLM integrations—enabling heterogeneous GPU clusters to achieve higher throughput and lower latency for AI workloads.
image: https://moreh.io/assets/default-t.png
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: moreh-post-v1-chat-completions-request
jsonld:
- class_count: 1
  name: Moreh Context
  property_count: 2
  slug: moreh-context
layout: provider
modified: '2026-12-16'
name: Moreh
nav: Providers
network: true
overview: 'Moreh is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Inference, GPU, and Open Source.


  The Moreh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moreh''s developer surface includes engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Moreh API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: moreh-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 21.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moreh Domain Security
  slug: moreh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moreh
tags:
- Company
- Artificial Intelligence
- Inference
- GPU
- Open Source
website: https://moreh.io
---
