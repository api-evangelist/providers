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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Native C/C++ API (PercipioDC / Camport) for Percipio industrial 3D cameras, documented as API Descriptions (C++) with functions such as TYInitLib, TYOpenDevice, TYGetDeviceInfo and TYRegisterEventCall
  name: Percipio Camera SDK (Camport)
  slug: percipio-camera-sdk
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/percipioxyz/integrations/percipioxyz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/percipioxyz-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/percipioxyz/changelog/percipioxyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/percipioxyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/percipioxyz/conventions/percipioxyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/percipioxyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/percipioxyz/lifecycle/percipioxyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/percipioxyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/percipioxyz/errors/percipioxyz-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/percipioxyz-error-codes.yml
- group: design
  href: https://artifacts.apis.io/percipioxyz/conformance/percipioxyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/percipioxyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/percipioxyz/hosts/percipioxyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/percipioxyz-hosts.yml
- group: build
  href: https://artifacts.apis.io/percipioxyz/packages/percipioxyz-packages.yml
  title: ''
  type: Packages
  url: packages/percipioxyz-packages.yml
- group: auth
  href: https://artifacts.apis.io/percipioxyz/security/percipioxyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percipioxyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://percipio.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://doc.percipio.xyz/en/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://doc.percipio.xyz/cam/latest/en/apiguides/api_description-en.html
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.percipio.xyz/cam/latest/en/getstarted/hardware-connection-en.html
- group: build
  title: ''
  type: SDKs
  url: https://doc.percipio.xyz/en/downloads.html
- group: operate
  title: ''
  type: Support
  url: https://en.percipio.xyz/contact-us
- group: operate
  title: ''
  type: Forum
  url: https://en.percipio.xyz/services-support/rvs-forum
- group: company
  title: ''
  type: Newsroom
  url: https://www.percipio.xyz/about/news
- group: company
  title: ''
  type: About
  url: https://en.percipio.xyz/company-introduction/about-percipio
- group: company
  title: ''
  type: Careers
  url: https://en.percipio.xyz/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.percipio.xyz/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/percipioxyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/percipio-xyz/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@pcp3d
coverage:
  checked: '2026-12-23'
  detail: Percipio's API is the native Camport/PercipioDC C/C++ camera library documented only as HTML on doc.percipio.xyz, and none of the nine percipioxyz GitHub repos (camport3, camport4, camport_gentl, ROS bindings and others) contains an OpenAPI, AsyncAPI, proto, WSDL or GraphQL file.
  evidence:
  - status: 200
    url: https://doc.percipio.xyz/cam/latest/en/apiguides/api_description-en.html
  - status: 200
    url: https://api.github.com/users/percipioxyz/repos?per_page=100
  - status: 200
    url: https://github.com/percipioxyz
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Percipio (Percipio Technology Limited, 图漾科技) is a 3D machine vision company that designs industrial 3D cameras, including ToF cameras and dot-pattern and fringe-pattern structured light cameras, along with the RVS machine vision software and application solutions such as DWS, depalletizing and fastening. Its products serve industrial automation, logistics, mobile robots and embodied AI. For developers it publishes a documentation center with camera SDK guides covering C, C#, Python, ROS and GenICam, a download center, and an RVS developer forum.
image: https://en.percipio.xyz/Public/Uploads/uploadfile2/images/20260318/a1logodb01.svg
layout: provider
modified: '2026-12-23'
name: Percipio
nav: Providers
network: true
overview: 'Percipio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Cameras, Machine Vision, Industrial Automation, and Robotics.


  Percipio''s developer surface includes changelog, documentation, API reference, getting-started guide, support, YouTube channel, and 17 more developer resources.'
plans:
- name: Percipio Plans Pricing
  plan_count: 0
  slug: percipioxyz-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Percipio Rate Limits
  slug: percipioxyz-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Percipio Domain Security
  slug: percipioxyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: percipioxyz
tags:
- Company
- 3D Cameras
- Machine Vision
- Industrial Automation
- Robotics
- SDK
- Logistics
website: https://percipio.xyz
---
