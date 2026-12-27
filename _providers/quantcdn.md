---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 2
  name: QuantCDN Agentic Access
  operation_count: 226
  slug: quantcdn-agentic-access
  summary_line: 226 operations · 123 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Pre-configured AI assistants with specific system prompts, model settings, and tool permissions
  name: QuantCDN AI Agents API
  slug: quantcdn-ai-agents-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Custom tool definitions for AI function calling
  name: QuantCDN AI Custom Tools API
  slug: quantcdn-ai-custom-tools-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: S3-backed file storage for AI workloads
  name: QuantCDN AI File Storage API
  slug: quantcdn-ai-file-storage-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: AI Filter Policies
  name: QuantCDN AI Filter Policies API
  slug: quantcdn-ai-filter-policies-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: AI Governance
  name: QuantCDN AI Governance API
  slug: quantcdn-ai-governance-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Chat inference, embeddings, and image generation services
  name: QuantCDN AI Inference API
  slug: quantcdn-ai-inference-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Foundation model listing and configuration
  name: QuantCDN AI Models API
  slug: quantcdn-ai-models-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Usage statistics and monitoring for AI services
  name: QuantCDN AI Monitoring API
  slug: quantcdn-ai-monitoring-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Durable batch processing orchestrations with pause/resume support
  name: QuantCDN AI Orchestrations API
  slug: quantcdn-ai-orchestrations-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Conversation session management for multi-turn interactions
  name: QuantCDN AI Sessions API
  slug: quantcdn-ai-sessions-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Reusable prompts, workflows, and instructions for agents
  name: QuantCDN AI Skills API
  slug: quantcdn-ai-skills-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: AI Slack Bots
  name: QuantCDN AI Slack Bots API
  slug: quantcdn-ai-slack-bots-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Multi-agent task coordination and dependency management
  name: QuantCDN AI Task Management API
  slug: quantcdn-ai-task-management-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Built-in tool listing and async tool execution polling
  name: QuantCDN AI Tools API
  slug: quantcdn-ai-tools-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: AI Usage
  name: QuantCDN AI Usage API
  slug: quantcdn-ai-usage-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Vector database collections for RAG and semantic search
  name: QuantCDN AI Vector Database API
  slug: quantcdn-ai-vector-database-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Cloud application lifecycle management
  name: QuantCDN Applications API
  slug: quantcdn-applications-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Backup and restore operations for applications
  name: QuantCDN Backup Management API
  slug: quantcdn-backup-management-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: CDN traffic metrics and analytics
  name: QuantCDN CDN Metrics API
  slug: quantcdn-cdn-metrics-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Execute commands in application containers
  name: QuantCDN Commands API
  slug: quantcdn-commands-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Docker compose configuration management
  name: QuantCDN Compose API
  slug: quantcdn-compose-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Container management and operations
  name: QuantCDN Containers API
  slug: quantcdn-containers-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Website crawler configuration and management
  name: QuantCDN Crawlers API
  slug: quantcdn-crawlers-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Scheduled website crawl operations
  name: QuantCDN CrawlerSchedules API
  slug: quantcdn-crawlerschedules-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Scheduled task management
  name: QuantCDN Cron API
  slug: quantcdn-cron-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Domain and DNS management
  name: QuantCDN Domains API
  slug: quantcdn-domains-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Application environment management and configuration
  name: QuantCDN Environments API
  slug: quantcdn-environments-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: HTTP header rule management
  name: QuantCDN Headers API
  slug: quantcdn-headers-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Key-value store operations
  name: QuantCDN KV API
  slug: quantcdn-kv-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Organization management and settings
  name: QuantCDN Organizations API
  slug: quantcdn-organizations-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Static site project management
  name: QuantCDN Projects API
  slug: quantcdn-projects-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Cache purging and invalidation
  name: QuantCDN Purge API
  slug: quantcdn-purge-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Edge rules (redirects, authentication, proxies, etc.)
  name: QuantCDN Rules API
  slug: quantcdn-rules-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Auto-scaling policies and configuration
  name: QuantCDN ScalingPolicy API
  slug: quantcdn-scalingpolicy-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: SSH key management for container access
  name: QuantCDN SSH Access API
  slug: quantcdn-ssh-access-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: API token management
  name: QuantCDN Tokens API
  slug: quantcdn-tokens-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Environment variable management
  name: QuantCDN Variables API
  slug: quantcdn-variables-api
