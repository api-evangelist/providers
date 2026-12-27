---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 15.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Video-to-API service providing video/audio retrieval and metadata.
  name: HuntAPI
  slug: huntapi
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/huntapi-com/plans/huntapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/huntapi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/huntapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/huntapi-com/authentication/huntapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/huntapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/huntapi-com/conformance/huntapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/huntapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/huntapi-com/llms/huntapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huntapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/huntapi-com/well-known/huntapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/huntapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/huntapi-com/hosts/huntapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huntapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/huntapi-com/vendors/huntapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huntapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/huntapi-com/packages/huntapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/huntapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/huntapi-com/packages/huntapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/huntapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huntapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huntapi.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.huntapi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.huntapi.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huntapi
- group: auth
  href: https://artifacts.apis.io/huntapi-com/security/huntapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huntapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.huntapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.huntapi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.huntapi.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.huntapi.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.huntapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.huntapi.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.huntapi.com
- group: operate
  title: ''
  type: Support
  url: https://www.huntapi.com/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/huntapi/skills
created: '2026-11-10'
description: HuntAPI provides a Video-to-API service that lets developers retrieve video and audio files along with rich metadata from major video platforms via a single unified API. The platform offers fast processing, unlimited bandwidth, credit‑based pricing, and enterprise‑grade reliability with 99.9% uptime. It includes features such as batch downloads, format conversion, and detailed content information, targeting use‑cases like content aggregation, AI training data, social media monitoring, and digital signage. Documentation, SDKs, and a developer dashboard are available to help integrate the service quickly.
layout: provider
modified: '2026-11-10'
name: HuntAPI
nav: Providers
network: true
overview: 'HuntAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video API, Content Aggregation, AI Training, Social Media Monitoring, and Digital Signage.


  HuntAPI''s developer surface includes authentication, API reference, documentation, getting-started guide, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: HuntAPI Plans Pricing
  plan_count: 4
  slug: huntapi-com-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huntapi-com/huntapi-com-2026-12-08T215453.png
security:
- kind: authentication
  name: HuntAPI Authentication
  slug: huntapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HuntAPI Domain Security
  slug: huntapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: stats
  slug: huntapi-com-stats
  url: https://artifacts.apis.io/huntapi-com/skills/huntapi-com-stats.md
slug: huntapi-com
tags:
- Video API
- Content Aggregation
- AI Training
- Social Media Monitoring
- Digital Signage
- Security Surveillance
- Advertising Intelligence
website: https://www.huntapi.com
---
