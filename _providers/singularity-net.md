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
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SingularityNET Agentic Access
  operation_count: 9
  slug: singularity-net-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- description: 'The SingularityNET AI Marketplace REST API provides service discovery, organization management, and metadata access for the decentralized AI network. Allows consumers to browse available AI services, '
  name: SingularityNET Marketplace API
  slug: singularitynet-marketplace-api
- baseURL: https://services.singularitynet.io
  baseurl_source: declared
  description: Payment channel management for service access
  name: SingularityNET Channels API
  slug: singularity-net-channels-api
- baseURL: https://services.singularitynet.io
  baseurl_source: declared
  description: AI service provider organization management
  name: SingularityNET Organizations API
  slug: singularity-net-organizations-api
- baseURL: https://services.singularitynet.io
  baseurl_source: declared
  description: Service endpoint group management
  name: SingularityNET Service Groups API
  slug: singularity-net-service-groups-api
- baseURL: https://services.singularitynet.io
  baseurl_source: declared
  description: AI service discovery and metadata
  name: SingularityNET Services API
  slug: singularity-net-services-api
artifact_total: 21
collections:
- collection_type: open
  name: SingularityNET Marketplace Channels API
  slug: open-singularity-net-channels-api
- collection_type: open
  name: SingularityNET Marketplace Channels Organizations API
  slug: open-singularity-net-organizations-api
- collection_type: open
  name: SingularityNET Marketplace Channels Service Groups API
  slug: open-singularity-net-service-groups-api
- collection_type: open
  name: SingularityNET Marketplace Channels Services API
  slug: open-singularity-net-services-api
- collection_type: open
  name: SingularityNET Marketplace API
  slug: open-singularitynet-marketplace
common:
- group: commercial
  href: https://artifacts.apis.io/singularity-net/plans/singularity-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singularity-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/singularity-net/rate-limits/singularity-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/singularity-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/singularity-net/finops/singularity-net-finops.yml
  title: ''
  type: FinOps
  url: finops/singularity-net-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.singularitynet.io/
- group: agent
  href: https://artifacts.apis.io/singularity-net/agentic-access/singularity-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/singularity-net-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/singularity-net/security/singularity-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singularity-net-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.singularitynet.io/feed
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/singularitynet
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/singnet
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.singularitynet.io
- group: docs
  title: ''
  type: Documentation
  url: https://dev.singularitynet.io/docs/products/DecentralizedAIPlatform/
- group: other
  title: ''
  type: AIMarketplace
  url: https://marketplace.singularitynet.io
- group: other
  title: ''
  type: Whitepaper
  url: https://public.singularitynet.io/whitepaper.pdf
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/singnet/snet-sdk-python
- group: build
  title: ''
  type: DaemonGitHub
  url: https://github.com/singnet/snet-daemon
- group: commercial
  title: ''
  type: TermsOfService
  url: https://singularitynet.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://singularitynet.io/privacy-policy
created: '2026-05-02'
description: SingularityNET is a decentralized AI services marketplace built on blockchain. Developers can publish AI services to the network and consumers can access them using the ASI (FET) token. The platform uses a daemon (snetd) that exposes AI applications as gRPC APIs accessible through the SingularityNET Network, with a REST API for marketplace interaction and service discovery.
examples:
- key_count: 4
  name: Singularitynet List Services Example
  slug: singularitynet-list-services-example
finops:
- has_sources: false
  method: generated
  name: SingularityNET Finops
  primary_unit: request
  service_category: API
  slug: singularity-net-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/singularity-net.png
json_schemas:
- name: SingularityNET Service
  property_count: 12
  slug: singularitynet-service
json_structures:
- name: Singularitynet Service Structure
  property_count: 0
  slug: singularitynet-service-structure
jsonld:
- class_count: 33
  name: Singularitynet Context
  property_count: 0
  slug: singularitynet-context
layout: provider
modified: '2026-05-02'
name: SingularityNET
nav: Providers
network: true
overview: 'SingularityNET publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Channels API, Organizations API, Service Groups API, and 2 more. Tagged areas include Artificial Intelligence, Blockchain, Decentralized AI, AI Marketplace, and Web3.


  The SingularityNET catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SingularityNET''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
plans:
- name: SingularityNET Plans Pricing
  plan_count: 3
  slug: singularity-net-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: SingularityNET Rate Limits
  slug: singularity-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SingularityNET — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: singularity-net-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: SingularityNET — singularitynet rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: singularitynet-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/singularity-net/singularity-net-2026-06-20T193947.png
security:
- kind: domain-security
  name: SingularityNET Domain Security
  slug: singularity-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: singularity-net
tags:
- Artificial Intelligence
- Blockchain
- Decentralized AI
- AI Marketplace
- Web3
website: https://www.singularitynet.io/
---
