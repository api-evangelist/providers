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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/zensors/hosts/zensors-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zensors-hosts.yml
- group: build
  href: https://artifacts.apis.io/zensors/integrations/zensors-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zensors-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zensors/vendors/zensors-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zensors-vendors.yml
- group: build
  href: https://artifacts.apis.io/zensors/packages/zensors-packages.yml
  title: ''
  type: SDKs
  url: packages/zensors-packages.yml
- group: build
  href: https://artifacts.apis.io/zensors/packages/zensors-packages.yml
  title: ''
  type: Packages
  url: packages/zensors-packages.yml
- group: auth
  href: https://artifacts.apis.io/zensors/security/zensors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zensors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zensors.com
- group: company
  title: ''
  type: Blog
  url: https://www.zensors.com/ai-resources/blog-on-innovating-cx-for-complex-physical-businesses
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zensors.com/docs/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zensors.com/docs/zensors-privacy-policy
- group: start
  title: ''
  type: Login
  url: https://zensors.live/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zensors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zensors.com/docs/zensors-privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Zensors markets a Zensors API for pushing camera analytics into BI tools and data warehouses, but its documentation space (solutions.zensors.com, an Archbee site) answers only with a magic-link login page, the docs.zensors.live and partners.zensors.com hosts named in its privacy policy do not resolve or fail TLS, and no API base URL or contract is published.
  evidence:
  - status: 200
    url: https://solutions.zensors.com/
  - status: 200
    url: https://www.zensors.com/zensors-ai-platform/features
  - status: 200
    url: https://www.zensors.com/zensors-ai-platform/how-zensors-computer-vision-works
  - status: 200
    url: https://zensors.live/
  reason: customer-only-docs
  state: gated
created: '2026-12-24'
description: 'Zensors, Inc. builds visual AI agents for real-world understanding: a spatial intelligence platform that turns existing security cameras into sensors, using computer vision and its Momenta multimodal generative AI to measure queues, wait times, occupancy and staffing for airports, retail and commercial real estate. Its site states a Zensors API lets customer data flow to BI tools and data warehouses, but the API documentation lives in a login-gated Archbee space. Backed by Y Combinator.'
image: https://cdn.prod.website-files.com/6408e28f740642481808efdf/6408e28f7406423fbc08f00a_zensors_favicon_256x256.png
layout: provider
modified: '2026-12-24'
name: Zensors
nav: Providers
network: true
overview: 'Zensors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, Artificial Intelligence, Spatial Intelligence, and Queue Management.


  Zensors'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zensors Domain Security
  slug: zensors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zensors
tags:
- Company
- Computer Vision
- Artificial Intelligence
- Spatial Intelligence
- Queue Management
- Aviation
- Retail
- Video Analytics
website: https://www.zensors.com
---
