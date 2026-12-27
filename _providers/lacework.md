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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing alerts, events, policies, queries, resources, datasources, integrations, and compliance reports in a Lacework FortiCNAPP tenant. Authentication uses bearer access tokens obtained
  name: Lacework FortiCNAPP API v2
  slug: rest-api-v2
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/lacework/security/lacework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lacework-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lacework
- group: company
  title: ''
  type: Website
  url: https://www.lacework.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fortinet.com/product/lacework-forticnapp
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.fortinet.com/document/lacework-forticnapp/latest/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lacework.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.lacework.com/request-trial/
- group: start
  title: ''
  type: Login
  url: https://login.lacework.net
- group: operate
  title: ''
  type: Support
  url: https://support.lacework.com
- group: company
  title: ''
  type: Blog
  url: https://www.lacework.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lacework
- group: build
  title: ''
  type: CLI
  url: https://github.com/lacework/go-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lacework/forticnapp-llm-plugins
created: '2026-05-11'
description: Lacework (now Lacework FortiCNAPP under Fortinet) is a cloud-native application protection platform (CNAPP) that delivers vulnerability management, compliance, threat detection, posture management, and workload protection across AWS, Azure, GCP, Kubernetes, and containers. The platform uses behavioral analytics and machine learning on telemetry to surface anomalies without per-rule tuning. The Lacework FortiCNAPP REST API uses bearer-token authentication to manage policies, events, alerts, resources, queries, and integrations programmatically.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lacework.png
layout: provider
modified: '2026-05-11'
name: Lacework FortiCNAPP
nav: Providers
network: true
overview: 'Lacework FortiCNAPP is listed with 1 API on the [APIs.io](https://apis.io/) network: API v2. Tagged areas include Cloud Security, CNAPP, Compliance, Threat Detection, and Vulnerability Management.


  Lacework FortiCNAPP''s developer surface includes documentation, pricing, signup flow, support, engineering blog, CLI, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 26.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.83
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 47.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 25.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lacework/lacework-2026-06-20T184242.png
security:
- kind: domain-security
  name: Lacework FortiCNAPP Domain Security
  slug: lacework-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lacework
tags:
- Cloud Security
- CNAPP
- Compliance
- Threat Detection
- Vulnerability Management
- Kubernetes
- Container Security
website: https://www.lacework.com
---
