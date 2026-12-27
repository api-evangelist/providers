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
  href: https://artifacts.apis.io/supermedium/hosts/supermedium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supermedium-hosts.yml
- group: other
  href: https://artifacts.apis.io/supermedium/vendors/supermedium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supermedium-vendors.yml
- group: auth
  href: https://artifacts.apis.io/supermedium/security/supermedium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supermedium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supermedium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supermedium
coverage:
  checked: '2026-12-24'
  detail: supermedium.com is a single Abracadabra landing page whose Get Started button links to an X post; /docs, /api, /pricing, /openapi.json and /llms.txt all 404, api.supermedium.com does not resolve, and the GitHub org holds only open-source A-Frame components with no API contract.
  evidence:
  - status: 200
    url: https://supermedium.com/
  - status: 404
    url: https://supermedium.com/docs
  - status: 404
    url: https://supermedium.com/api
  - status: 404
    url: https://supermedium.com/openapi.json
  - status: 200
    url: https://github.com/supermedium
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Supermedium is the studio behind the Supermedium VR app (distributed on SideQuest) and the maintainers of A-Frame, the open-source web framework for building virtual reality experiences. Its current site presents Abracadabra, generative AI workflows for 3D content creation built on A-Frame (an ai-model component driven by a text prompt). The company publishes open-source A-Frame components and tools on GitHub (superframe, aframe-environment-component, aframe-react, Moon Rider) but does not publish a public web API, developer portal or API documentation.
image: https://avatars.githubusercontent.com/u/34634186?v=4
layout: provider
modified: '2026-12-24'
name: Supermedium
nav: Providers
network: true
overview: Supermedium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, WebXR, 3D, and A-Frame.
random_paper: 0
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supermedium Domain Security
  slug: supermedium-domain-security
  summary_line: TLSv1.3
slug: supermedium
tags:
- Company
- Virtual Reality
- WebXR
- 3D
- A-Frame
- Generative AI
- Open Source
website: https://supermedium.com/
---
