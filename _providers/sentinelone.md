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
    agent_skills: verified
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tenant-scoped REST API for managing agents, threats, alerts, sites, accounts, exclusions, policies, and reporting in the SentinelOne Singularity Platform. Each customer accesses the API at their own m
  name: SentinelOne Management API
  slug: management-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/sentinelone/security/sentinelone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sentinelone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sentinelone/security/sentinelone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sentinelone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sentinelone/security/sentinelone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentinelone-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sentinel-One
- group: company
  title: ''
  type: Website
  url: https://www.sentinelone.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.sentinelone.com/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentinelone.com/platform-packages/
- group: start
  title: ''
  type: Signup
  url: https://www.sentinelone.com/request-demo/
- group: operate
  title: ''
  type: Support
  url: https://www.sentinelone.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.sentinelone.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sentinelone/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentinel-one/ansible_collection_s1agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sentinel-one/ai-siem
created: '2026-05-11'
description: SentinelOne is an AI-driven extended detection and response (XDR) cloud security platform delivering autonomous endpoint protection, EDR, identity security, cloud workload protection, and threat hunting through its Singularity Platform. The Management API exposes the same operations as the web console for agents, threats, alerts, sites, accounts, exclusions, and policy management. Authentication uses tenant-issued API tokens passed in the Authorization header as `ApiToken <token>`.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sentinelone.png
layout: provider
modified: '2026-05-11'
name: SentinelOne
nav: Providers
network: true
overview: 'SentinelOne is listed with 1 API on the [APIs.io](https://apis.io/) network: Management API. Tagged areas include Security, XDR, Endpoint Detection and Response, Endpoint Security, and Threat Detection.


  SentinelOne''s developer surface includes documentation, pricing, signup flow, support, engineering blog, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sentinelone/sentinelone-2026-10-11T125755.png
security:
- kind: domain-security
  name: SentinelOne Domain Security
  slug: sentinelone-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SentinelOne Vulnerability Disclosure
  slug: sentinelone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SentinelOne Trust Center
  slug: sentinelone-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, FedRAMP, GDPR
slug: sentinelone
tags:
- Security
- XDR
- Endpoint Detection and Response
- Endpoint Security
- Threat Detection
- Incident Response
- Cloud Security
- Identity Security
- Data Pipeline
- Observability
- Telemetry
- SIEM
- OCSF
- Artificial Intelligence
website: https://www.sentinelone.com
---
