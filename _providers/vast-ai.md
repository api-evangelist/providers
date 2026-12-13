---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: Vast.ai Agentic Access
  operation_count: 89
  slug: vast-ai-agentic-access
  summary_line: 89 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Vast.ai REST API is the control plane for the GPU marketplace. It supports searching offers across hosts, renting and managing instances, configuring machines and templates, attaching persistent v
  name: Vast.ai REST API
  slug: rest-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Accounts API from Vast.ai — 13 operation(s) for accounts.
  name: Vast.ai Accounts API
  slug: vast-ai-accounts-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Billing API from Vast.ai — 4 operation(s) for billing.
  name: Vast.ai Billing API
  slug: vast-ai-billing-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Instances API from Vast.ai — 14 operation(s) for instances.
  name: Vast.ai Instances API
  slug: vast-ai-instances-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Machines API from Vast.ai — 10 operation(s) for machines.
  name: Vast.ai Machines API
  slug: vast-ai-machines-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Network Volumes API from Vast.ai — 4 operation(s) for network volumes.
  name: Vast.ai Network Volumes API
  slug: vast-ai-network-volumes-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Search API from Vast.ai — 3 operation(s) for search.
  name: Vast.ai Search API
  slug: vast-ai-search-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Serverless API from Vast.ai — 9 operation(s) for serverless.
  name: Vast.ai Serverless API
  slug: vast-ai-serverless-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Team API from Vast.ai — 9 operation(s) for team.
  name: Vast.ai Team API
  slug: vast-ai-team-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Templates API from Vast.ai — 1 operation(s) for templates.
  name: Vast.ai Templates API
  slug: vast-ai-templates-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Volumes API from Vast.ai — 4 operation(s) for volumes.
  name: Vast.ai Volumes API
  slug: vast-ai-volumes-api
artifact_total: 39
collections:
- collection_type: open
  name: Vast.ai Accounts API
  slug: open-vast-ai-accounts-api
- collection_type: open
  name: Vast.ai Accounts Billing API
  slug: open-vast-ai-billing-api
- collection_type: open
  name: Vast.ai Accounts Instances API
  slug: open-vast-ai-instances-api
- collection_type: open
  name: Vast.ai Accounts Machines API
  slug: open-vast-ai-machines-api
- collection_type: open
  name: Vast.ai Accounts Network Volumes API
  slug: open-vast-ai-network-volumes-api
- collection_type: open
  name: Vast.ai Accounts Search API
  slug: open-vast-ai-search-api
- collection_type: open
  name: Vast.ai Accounts Serverless API
  slug: open-vast-ai-serverless-api
- collection_type: open
  name: Vast.ai Accounts Team API
  slug: open-vast-ai-team-api
- collection_type: open
  name: Vast.ai Accounts Templates API
  slug: open-vast-ai-templates-api
- collection_type: open
  name: Vast.ai Accounts Volumes API
  slug: open-vast-ai-volumes-api
- collection_type: open
  name: Vast.ai API
  slug: open-vast-ai
common:
- group: operate
  href: https://artifacts.apis.io/vast-ai/rate-limits/vast-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vast-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vast-ai/finops/vast-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/vast-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/vast-ai/plans/vast-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vast-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/capabilities/vast-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/vast-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vast-ai/agentic-access/vast-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vast-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vast-ai/security/vast-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vast-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vast-ai/security/vast-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vast-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vast-ai/authentication/vast-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vast-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vast.ai
- group: other
  title: ''
  type: Developer
  url: https://docs.vast.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vast.ai
- group: start
  title: ''
  type: Portal
  url: https://cloud.vast.ai
- group: start
  title: ''
  type: Signup
  url: https://cloud.vast.ai/create
- group: start
  title: ''
  type: Login
  url: https://cloud.vast.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://vast.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://vast.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vast.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vast.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://vast.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vast-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vast-ai
- group: build
  title: ''
  type: CLI
  url: https://github.com/vast-ai/vast-cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vast-ai/vast-sdk
- group: build
  title: ''
  type: Examples
  url: https://github.com/vast-ai/base-image
- group: other
  title: ''
  type: GPUs
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.vast.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/vast-ai/terms/vast-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vast-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/privacy/vast-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vast-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/compliance/vast-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vast-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/eligibility/vast-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vast-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vast-ai/ai-preferences/vast-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vast-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vast-ai/data-license/vast-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vast-ai-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vast-ai/vast-claude-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vast-ai/vast-codex-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vast-ai/vast-cursor-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://vast.ai/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Vast.ai is a decentralized GPU marketplace that matches buyers with 40+ datacenters and individual hosts renting out NVIDIA GPUs at market prices. It exposes a REST API, Python SDK, and vastai CLI for searching GPU offers, renting instances, attaching persistent volumes, and running serverless workloads across 68+ GPU types including H100, H200, B200, A100, and consumer RTX cards.
features:
- description: Market-driven matching of buyers with 40+ datacenters and individual hosts across 68+ GPU types.
  name: GPU Marketplace
- description: Per-second-billed GPU rentals with guaranteed uptime, with no minimum hours.
  name: On-Demand Instances
- description: Fault-tolerant workloads priced 50%+ cheaper than on-demand with potential preemption.
  name: Interruptible Instances
- description: Up to 50% discounts on 1, 3, or 6-month commitments for stable workloads.
  name: Reserved Capacity
- description: Serverless GPU workers built on the pyworker agent for autoscaling inference.
  name: Serverless Endpoints
- description: Pre-configured instance templates for fast launching of common workloads.
  name: Templates
finops:
- has_sources: true
  method: derived
  name: Vast.ai Finops
  primary_unit: ''
  service_category: ''
  slug: vast-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vast-ai.png
integrations:
- description: Bring-your-own Docker image support across all rental instances.
  name: Docker
- description: Direct SSH access to rented instances for development and orchestration.
  name: SSH
layout: provider
mcp_servers:
- description: Remote MCP server at docs.vast.ai over HTTP; 3 tools listed.
  name: Vast.ai MCP Server
  slug: vast-ai
modified: '2026-05-23'
name: Vast.ai
nav: Providers
network: true
overview: 'Vast.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Billing API, Instances API, and 8 more. Tagged areas include Artificial Intelligence, Cloud, Compute, GPU, and Machine Learning.


  The Vast.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Vast.ai''s developer surface includes authentication, documentation, developer portal, signup flow, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Vast.ai Plans Pricing
  plan_count: 3
  slug: vast-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Vast.ai Rate Limits
  slug: vast-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Vast.ai API Rules
  rule_count: 63
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 12
  slug: vast-ai-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 30
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 87.2
    contract_governance: 13.6
    contract_quality: 70.1
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vast-ai/vast-ai-2026-06-20T200827.png
security:
- kind: authentication
  name: Vast.ai Authentication
  slug: vast-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Vast.ai Domain Security
  slug: vast-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vast.ai Trust Center
  slug: vast-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: vast-ai
tags:
- Artificial Intelligence
- Cloud
- Compute
- GPU
- Machine Learning
- Marketplace
- Serverless
website: https://vast.ai
---
