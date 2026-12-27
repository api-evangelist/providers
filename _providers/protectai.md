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
  - '{''url'': ''https://protectai.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.paloaltonetworks.com/ai-security/prisma-airs — a different registrable domain (protectai.com -> paloaltonetworks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Protect AI Agentic Access
  operation_count: 8
  slug: protectai-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: Commercial AI model security product that scans first- and third-party models for serialization attacks, malicious code, and supply-chain threats before they reach production. The open-source ModelSca
  name: Guardian (Model Scanning)
  slug: guardian-model-scanning
- description: 'Commercial automated red-teaming product that rigorously tests LLM and GenAI applications for vulnerabilities, jailbreaks, and policy violations. Delivered as a sales-led platform; no public REST API '
  name: Recon (Red-Teaming)
  slug: recon-red-teaming
- description: Commercial runtime security product that monitors and controls AI applications in production with deep visibility and inline threat prevention. Delivered as a sales-led platform; no public REST API su
  name: Layer (Runtime)
  slug: layer-runtime
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: The Output API from Protect AI — 2 operation(s) for output.
  name: Protect AI Output API
  slug: protectai-output-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: The Prompt API from Protect AI — 2 operation(s) for prompt.
  name: Protect AI Prompt API
  slug: protectai-prompt-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: The System API from Protect AI — 4 operation(s) for system.
  name: Protect AI System API
  slug: protectai-system-api
artifact_total: 17
collections:
- collection_type: open
  name: LLM Guard Output API
  slug: open-protectai-output-api
- collection_type: open
  name: LLM Guard Output Prompt API
  slug: open-protectai-prompt-api
- collection_type: open
  name: LLM Guard Output System API
  slug: open-protectai-system-api
- collection_type: open
  name: LLM Guard API
  slug: open-protectai
common:
- group: other
  title: Palo Alto Networks
  type: ParentCompany
  url: https://apis.io/providers/palo-alto-networks/
- group: agent
  href: https://artifacts.apis.io/protectai/agentic-access/protectai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/protectai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/protectai/security/protectai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protectai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/protectai/authentication/protectai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/protectai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/protectai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/protect-ai
- group: company
  title: ''
  type: Website
  url: https://protectai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://llm-guard.com/
- group: commercial
  href: https://artifacts.apis.io/protectai/plans/protectai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/protectai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/protectai/rate-limits/protectai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/protectai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/protectai/finops/protectai-finops.yml
  title: ''
  type: FinOps
  url: finops/protectai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://protectai.com/blog/rss.xml
created: '2026-06-20'
description: Protect AI is an AI/ML security platform (now part of Palo Alto Networks) whose products secure the AI lifecycle from model selection to runtime. Its developer surface centers on LLM Guard, an open-source Python toolkit of prompt and output scanners that ships a self-hostable REST API for real-time input/output sanitization. Commercial products - Guardian (model scanning), Recon (LLM red-teaming), and Layer (runtime protection) - are delivered through a portal under sales-led terms.
finops:
- has_sources: true
  method: generated
  name: Protect AI Finops
  primary_unit: ''
  service_category: Security
  slug: protectai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/protectai.png
layout: provider
modified: '2026-06-20'
name: Protect AI
nav: Providers
network: true
overview: 'Protect AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Output API, Prompt API, System API, and 3 more. Tagged areas include Artificial Intelligence, Machine Learning, Security, LLM, and Guardrails.


  The Protect AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Protect AI''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Protect AI Plans Pricing
  plan_count: 3
  slug: protectai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Protect AI Rate Limits
  slug: protectai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Protect AI API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: protectai-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 15.1
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.9
    developer_ergonomics: 22.1
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/protectai/protectai-2026-06-20T192215.png
security:
- kind: authentication
  name: Protect AI Authentication
  slug: protectai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Protect AI Domain Security
  slug: protectai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: protectai
tags:
- Artificial Intelligence
- Machine Learning
- Security
- LLM
- Guardrails
website: https://protectai.com/
---
