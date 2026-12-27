---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/juicebox/plans/juicebox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juicebox-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://juicebox.ai/responsible-disclosure
- group: agent
  href: https://artifacts.apis.io/juicebox/llms/juicebox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juicebox-llms.txt
- group: other
  href: https://artifacts.apis.io/juicebox/a2a/juicebox-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/juicebox-a2a.yml
- group: auth
  href: https://artifacts.apis.io/juicebox/well-known/juicebox-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juicebox-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/juicebox/well-known/juicebox-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juicebox-community-security.txt
- group: agent
  href: https://artifacts.apis.io/juicebox/well-known/juicebox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juicebox-well-known.yml
- group: other
  href: https://artifacts.apis.io/juicebox/hosts/juicebox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juicebox-hosts.yml
- group: other
  href: https://artifacts.apis.io/juicebox/vendors/juicebox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/juicebox-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://juicebox-ai.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://juicebox.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juicebox.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://juicebox.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://juicebox.ai/newsroom
- group: company
  title: ''
  type: Blog
  url: https://juicebox.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.juicebox.ai/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.juicebox.ai/
- group: auth
  href: https://artifacts.apis.io/juicebox/security/juicebox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/juicebox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/juicebox/security/juicebox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/juicebox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/juicebox/security/juicebox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juicebox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juicebox.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.juicebox.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.juicebox.ai/.well-known/skills/index.json
coverage:
  checked: '2026-12-05'
  detail: Documentation site returns HTML shells and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://docs.juicebox.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Juicebox provides a platform for creating and sharing interactive data visualizations. The service enables users to build custom dashboards, embed charts, and collaborate on data insights in real time. It offers a RESTful API for programmatic access to visualization templates, data sources, and user management, supporting JSON payloads and OAuth2 authentication. Juicebox targets developers, data analysts, and enterprises seeking to integrate visual analytics into their applications and workflows.
image: https://framerusercontent.com/assets/dNk0o0U9aRYED8YjjSJHkFzKzA.png
layout: provider
modified: '2026-12-04'
name: Juicebox
nav: Providers
network: true
overview: 'Juicebox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Artificial Intelligence, Talent Sourcing, ATS Integration, and Candidate Search.


  Juicebox''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Juicebox Plans Pricing
  plan_count: 4
  slug: juicebox-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juicebox/juicebox-2026-12-08T222254.png
security:
- kind: domain-security
  name: Juicebox Domain Security
  slug: juicebox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Juicebox Vulnerability Disclosure
  slug: juicebox-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Juicebox Trust Center
  slug: juicebox-trust-center
  summary_line: trust center published
slug: juicebox
tags:
- Recruiting
- Artificial Intelligence
- Talent Sourcing
- ATS Integration
- Candidate Search
website: https://juicebox.ai/
---
