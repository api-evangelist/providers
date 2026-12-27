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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/webtwizz-com/plans/webtwizz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webtwizz-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/webtwizz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/webtwizz-com/llms/webtwizz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webtwizz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/webtwizz-com/well-known/webtwizz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webtwizz-com-security.txt
- group: agent
  href: https://artifacts.apis.io/webtwizz-com/well-known/webtwizz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webtwizz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webtwizz-com/hosts/webtwizz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webtwizz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webtwizz-com/vendors/webtwizz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webtwizz-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/webtwizz-com/packages/webtwizz-com-packages.yml
  title: ''
  type: SDKs
  url: packages/webtwizz-com-packages.yml
- group: build
  href: https://artifacts.apis.io/webtwizz-com/packages/webtwizz-com-packages.yml
  title: ''
  type: Packages
  url: packages/webtwizz-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webtwizz.com/terms
- group: operate
  title: ''
  type: Support
  url: https://webtwizz.com/support
- group: auth
  title: ''
  type: Security
  url: https://webtwizz.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webtwizz.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://webtwizz.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.webtwizz.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webtwizz
- group: company
  title: ''
  type: Blog
  url: https://webtwizz.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webtwizz.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webtwizz.com/
- group: auth
  href: https://artifacts.apis.io/webtwizz-com/security/webtwizz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webtwizz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webtwizz-com/security/webtwizz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webtwizz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webtwizz.com/
coverage:
  checked: '2026-11-28'
  detail: Documentation site is a Docusaurus JavaScript app with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract files.
  evidence:
  - status: 200
    url: https://docs.webtwizz.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WebTwizz is an AI-powered no‑code app builder that lets users describe an application in plain English and automatically generates a full‑stack, deployable web app they own. The platform provides visual editing, custom domain support, and a code export feature, targeting developers and businesses seeking rapid prototyping without writing code. It emphasizes ownership of the generated code and offers a free tier to start building instantly.
image: https://webtwizz.com/og-image.png
layout: provider
modified: '2026-11-28'
name: WebTwizz
nav: Providers
network: true
overview: 'WebTwizz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, App Builder, Web Development, and Software-as-a-Service.


  WebTwizz''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: WebTwizz Plans Pricing
  plan_count: 11
  slug: webtwizz-com-plans-pricing
random_paper: 26
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WebTwizz Domain Security
  slug: webtwizz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WebTwizz Vulnerability Disclosure
  slug: webtwizz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: webtwizz-com
tags:
- Artificial Intelligence
- No-Code
- App Builder
- Web Development
- Software-as-a-Service
website: https://webtwizz.com/
---
