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
    mcp_server: documented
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal providing API documentation and resources for iFIT integrations.
  name: iFIT Developer Portal
  slug: ifit-developer-portal
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/ifit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ifit/security/ifit-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ifit-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ifit/mcp/ifit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ifit-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ifit/well-known/ifit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ifit-security.txt
- group: agent
  href: https://artifacts.apis.io/ifit/well-known/ifit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifit-well-known.yml
- group: other
  href: https://artifacts.apis.io/ifit/hosts/ifit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifit-hosts.yml
- group: other
  href: https://artifacts.apis.io/ifit/vendors/ifit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ifit-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ifit.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.ifit.com/support/reform-rx-console
- group: start
  title: ''
  type: SignUp
  url: https://www.ifit.com/workouts/transform90/signup
- group: start
  title: ''
  type: Sandbox
  url: https://www.ifit.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ifit.com/legal/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.ifit.com/about/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ifit.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ifit.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ifit
- group: auth
  href: https://artifacts.apis.io/ifit/security/ifit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ifit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ifit/security/ifit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ifit.com
coverage:
  checked: '2026-12-04'
  detail: Developer portal redirects to a login page, preventing access to API documentation without authentication.
  evidence:
  - status: 200
    url: https://portal.ifit.com/s/
  reason: auth-required
  state: gated
created: '2026-12-03'
description: iFIT provides an all‑in‑one fitness platform that combines streaming trainer‑led workouts, personalized coaching, and equipment integration. Users access a library of on‑demand classes, live sessions, and adaptive training plans through the iFIT app, which syncs with connected cardio machines and wearables. The service emphasizes immersive experiences, data‑driven performance tracking, and community engagement, catering to home gyms, commercial fitness centers, and individual athletes worldwide.
image: https://images.contentstack.io/v3/assets/blta8f1d7388bd18005/bltfe92c1d35334a89b/69368a8f02687e700adfb328/Frame_2134243954.png
layout: provider
mcp_servers:
- description: Remote MCP server at my.ifit.com.
  name: iFIT MCP Server
  slug: ifit-mcp-yml
modified: '2026-12-03'
name: iFIT
nav: Providers
network: true
overview: 'iFIT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Health, Streaming, Wearables, and Personal Training.


  iFIT''s developer surface includes support, signup flow, sandbox, engineering blog, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 12.1
      score: 21.2
      weight: 0.15
    base: 20.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifit/ifit-2026-12-08T215910.png
security:
- kind: domain-security
  name: iFIT Domain Security
  slug: ifit-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: iFIT Vulnerability Disclosure
  slug: ifit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ifit
tags:
- Fitness
- Health
- Streaming
- Wearables
- Personal Training
website: https://www.ifit.com
---
