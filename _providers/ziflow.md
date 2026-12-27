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
api_count: 1
apis:
- description: Ziflow offers an API for integrating proofing workflows, referenced on the developer portal but without a publicly available machine‑readable specification.
  name: Ziflow API
  slug: ziflow-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ziflow/plans/ziflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ziflow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ziflow/hosts/ziflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ziflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/ziflow/vendors/ziflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ziflow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ziflow.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ziflow.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.ziflow.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.ziflow.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.ziflow.com/solutions/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ziflow
- group: auth
  href: https://artifacts.apis.io/ziflow/security/ziflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ziflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ziflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.ziflow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.ziflow.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ziflow.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://help.ziflow.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://www.ziflow.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ziflow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ziflow.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ziflow.com/pricing
coverage:
  checked: '2026-11-15'
  detail: Developer portal pages render via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://api-docs.ziflow.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Ziflow provides an online proofing platform that streamlines content review and approval workflows for creative teams. The solution enables faster collaboration across agencies, brands, and enterprises by offering real‑time markup, version control, and automated routing. Ziflow supports integrations with tools like Monday.com and Asana, and offers use‑case specific solutions for digital advertising, packaging, video production, and web design. The platform includes a free trial, demo options, and detailed pricing information, catering to both small teams and large organizations.
image: https://1890184.fs1.hubspotusercontent-na1.net/hubfs/1890184/Ziflow%20OG%20image%20-%20Let%20Your%20Content%20Flow.jpg
layout: provider
modified: '2026-11-15'
name: Ziflow
nav: Providers
network: true
overview: 'Ziflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Proofing, Collaboration, Creative, and Workflows.


  Ziflow''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Ziflow Plans Pricing
  plan_count: 4
  slug: ziflow-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 28.6
  previous_composite: 31.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ziflow Domain Security
  slug: ziflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ziflow
tags:
- Company
- Proofing
- Collaboration
- Creative
- Workflows
- Software-as-a-Service
website: https://www.ziflow.com/
---
