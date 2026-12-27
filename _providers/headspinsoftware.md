---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/headspinsoftware/plans/headspinsoftware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/headspinsoftware-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/headspinsoftware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.headspin.io/cvd-policy
- group: agent
  href: https://artifacts.apis.io/headspinsoftware/llms/headspinsoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/headspinsoftware-llms.txt
- group: auth
  href: https://artifacts.apis.io/headspinsoftware/well-known/headspinsoftware-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/headspinsoftware-security.txt
- group: agent
  href: https://artifacts.apis.io/headspinsoftware/well-known/headspinsoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/headspinsoftware-well-known.yml
- group: other
  href: https://artifacts.apis.io/headspinsoftware/hosts/headspinsoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/headspinsoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/headspinsoftware/vendors/headspinsoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/headspinsoftware-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.headspin.io/terms/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.headspin.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.headspin.io/news/automation-happy-hour-1-zoom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectxyzio
- group: start
  title: ''
  type: GettingStarted
  url: https://www.headspin.io/how-to-tutorials/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.headspin.io/blog
- group: auth
  href: https://artifacts.apis.io/headspinsoftware/security/headspinsoftware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/headspinsoftware-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/headspinsoftware/security/headspinsoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headspinsoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.headspin.io
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite available documentation pages.
  evidence:
  - status: 0
    url: https://api.headspin.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HeadSpin provides a real‑device testing platform for mobile, web, and OTT applications. It offers cloud‑based testing, performance monitoring, and automation tools that enable developers and enterprises to accelerate time‑to‑market, ensure quality across devices, and gain actionable insights. The service includes device farms, regression intelligence, and integrations with CI/CD pipelines, targeting industries such as telecom, media, finance, retail, and automotive.
image: https://cdn.prod.website-files.com/619e15d781b212391a206fb2/67c6baa984aae71625255247_home-headspin.jpg
layout: provider
modified: '2026-12-03'
name: HeadSpin
nav: Providers
network: true
overview: 'HeadSpin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile, Testing, Cloud, Performance, and Automation.


  HeadSpin''s developer surface includes pricing, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: HeadSpin Plans Pricing
  plan_count: 3
  slug: headspinsoftware-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 19.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 19.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/headspinsoftware/headspinsoftware-2026-12-08T214031.png
security:
- kind: domain-security
  name: HeadSpin Domain Security
  slug: headspinsoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HeadSpin Vulnerability Disclosure
  slug: headspinsoftware-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: headspinsoftware
tags:
- Mobile
- Testing
- Cloud
- Performance
- Automation
website: https://www.headspin.io
---
