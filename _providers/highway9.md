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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mobile Center APIs from Highway 9 Networks enable partners to integrate configuration, device management, monitoring, analytics, and operational workflows with the Virtual Mobile Cloud platform. Resou
  name: Mobile Center Streaming APIs
  slug: mobile-center-streaming-apis
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/highway9/security/highway9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highway9-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.highway9.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.highway9.com/mobile-center-streaming-apis/
- group: docs
  title: ''
  type: APIReference
  url: https://www.highway9.com/mobile-center-streaming-apis/
- group: other
  title: ''
  type: Products
  url: https://www.highway9.com/products/
- group: company
  title: ''
  type: Blog
  url: https://www.highway9.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.highway9.com/technical-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://highway9networks.freshdesk.com/support/login
- group: company
  title: ''
  type: News
  url: https://www.highway9.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highway9.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.highway9.com/end-user-license-agreement/
- group: auth
  href: https://artifacts.apis.io/highway9/authentication/highway9-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highway9-authentication.yml
- group: agent
  href: https://artifacts.apis.io/highway9/llms/highway9-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highway9-llms.txt
- group: commercial
  href: https://artifacts.apis.io/highway9/terms/highway9-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/highway9-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/highway9/privacy/highway9-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/highway9-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/highway9/eligibility/highway9-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/highway9-eligibility.yml
created: '2026-07-17'
description: Highway 9 Networks is a Silicon Valley company delivering AI Wireless Infrastructure as a Service through its Virtual Mobile/AI Cloud (VMC) platform. The platform combines a cloud control plane (Mobile Center), a distributed 5G core and edge AI services (Mobile Edge), private 5G wireless infrastructure (Mobile Network), and connected device/workload groupings (Mobile Zones) to give enterprises deterministic, ultra-reliable private mobile networks and in-building cellular coverage. It targets manufacturing and warehousing (autonomous robots, drones, logistics), higher education (AI labs and research), and energy (predictive maintenance, remote operations). The Mobile Center Streaming APIs let partners integrate configuration, device management, monitoring, analytics, and operational workflows with the platform. Founded by an ex-VMware team behind NSX/SDN, hybrid cloud, and the Telco 5G/Edge cloud platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/highway9.png
layout: provider
modified: '2026-07-19'
name: Highway9
nav: Providers
network: true
overview: 'Highway9 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, 5G, Private Mobile Networks, and Wireless.


  Highway9''s developer surface includes documentation, API reference, engineering blog, support, product news, authentication, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 20.4
      score: 14.0
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highway9/highway9-2026-07-25T221213.png
security:
- kind: authentication
  name: Highway9 Authentication
  slug: highway9-authentication
  summary_line: apiKey/mutualTLS · 2 schemes
- kind: domain-security
  name: Highway9 Domain Security
  slug: highway9-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highway9
tags:
- Company
- Networking
- 5G
- Private Mobile Networks
- Wireless
- Edge Computing
- Cloud
- IoT
- Telecommunications
- Enterprise Connectivity
website: https://www.highway9.com
---
