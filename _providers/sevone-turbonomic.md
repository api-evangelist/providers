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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sevone-turbonomic/security/sevone-turbonomic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sevone-turbonomic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sevone-turbonomic/security/sevone-turbonomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sevone-turbonomic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sevone.com
- group: company
  title: ''
  type: Website
  url: https://www.turbonomic.com
- group: docs
  title: IBM SevOne NPM Documentation
  type: Documentation
  url: https://www.ibm.com/docs/en/sevone-npm
- group: docs
  title: IBM Turbonomic Documentation
  type: Documentation
  url: https://www.ibm.com/docs/en/tarm
- group: operate
  title: IBM AIOps Community
  type: Support
  url: https://community.ibm.com/community/user/aiops/communities/community-home?CommunityKey=turbonomic
- group: agent
  href: https://artifacts.apis.io/sevone-turbonomic/llms/sevone-turbonomic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sevone-turbonomic-llms.txt
created: '2026-07-17'
description: 'SevOne and Turbonomic are enterprise IT operations products now part of IBM''s AIOps portfolio. IBM SevOne Network Performance Management (NPM) delivers real-time, multi-vendor network monitoring, flow analytics, and capacity planning across hybrid and enterprise networks. IBM Turbonomic is an application resource management (ARM) platform that continuously analyzes application demand and automates resourcing, scaling, and placement decisions across on-premises, cloud, and Kubernetes environments to assure performance while reducing cost. Both products expose REST APIs, but those APIs are hosted on the customer''s own appliance / deployment rather than on a public developer portal, so there is no public base URL or published OpenAPI to catalog: the Turbonomic REST API is served from the appliance (for example the /vmturbo/rest path with its bundled Swagger UI), and SevOne exposes the SevOne NMS API and SevOne Data Insight API from the deployed instance. Product and API reference
  documentation is published by IBM.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sevone-turbonomic.png
layout: provider
modified: '2026-07-21'
name: SevOne (Turbonomic)
nav: Providers
network: true
overview: 'SevOne (Turbonomic) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Network Monitoring, Observability, and AIOps.


  SevOne (Turbonomic)''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sevone-turbonomic/sevone-turbonomic-2026-09-02T155053.png
security:
- kind: domain-security
  name: SevOne (Turbonomic) Domain Security
  slug: sevone-turbonomic-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: SevOne (Turbonomic) Vulnerability Disclosure
  slug: sevone-turbonomic-vulnerability-disclosure
  summary_line: no policy recorded
slug: sevone-turbonomic
tags:
- Company
- AI Infrastructure
- Network Monitoring
- Observability
- AIOps
- Application Resource Management
- Cloud Cost Optimization
- Kubernetes
- IBM
website: https://www.sevone.com
---
