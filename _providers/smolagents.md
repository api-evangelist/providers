---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The core smolagents Python library providing CodeAgent and ToolCallingAgent classes for building AI agents that write Python code or structured JSON to call tools and orchestrate multi-agent systems. '
  name: smolagents Python Library
  slug: smolagents-python-library
artifact_total: 7
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/huggingface/smolagents/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/huggingface/smolagents/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/huggingface/smolagents/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/huggingface/smolagents/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/huggingface/smolagents/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/smolagents/security/smolagents-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smolagents-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smolagents/security/smolagents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smolagents-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huggingface.co/smolagents
- group: docs
  title: ''
  type: Documentation
  url: https://huggingface.co/docs/smolagents/en/index
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huggingface
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/huggingface/smolagents
- group: company
  title: ''
  type: Blog
  url: https://huggingface.co/blog/smolagents
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/huggingface/smolagents/releases
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/smolagents/
- group: commercial
  title: ''
  type: Pricing
  url: https://huggingface.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.huggingface.co
- group: other
  title: ''
  type: X
  url: https://x.com/huggingface
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/huggingface
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/smolagents/refs/heads/main/plans/smolagents-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/smolagents/refs/heads/main/rate-limits/smolagents-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/smolagents/refs/heads/main/finops/smolagents-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://huggingface.co/blog/feed.xml
- group: company
  title: ''
  type: Blog
  url: https://raw.githubusercontent.com/api-evangelist/smolagents/refs/heads/main/blogs/blogs.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/smolagents/refs/heads/main/json-ld/smolagents-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/smolagents/terms/smolagents-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smolagents-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/smolagents/data-license/smolagents-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smolagents-data-license.yml
created: '2026-06-12'
description: 'smolagents is an open-source Python library developed by Hugging Face that enables developers to build and run powerful AI agents with minimal code. The library provides two primary agent paradigms: CodeAgent, which writes actions as Python code snippets for maximum expressiveness and composability, and ToolCallingAgent, which uses structured JSON for reliable and safe tool interactions. smolagents is model-agnostic, supporting Hugging Face Inference Providers, local Transformers, Ollama, LiteLLM (100+ LLMs), Azure OpenAI, Amazon Bedrock, and MLX models. Hub integration allows teams to share and load agents and tools as Gradio Spaces, and multi-agent orchestration enables hierarchical systems where manager agents coordinate specialized sub-agents.'
finops:
- has_sources: false
  method: generated
  name: smolagents Finops
  primary_unit: ''
  service_category: ''
  slug: smolagents-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smolagents.png
jsonld:
- class_count: 3
  name: Smolagents Context
  property_count: 13
  slug: smolagents-context
layout: provider
modified: '2026-06-12'
name: smolagents
nav: Providers
network: true
overview: 'smolagents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Multi-Agent, Python, Code Generation, and LLM.


  The smolagents catalog on APIs.io includes 1 JSON-LD context.


  smolagents'' developer surface includes documentation, engineering blog, changelog, pricing, and 22 more developer resources.'
plans:
- name: smolagents Plans Pricing
  plan_count: 5
  slug: smolagents-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 21
  name: smolagents Rate Limits
  slug: smolagents-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: base
      contribution: 7.76
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 22.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smolagents/smolagents-2026-06-20T194059.png
security:
- kind: domain-security
  name: smolagents Domain Security
  slug: smolagents-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: smolagents Vulnerability Disclosure
  slug: smolagents-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: smolagents
tags:
- AI Agents
- Multi-Agent
- Python
- Code Generation
- LLM
- Hugging Face
- Open Source
- Machine Learning
website: https://huggingface.co/smolagents
---
