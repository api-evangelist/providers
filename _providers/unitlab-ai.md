---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.unitlab.ai
  baseurl_source: declared
  description: Dataset releases
  name: Unitlab AI Datasets API
  slug: unitlab-ai-datasets-api
- baseURL: https://api.unitlab.ai
  baseurl_source: declared
  description: Annotation projects
  name: Unitlab AI Projects API
  slug: unitlab-ai-projects-api
artifact_total: 11
collections:
- collection_type: open
  name: Unitlab SDK Datasets API
  slug: open-unitlab-ai-datasets-api
- collection_type: open
  name: Unitlab SDK Datasets Projects API
  slug: open-unitlab-ai-projects-api
common:
- group: commercial
  href: https://artifacts.apis.io/unitlab-ai/plans/unitlab-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unitlab-ai-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.unitlab.ai/rss/
- group: other
  href: https://artifacts.apis.io/unitlab-ai/overlays/unitlab-ai-sdk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unitlab-ai-sdk-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://unitlab.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unitlab.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.unitlab.ai/cli-python-sdk/unitlab-python-sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unitlab.ai/cli-python-sdk/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.unitlab.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://unitlab.ai/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.unitlab.ai/register
- group: start
  title: ''
  type: Login
  url: https://app.unitlab.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unitlab.ai/en/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unitlab.ai/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamunitlab
- group: auth
  href: https://artifacts.apis.io/unitlab-ai/authentication/unitlab-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unitlab-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unitlab-ai/security/unitlab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitlab-ai-domain-security.yml
- group: build
  href: https://artifacts.apis.io/unitlab-ai/packages/unitlab-ai-packages.yml
  title: ''
  type: Packages
  url: packages/unitlab-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/unitlab-ai/packages/unitlab-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/unitlab-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/unitlab-ai/cli/unitlab-ai-cli.yml
  title: ''
  type: CLI
  url: cli/unitlab-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/unitlab-ai/llms/unitlab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitlab-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/unitlab-ai/mcp/unitlab-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unitlab-ai-mcp.yml
- group: design
  href: https://artifacts.apis.io/unitlab-ai/conformance/unitlab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unitlab-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/unitlab-ai/errors/unitlab-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unitlab-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unitlab-ai/lifecycle/unitlab-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unitlab-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unitlab-ai/conventions/unitlab-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unitlab-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/unitlab-ai/data-model/unitlab-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unitlab-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/unitlab-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Unitlab AI is an enterprise multimodal data annotation platform for AI teams, providing a unified workspace to label images, video, audio, text, documents, and medical (DICOM/NIfTI) data with AI-assisted auto-labeling (including Segment Anything), human review workflows, dataset versioning and releases, and bring-your-own-model integration. Programmatic access comes through the Unitlab SDK API at api.unitlab.ai, consumed by the official `unitlab` Python SDK and CLI on PyPI, authenticated with API keys. Backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Unitlab AI Finops
  primary_unit: seat
  service_category: ''
  slug: unitlab-ai-finops
  template: false
image: https://unitlab-storage.s3.us-east-2.amazonaws.com/Logo.png
layout: provider
modified: '2026-10-06'
name: Unitlab AI
nav: Providers
network: true
overview: 'Unitlab AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Datasets API and Projects API. Tagged areas include Company, Data Annotation, Machine Learning, Computer Vision, and Datasets.


  The Unitlab AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Unitlab AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 20 more developer resources.'
plans:
- name: Unitlab AI Plans Pricing
  plan_count: 6
  slug: unitlab-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Unitlab AI API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: unitlab-ai-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 15.2
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 37.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unitlab-ai/unitlab-ai-2026-08-17T082617.png
security:
- kind: authentication
  name: Unitlab AI Authentication
  slug: unitlab-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unitlab AI Domain Security
  slug: unitlab-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Download an annotated dataset from Unitlab
  slug: unitlab-ai-download-dataset
  url: https://artifacts.apis.io/unitlab-ai/skills/unitlab-ai-download-dataset.md
- name: Upload data samples to a Unitlab annotation project
  slug: unitlab-ai-upload-project-data
  url: https://artifacts.apis.io/unitlab-ai/skills/unitlab-ai-upload-project-data.md
slug: unitlab-ai
tags:
- Company
- Data Annotation
- Machine Learning
- Computer Vision
- Datasets
- Artificial Intelligence
- Labeling
website: https://unitlab.ai
---
