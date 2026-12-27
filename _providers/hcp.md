---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HashiCorp Cloud Platform Agentic Access
  operation_count: 9
  slug: hcp-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 9
apis:
- description: The HCP Packer API provides programmatic access to manage image buckets, channels, and iterations, enabling automated image pipelines and golden image management across cloud providers.
  name: HCP Packer API
  slug: hcp-packer
- description: The HCP Consul API enables management of HCP Consul clusters, including provisioning, scaling, and federation for service networking and service mesh deployments.
  name: HCP Consul API
  slug: hcp-consul
- description: The HCP Boundary API provides programmatic access to identity-based secure remote access for managing users, hosts, sessions, and access policies in HashiCorp Cloud Platform Boundary.
  name: HCP Boundary API
  slug: hcp-boundary
- description: The HCP Waypoint API enables programmatic management of application templates, add-ons, and deployment workflows for delivering golden patterns to developer teams.
  name: HCP Waypoint API
  slug: hcp-waypoint
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: declared
  description: HCP Vault Secrets applications
  name: HashiCorp Cloud Platform Apps API
  slug: hcp-apps-api
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: declared
  description: Gateway pools
  name: HashiCorp Cloud Platform Gateway API
  slug: hcp-gateway-api
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: declared
  description: External integrations
  name: HashiCorp Cloud Platform Integrations API
  slug: hcp-integrations-api
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: declared
  description: Static and rotating secrets
  name: HashiCorp Cloud Platform Secrets API
  slug: hcp-secrets-api
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: declared
  description: Secret synchronization
  name: HashiCorp Cloud Platform Sync API
  slug: hcp-sync-api
artifact_total: 22
collections:
- collection_type: open
  name: HCP Vault Secrets Apps API
  slug: open-hcp-apps-api
- collection_type: open
  name: HCP Vault Secrets Apps Gateway API
  slug: open-hcp-gateway-api
- collection_type: open
  name: HCP Vault Secrets Apps Integrations API
  slug: open-hcp-integrations-api
- collection_type: open
  name: HCP Vault Apps Secrets API
  slug: open-hcp-secrets-api
- collection_type: open
  name: HCP Vault Secrets Apps Sync API
  slug: open-hcp-sync-api
- collection_type: open
  name: HCP Vault Secrets API
  slug: open-hcp
common:
- group: commercial
  href: https://artifacts.apis.io/hcp/plans/hcp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hcp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hcp/rate-limits/hcp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hcp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hcp/finops/hcp-finops.yml
  title: ''
  type: FinOps
  url: finops/hcp-finops.yml
- group: other
  href: https://artifacts.apis.io/hcp/capabilities/hcp-capability-edges.yml
  title: HashiCorp Cloud Platform Business Capability Map
  type: CapabilityMap
  url: capabilities/hcp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hcp/agentic-access/hcp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hcp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hcp/security/hcp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hcp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hcp/authentication/hcp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hcp-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashicorp
- group: company
  title: ''
  type: Website
  url: https://cloud.hashicorp.com
- group: other
  title: ''
  type: Developer
  url: https://developer.hashicorp.com/hcp
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hashicorp.com/hcp/docs
- group: docs
  title: ''
  type: API Documentation
  url: https://developer.hashicorp.com/hcp/api-docs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hashicorp.com
- group: company
  title: ''
  type: Blog
  url: https://www.hashicorp.com/en/blog/feed.xml
created: '2024-12-03'
description: HashiCorp Cloud Platform (HCP) is a fully managed platform for HashiCorp products including Vault, Consul, Packer, Boundary, Waypoint, and Terraform. HCP provides a unified set of APIs for managing infrastructure, secrets, service networking, and image pipelines across cloud and on-premises environments.
finops:
- has_sources: true
  method: generated
  name: HashiCorp Cloud Platform Finops
  primary_unit: managed-resource / cluster-hour
  service_category: Cloud / Managed Infrastructure Services
  slug: hcp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hcp.png
layout: provider
modified: '2026-05-19'
name: HashiCorp Cloud Platform
nav: Providers
network: true
overview: 'HashiCorp Cloud Platform is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Apps API, Gateway API, Integrations API, and 6 more. Tagged areas include Cloud, Infrastructure, DevOps, Secrets Management, and Service Networking.


  The HashiCorp Cloud Platform catalog on APIs.io includes 1 Spectral governance ruleset.


  HashiCorp Cloud Platform''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: HashiCorp Cloud Platform Plans Pricing
  plan_count: 6
  slug: hcp-plans-pricing
press:
- date: ''
  title: Charter HCP Announces Direct Investment Focus on ...
  url: https://www.heraldnews.com/press-release/story/111082/charter-hcp-announces-direct-investment-focus-on-financial-services-and-ai-guardrail-startups/
- date: ''
  title: Press
  url: https://www.impiricus.com/press/
- date: ''
  title: Designing Omnichannel Strategies to Drive HCP Behavior ...
  url: https://www.viz.ai/blog/designing-omnichannel-strategies-to-drive-hcp-behavior-change
- date: ''
  title: Charter HCP Announces Direct Investment Focus on Financial ...
  url: https://www.siskiyoudaily.com/press-release/story/25796/charter-hcp-announces-direct-investment-focus-on-financial-services-and-ai-guardrail-startups/
- date: ''
  title: Charter HCP Announces Direct Investment Focus on ...
  url: https://www.jacksonville.com/press-release/story/990353/charter-hcp-announces-direct-investment-focus-on-financial-services-and-ai-guardrail-startups/
random_paper: 35
rate_limits:
- limit_count: 4
  name: HashiCorp Cloud Platform Rate Limits
  slug: hcp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: HashiCorp Cloud Platform API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: hcp-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hcp/hcp-2026-06-20T182554.png
security:
- kind: authentication
  name: HashiCorp Cloud Platform Authentication
  slug: hcp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HashiCorp Cloud Platform Domain Security
  slug: hcp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hcp
tags:
- Cloud
- Infrastructure
- DevOps
- Secrets Management
- Service Networking
- Fortune 1000
website: https://cloud.hashicorp.com
---
