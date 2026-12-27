---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sedai is an AI-driven autonomous cloud optimization platform using reinforcement learning to continuously adjust resources in real-time.
  name: Sedai
  slug: sedai
artifact_total: 7
asyncapis:
- description: ''
  name: Sedai Webhooks
  slug: sedai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/sedai/plans/sedai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sedai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sedai/rate-limits/sedai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sedai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sedai/finops/sedai-finops.yml
  title: ''
  type: FinOps
  url: finops/sedai-finops.yml
- group: auth
  href: https://artifacts.apis.io/sedai/security/sedai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sedai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sedai
- group: company
  title: ''
  type: Website
  url: https://sedai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sedai.io/
- group: build
  title: ''
  type: Integrations
  url: https://sedai.io/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://sedai.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://sedai.io/blog
- group: build
  href: https://artifacts.apis.io/sedai/packages/sedai-packages.yml
  title: ''
  type: Packages
  url: packages/sedai-packages.yml
- group: build
  href: https://artifacts.apis.io/sedai/packages/sedai-packages.yml
  title: ''
  type: SDKs
  url: packages/sedai-packages.yml
- group: design
  href: https://artifacts.apis.io/sedai/conformance/sedai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sedai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sedai/conformance/sedai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sedai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sedai/llms/sedai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sedai-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SedaiEngineering
- group: commercial
  title: ''
  type: Pricing
  url: https://sedai.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.sedai.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sedai.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sedai.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://sedai.io/contact
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sedai_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@sedaicloud
- group: commercial
  href: https://artifacts.apis.io/sedai/terms/sedai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sedai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sedai/privacy/sedai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sedai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sedai/eligibility/sedai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sedai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sedai/data-license/sedai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sedai-data-license.yml
created: '2026-03-27'
description: 'Sedai is an autonomous cloud and AI optimization platform. It continuously analyzes application behavior — traffic, resource utilization, latency and errors — and then adjusts cloud configuration in real time to cut cost, improve performance and protect availability, across Kubernetes, VMs, serverless, storage, databases, GPUs and AI agent workloads on AWS, Azure and GCP. It operates in three modes: Datapilot (observe only), Copilot (human approves each change) and Autopilot (fully autonomous). Sedai exposes a tenant-scoped platform API at https://{tenant}.sedai.app reached through first-party Python and TypeScript SDKs, a Terraform provider and a Helm chart for its in-cluster Smart Agent, but publishes no OpenAPI and no public API reference on its documentation site.'
finops:
- has_sources: true
  method: derived
  name: Sedai Finops
  primary_unit: ''
  service_category: ''
  slug: sedai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sedai.png
layout: provider
modified: '2026-08-29'
name: Sedai
nav: Providers
network: true
overview: 'Sedai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Optimization, FinOps, Kubernetes, Cloud Cost Management, and Autonomous Operations.


  The Sedai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sedai''s developer surface includes documentation, engineering blog, pricing, signup flow, support, YouTube channel, and 21 more developer resources.'
plans:
- name: Sedai Plans Pricing
  plan_count: 0
  slug: sedai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Sedai Rate Limits
  slug: sedai-rate-limits
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 44.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.73
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 45.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sedai/sedai-2026-06-20T193631.png
security:
- kind: authentication
  name: Sedai Authentication
  slug: sedai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sedai Domain Security
  slug: sedai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sedai
tags:
- Cloud Optimization
- FinOps
- Kubernetes
- Cloud Cost Management
- Autonomous Operations
- Observability
- Artificial Intelligence
- DevOps
website: https://sedai.io/
---
