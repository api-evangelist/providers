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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ximmerse's developer platform (开发者平台, linked from the www.ximmerse.com navigation) for building applications on its mixed-reality hardware; the published developer surface is device SDKs (Unity / Rhin
  name: Ximmerse Developer Platform (Rhino X SDK)
  slug: ximmerse-developer-platform-rhino-x-sdk
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/ximmerse/changelog/ximmerse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ximmerse-changelog.yml
- group: design
  href: https://artifacts.apis.io/ximmerse/lifecycle/ximmerse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ximmerse-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ximmerse/llms/ximmerse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ximmerse-llms.txt
- group: agent
  href: https://artifacts.apis.io/ximmerse/well-known/ximmerse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ximmerse-well-known.yml
- group: other
  href: https://artifacts.apis.io/ximmerse/hosts/ximmerse-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ximmerse-hosts.yml
- group: build
  href: https://artifacts.apis.io/ximmerse/packages/ximmerse-packages.yml
  title: ''
  type: SDKs
  url: packages/ximmerse-packages.yml
- group: build
  href: https://artifacts.apis.io/ximmerse/packages/ximmerse-packages.yml
  title: ''
  type: Packages
  url: packages/ximmerse-packages.yml
- group: auth
  href: https://artifacts.apis.io/ximmerse/security/ximmerse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ximmerse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ximmerse.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ximmerse.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ximmerse.com/CompanyNews
- group: operate
  title: ''
  type: Support
  url: https://www.ximmerse.com/consult
coverage:
  checked: '2026-12-25'
  detail: developer.ximmerse.com serves a 512-byte React shell whose bundle only wires a login-gated app/SDK-registration console, and the github.com/ximmerse org publishes Unity/Rhino X device SDKs plus an empty 2018 Slate fork, with no OpenAPI, AsyncAPI, GraphQL, proto or WSDL anywhere.
  evidence:
  - status: 200
    url: https://developer.ximmerse.com/
  - status: 200
    url: https://developer.ximmerse.com/js/main.7f71755e.js
  - status: 200
    url: https://raw.githubusercontent.com/ximmerse/slate/HEAD/source/index.html.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Ximmerse (燧光, legal entity 广东虚拟现实科技有限公司 / Guangdong Virtual Reality Technology Co., Ltd.), founded in 2015 and headquartered in Tianhe District, Guangzhou, builds mixed-reality (MR/AR/XR) headsets such as the Rhino X line, large-space multi-user tracking and positioning systems, and MR edge rendering, applied to digital training for military, police, education, enterprise, exhibition, emergency-safety and location-based entertainment customers. It runs a developer platform at developer.ximmerse.com for building on its hardware.
image: https://gcdn.meidianbang.cn/comdata/91359/202012/202012071820595e4a56.png
layout: provider
modified: '2026-12-25'
name: Ximmerse
nav: Providers
network: true
overview: 'Ximmerse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mixed Reality, Augmented Reality, Virtual Reality, and XR Headsets.


  Ximmerse''s developer surface includes changelog, engineering blog, support, and 9 more developer resources.'
plans:
- name: Ximmerse Plans Pricing
  plan_count: 0
  slug: ximmerse-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Ximmerse Rate Limits
  slug: ximmerse-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ximmerse Domain Security
  slug: ximmerse-domain-security
  summary_line: no transport/DNS hardening detected
slug: ximmerse
tags:
- Company
- Mixed Reality
- Augmented Reality
- Virtual Reality
- XR Headsets
- Spatial Computing
- Simulation Training
- Hardware
- China
website: https://www.ximmerse.com/
---