- baseURL: https://dashboard.quantcdn.io
  baseurl_source: declared
  description: Persistent storage volume management
  name: QuantCDN Volumes API
  slug: quantcdn-volumes-api
artifact_total: 86
collections:
- collection_type: open
  name: QuantCDN AI Agents API
  slug: open-quantcdn-ai-agents-api
- collection_type: open
  name: QuantCDN AI Agents AI Custom Tools API
  slug: open-quantcdn-ai-custom-tools-api
- collection_type: open
  name: QuantCDN AI Agents AI File Storage API
  slug: open-quantcdn-ai-file-storage-api
- collection_type: open
  name: QuantCDN AI Agents AI Filter Policies API
  slug: open-quantcdn-ai-filter-policies-api
- collection_type: open
  name: QuantCDN AI Agents AI Governance API
  slug: open-quantcdn-ai-governance-api
- collection_type: open
  name: QuantCDN AI Agents AI Inference API
  slug: open-quantcdn-ai-inference-api
- collection_type: open
  name: QuantCDN AI Agents AI Models API
  slug: open-quantcdn-ai-models-api
- collection_type: open
  name: QuantCDN AI Agents AI Monitoring API
  slug: open-quantcdn-ai-monitoring-api
- collection_type: open
  name: QuantCDN AI Agents AI Orchestrations API
  slug: open-quantcdn-ai-orchestrations-api
- collection_type: open
  name: QuantCDN AI Agents AI Sessions API
  slug: open-quantcdn-ai-sessions-api
- collection_type: open
  name: QuantCDN AI Agents AI Skills API
  slug: open-quantcdn-ai-skills-api
- collection_type: open
  name: QuantCDN AI Agents AI Slack Bots API
  slug: open-quantcdn-ai-slack-bots-api
- collection_type: open
  name: QuantCDN AI Agents AI Task Management API
  slug: open-quantcdn-ai-task-management-api
- collection_type: open
  name: QuantCDN AI Agents AI Tools API
  slug: open-quantcdn-ai-tools-api
- collection_type: open
  name: QuantCDN AI Agents AI Usage API
  slug: open-quantcdn-ai-usage-api
- collection_type: open
  name: QuantCDN AI Agents AI Vector Database API
  slug: open-quantcdn-ai-vector-database-api
- collection_type: open
  name: QuantCDN AI Agents Applications API
  slug: open-quantcdn-applications-api
- collection_type: open
  name: QuantCDN AI Agents Backup Management API
  slug: open-quantcdn-backup-management-api
- collection_type: open
  name: QuantCDN AI Agents CDN Metrics API
  slug: open-quantcdn-cdn-metrics-api
- collection_type: open
  name: QuantCDN AI Agents Commands API
  slug: open-quantcdn-commands-api
- collection_type: open
  name: QuantCDN AI Agents Compose API
  slug: open-quantcdn-compose-api
- collection_type: open
  name: QuantCDN AI Agents Containers API
  slug: open-quantcdn-containers-api
- collection_type: open
  name: QuantCDN AI Agents Crawlers API
  slug: open-quantcdn-crawlers-api
- collection_type: open
  name: QuantCDN AI Agents CrawlerSchedules API
  slug: open-quantcdn-crawlerschedules-api
- collection_type: open
  name: QuantCDN AI Agents Cron API
  slug: open-quantcdn-cron-api
- collection_type: open
  name: QuantCDN AI Agents Domains API
  slug: open-quantcdn-domains-api
- collection_type: open
  name: QuantCDN AI Agents Environments API
  slug: open-quantcdn-environments-api
- collection_type: open
  name: QuantCDN AI Agents Headers API
  slug: open-quantcdn-headers-api
