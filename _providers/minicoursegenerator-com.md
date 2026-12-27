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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/minicoursegenerator-com/plans/minicoursegenerator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minicoursegenerator-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/minicoursegenerator-com/hosts/minicoursegenerator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minicoursegenerator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/minicoursegenerator-com/vendors/minicoursegenerator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minicoursegenerator-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minicoursegenerator
- group: auth
  href: https://artifacts.apis.io/minicoursegenerator-com/security/minicoursegenerator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minicoursegenerator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minicoursegenerator.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://minicoursegenerator.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://minicoursegenerator.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minicoursegenerator.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://minicoursegenerator.com/contact/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://admin.minicoursegenerator.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mini Course Generator (MCG) is an AI‑powered online course creator platform that enables educators, enterprises, and freelancers to quickly design, build, and publish interactive e‑learning content. Leveraging generative AI, MCG auto‑generates course outlines, quizzes, multimedia, and customizable modules, while offering headless LMS APIs, MCP server integration, and ChatGPT plugins. The service supports white‑label solutions, industry‑specific templates, and monetization tools for creators, aiming to accelerate training delivery and reduce authoring time.
image: https://minicoursegenerator.com/images/og-featured-home.png
layout: provider
modified: '2026-11-18'
name: Mini Course Generator
nav: Providers
network: true
overview: 'Mini Course Generator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, E-Learning, Software-as-a-Service, and Course Creation.


  Mini Course Generator''s developer surface includes pricing, engineering blog, support, and 7 more developer resources.'
plans:
- name: Mini Course Generator Plans Pricing
  plan_count: 2
  slug: minicoursegenerator-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 18.4
      score: 7.6
      weight: 0.15
    base: 13.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mini Course Generator Domain Security
  slug: minicoursegenerator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minicoursegenerator-com
tags:
- Education
- Artificial Intelligence
- E-Learning
- Software-as-a-Service
- Course Creation
website: https://minicoursegenerator.com/
---
