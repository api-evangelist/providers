---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: F5 Distributed Cloud Services Agentic Access
  operation_count: 21
  slug: f5-distributed-cloud-services-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- description: Comprehensive REST API for managing F5 Distributed Cloud Services including load balancers, WAF/WAAP policies, API security, DNS, origin pools, certificates, cloud site connectors, and observability r
  name: F5 Distributed Cloud Services API
  slug: platform-api
- baseURL: https://console.ves.volterra.io/api
  baseurl_source: declared
  description: The Config API from F5 Distributed Cloud Services — 10 operation(s) for config.
  name: F5 Distributed Cloud Services Config API
  slug: f5-distributed-cloud-services-config-api
- baseURL: https://console.ves.volterra.io/api
  baseurl_source: declared
  description: The Data API from F5 Distributed Cloud Services — 1 operation(s) for data.
  name: F5 Distributed Cloud Services Data API
  slug: f5-distributed-cloud-services-data-api
artifact_total: 11
collections:
- collection_type: open
  name: F5 Distributed Cloud Services Config API
  slug: open-f5-distributed-cloud-services-config-api
- collection_type: open
  name: F5 Distributed Cloud Services Config Data API
  slug: open-f5-distributed-cloud-services-data-api
- collection_type: open
  name: F5 Distributed Cloud Services API
  slug: open-f5-distributed-cloud-services
common:
- group: other
  href: https://artifacts.apis.io/f5-distributed-cloud-services/capabilities/f5-distributed-cloud-services-capability-edges.yml
  title: F5 Distributed Cloud Services Business Capability Map
  type: CapabilityMap
  url: capabilities/f5-distributed-cloud-services-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/f5-distributed-cloud-services/agentic-access/f5-distributed-cloud-services-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/f5-distributed-cloud-services-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/f5-distributed-cloud-services/security/f5-distributed-cloud-services-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/f5-distributed-cloud-services-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/f5-distributed-cloud-services/security/f5-distributed-cloud-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f5-distributed-cloud-services-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/f5-distributed-cloud-services/authentication/f5-distributed-cloud-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/f5-distributed-cloud-services-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/f5devcentral
- group: company
  title: ''
  type: Website
  url: https://www.f5.com/products/distributed-cloud-services
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.f5.com/docs-v2
- group: commercial
  title: ''
  type: Pricing
  url: https://www.f5.com/products/distributed-cloud-services
- group: start
  title: ''
  type: Signup
  url: https://www.f5.com/trials/distributed-cloud-services
- group: start
  title: ''
  type: Console
  url: https://console.ves.volterra.io
- group: operate
  title: ''
  type: Support
  url: https://my.f5.com/manage/s/
- group: company
  title: ''
  type: Blog
  url: https://www.f5.com/company/blog
- group: other
  href: https://artifacts.apis.io/f5-distributed-cloud-services/compliance/f5-distributed-cloud-services-compliance.yml
  title: ''
  type: Attestations
  url: compliance/f5-distributed-cloud-services-compliance.yml
created: '2026-05-11'
description: F5 Distributed Cloud Services (F5 XC) is a SaaS-based platform providing distributed multi-cloud application security, networking, and edge infrastructure including web application and API protection (WAAP), DDoS mitigation, bot defense, multi-cloud networking, DNS, load balancing, and edge compute across F5's global private backbone. The platform's REST API exposes 200+ resource types covering HTTP/TCP/UDP load balancers, security policies, certificate management, cloud connectors, and observability, authenticated via API tokens and service credentials managed in the F5 Distributed Cloud Console.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/f5-distributed-cloud-services.png
layout: provider
modified: '2026-05-11'
name: F5 Distributed Cloud Services
nav: Providers
network: true
overview: 'F5 Distributed Cloud Services publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Config API, Data API, and 1 more. Tagged areas include Application Security, Web Application Firewall, API Security, Multi-Cloud Networking, and DDoS Protection.


  The F5 Distributed Cloud Services catalog on APIs.io includes 1 Spectral governance ruleset.


  F5 Distributed Cloud Services'' developer surface includes authentication, documentation, pricing, signup flow, developer console, support, engineering blog, and 7 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: F5 Distributed Cloud Services API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: f5-distributed-cloud-services-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.67
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/f5-distributed-cloud-services/f5-distributed-cloud-services-2026-06-20T180955.png
security:
- kind: authentication
  name: F5 Distributed Cloud Services Authentication
  slug: f5-distributed-cloud-services-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: F5 Distributed Cloud Services Domain Security
  slug: f5-distributed-cloud-services-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: F5 Distributed Cloud Services Trust Center
  slug: f5-distributed-cloud-services-trust-center
  summary_line: PCI DSS, GDPR
slug: f5-distributed-cloud-services
tags:
- Application Security
- Web Application Firewall
- API Security
- Multi-Cloud Networking
- DDoS Protection
- Bot Defense
- Load Balancing
- Edge Compute
website: https://www.f5.com/products/distributed-cloud-services
---
