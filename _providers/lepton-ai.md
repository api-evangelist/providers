---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Managed AI platform API exposing model endpoints (HTTP server with OpenAI-compatible chat surface), dev sessions with managed GPUs, distributed training jobs, and batch processing. Endpoints are deplo
  name: NVIDIA DGX Cloud Lepton API
  slug: dgx-cloud-lepton
- baseURL: https://api.ngc.nvidia.com
  baseurl_source: declared
  description: Lepton AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Lepton AI API
  slug: lepton-ai-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/lepton-ai/a2a/lepton-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lepton-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lepton-ai/well-known/lepton-ai-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lepton-ai-developer-security.txt
- group: design
  href: https://artifacts.apis.io/lepton-ai/rules/lepton-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lepton-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lepton-ai/vocabulary/lepton-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lepton-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lepton-ai/conformance/lepton-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lepton-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lepton-ai/llms/lepton-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lepton-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/lepton-ai/well-known/lepton-ai-apps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lepton-ai-apps-security.txt
- group: agent
  href: https://artifacts.apis.io/lepton-ai/well-known/lepton-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lepton-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lepton-ai/hosts/lepton-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lepton-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/lepton-ai/integrations/lepton-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lepton-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lepton-ai/vendors/lepton-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lepton-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/lepton-ai/packages/lepton-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lepton-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lepton-ai/packages/lepton-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lepton-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nvidia.com/en-us/about-nvidia/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nvidia.com/en-us/about-nvidia/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nvidia.com/brev/getting-started/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nvidia.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.nvidia.com/blog/ai-factory/
- group: start
  title: ''
  type: Login
  url: https://login.brev.nvidia.com/signin
- group: other
  title: Nvidia
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: auth
  href: https://artifacts.apis.io/lepton-ai/security/lepton-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lepton-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leptonai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lepton-ai
- group: company
  title: ''
  type: Website
  url: https://www.nvidia.com/en-us/data-center/dgx-cloud-lepton/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.lepton.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nvidia.com/dgx-cloud/lepton/
- group: commercial
  href: https://artifacts.apis.io/lepton-ai/plans/lepton-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lepton-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lepton-ai/rate-limits/lepton-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lepton-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lepton-ai/finops/lepton-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/lepton-ai-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leptonai/leptonai
coverage:
  checked: '2026-12-18'
  detail: Documentation is publicly available but no OpenAPI or other machine‑readable contract could be found.
  evidence:
  - status: 0
    url: https://api.lepton.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Lepton AI, now part of NVIDIA, offers the DGX Cloud Lepton platform—a fully managed AI service that connects developers to global GPU compute across a federated network of cloud providers. It provides managed model endpoints with an OpenAI‑compatible chat interface, developer sessions with dedicated GPUs, distributed training jobs, and batch processing capabilities, all accessible via the Lepton dashboard.
finops:
- has_sources: true
  method: generated
  name: Lepton AI Finops
  primary_unit: ''
  service_category: AI
  slug: lepton-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lepton-ai.png
layout: provider
modified: '2026-08-21'
name: Lepton AI
nav: Providers
network: true
overview: 'Lepton AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Inference, Cloud, and GPU.


  The Lepton AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Lepton AI''s developer surface includes getting-started guide, engineering blog, documentation, and 27 more developer resources.'
plans:
- name: Lepton AI Plans Pricing
  plan_count: 1
  slug: lepton-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Lepton AI Rate Limits
  slug: lepton-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Lepton AI API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: lepton-ai-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 33.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 16.7
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 19.0
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lepton-ai/lepton-ai-2026-06-20T184428.png
security:
- kind: domain-security
  name: Lepton AI Domain Security
  slug: lepton-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lepton-ai
tags:
- Artificial Intelligence
- Machine Learning
- Inference
- Cloud
- GPU
- NVIDIA
- DGX Cloud
website: https://www.nvidia.com/en-us/data-center/dgx-cloud-lepton/
---
