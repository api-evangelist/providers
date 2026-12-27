---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/getarcresearch-com/authentication/getarcresearch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getarcresearch-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/getarcresearch-com/llms/getarcresearch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getarcresearch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getarcresearch-com/well-known/getarcresearch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getarcresearch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getarcresearch-com/hosts/getarcresearch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getarcresearch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getarcresearch-com/vendors/getarcresearch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getarcresearch-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.getarcresearch.com/blog/sign-up-for-the-metal-mind-launch-list
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getarcresearch.com/blog/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getarcresearch.com/docs/plans
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getarcresearch.com/docs/mcp/authentication
- group: auth
  href: https://artifacts.apis.io/getarcresearch-com/security/getarcresearch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getarcresearch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getarcresearch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getarcresearch.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.getarcresearch.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.getarcresearch.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getarcresearch.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://getarcresearch.com/openapi.json
  - status: null
    url: https://www.getarcresearch.com/openapi.json
  - status: 401
    url: https://getarcresearch.com/mcp
  - status: 401
    url: https://www.getarcresearch.com/mcp
  - status: 200
    url: https://getarcresearch.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Arc Research provides a platform for commodity market data, research, and analytics. Users can access real‑time price feeds, historical data, and analytical tools across energy, metals, agriculture, and livestock markets. The service includes customizable dashboards, API access for developers, and collaborative research features, aiming to empower traders, analysts, and institutions with comprehensive market intelligence.
image: https://www.getarcresearch.com/assets/default_og_image-335cf4a0119c23499d7f5dda267b8689776d357b043be36161d6e4c16ed058ad.jpg
layout: provider
modified: '2026-11-09'
name: Arc Research
nav: Providers
network: true
overview: 'Arc Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Commodity, Data, Analytics, Research, and Platform.


  Arc Research''s developer surface includes authentication, signup flow, pricing, getting-started guide, documentation, engineering blog, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getarcresearch-com/getarcresearch-com-2026-12-08T211951.png
security:
- kind: authentication
  name: Arc Research Authentication
  slug: getarcresearch-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Arc Research Domain Security
  slug: getarcresearch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getarcresearch-com
tags:
- Commodity
- Data
- Analytics
- Research
- Platform
website: https://getarcresearch.com/
---