- collection_type: open
  name: QuantCDN AI Agents KV API
  slug: open-quantcdn-kv-api
- collection_type: open
  name: QuantCDN AI Agents Organizations API
  slug: open-quantcdn-organizations-api
- collection_type: open
  name: QuantCDN AI Agents Projects API
  slug: open-quantcdn-projects-api
- collection_type: open
  name: QuantCDN AI Agents Purge API
  slug: open-quantcdn-purge-api
- collection_type: open
  name: QuantCDN AI Agents Rules API
  slug: open-quantcdn-rules-api
- collection_type: open
  name: QuantCDN AI Agents ScalingPolicy API
  slug: open-quantcdn-scalingpolicy-api
- collection_type: open
  name: QuantCDN AI Agents SSH Access API
  slug: open-quantcdn-ssh-access-api
- collection_type: open
  name: QuantCDN AI Agents Tokens API
  slug: open-quantcdn-tokens-api
- collection_type: open
  name: QuantCDN AI Agents Variables API
  slug: open-quantcdn-variables-api
- collection_type: open
  name: QuantCDN AI Agents Volumes API
  slug: open-quantcdn-volumes-api
- collection_type: open
  name: QuantCDN API
  slug: open-quantcdn
common:
- group: commercial
  href: https://artifacts.apis.io/quantcdn/finops/quantcdn-finops.yml
  title: ''
  type: FinOps
  url: finops/quantcdn-finops.yml
- group: operate
  href: https://artifacts.apis.io/quantcdn/rate-limits/quantcdn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantcdn-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quantcdn.io/pricing
- group: commercial
  href: https://artifacts.apis.io/quantcdn/plans/quantcdn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantcdn-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/quantcdn/capabilities/quantcdn-capability-edges.yml
  title: QuantCDN Business Capability Map
  type: CapabilityMap
  url: capabilities/quantcdn-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quantcdn/agentic-access/quantcdn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quantcdn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quantcdn/security/quantcdn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quantcdn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quantcdn/security/quantcdn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantcdn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quantcdn/authentication/quantcdn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantcdn-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantcdn
- group: company
  title: ''
  type: Website
  url: https://www.quantcdn.io/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quantcdn.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantcdn
- group: build
  title: ''
  type: Integrations
  url: https://www.quantcdn.io/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.quantcdn.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/quantcdn/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/quantcdn/quantcode-e2e-large
created: '2025-02-12'
description: QuantCDN is an edge delivery, static site hosting, and cloud applications platform that lets teams generate, host, and maintain static and dynamic versions of their websites with a global CDN, WAF, edge functions, key-value storage, AI inference, and DNS management.
finops:
- has_sources: true
  method: derived
  name: QuantCDN Finops
  primary_unit: instance
  service_category: ''
  slug: quantcdn-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quantcdn.png
layout: provider
modified: '2026-05-19'
name: QuantCDN
nav: Providers
network: true
overview: 'QuantCDN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including AI Agents API, AI Custom Tools API, AI File Storage API, and 35 more. Tagged areas include CDN, Edge, Static Hosting, JAMstack, and DNS.


  The QuantCDN catalog on APIs.io includes 1 Spectral governance ruleset.


  QuantCDN''s developer surface includes pricing, authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: QuantCDN Plans Pricing
  plan_count: 8
  slug: quantcdn-plans-pricing
- name: QuantCDN Price Estimates
  plan_count: 0
  slug: quantcdn-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: QuantCDN Rate Limits
  slug: quantcdn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: QuantCDN API Rules
  rule_count: 61
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 14
  slug: quantcdn-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 44.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 64.4
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/quantcdn/quantcdn-2026-06-20T192409.png
security:
- kind: authentication
  name: QuantCDN Authentication
  slug: quantcdn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: QuantCDN Domain Security
  slug: quantcdn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: QuantCDN Vulnerability Disclosure
  slug: quantcdn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: quantcdn
tags:
- CDN
- Edge
- Static Hosting
- JAMstack
- DNS
- WAF
- Edge Computing
- Key-Value Storage
- Inference
website: https://www.quantcdn.io/home
---
