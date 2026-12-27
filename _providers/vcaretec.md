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
  href: https://artifacts.apis.io/vcaretec/hosts/vcaretec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vcaretec-hosts.yml
- group: other
  href: https://artifacts.apis.io/vcaretec/vendors/vcaretec-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vcaretec-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vcaretec/security/vcaretec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vcaretec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vcaretec.com
- group: company
  title: ''
  type: Blog
  url: https://www.vcaretec.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.vcaretec.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vcaretec.com/privacy-police
- group: company
  title: ''
  type: Careers
  url: https://www.vcaretec.com/careers
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vcaretec
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/vcaretec/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/vcaretec/
coverage:
  checked: '2026-12-24'
  detail: Vcaretec's Squarespace marketing site (sitemap of 22 non-blog pages plus blog posts) has no API, developer or documentation page, and preflight contract discovery on www.vcaretec.com and api.vcaretec.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface; it sells outsourced contact-center services, not an API.
  evidence:
  - status: 200
    url: https://www.vcaretec.com
  - status: 200
    url: https://www.vcaretec.com/sitemap.xml
  - status: 404
    url: https://www.vcaretec.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vcaretec (VcareTec, operating the (v)WeCare contact center brand) is a US customer-experience outsourcing company headquartered in Seattle, Washington, offering phone answering, email, live chat and social media customer support, call center outsourcing, software development and IT consulting for retail and ecommerce, telecommunications, travel, insurance and healthcare, automotive, energy and utilities, financial and government clients. Its site states it has offered contact center services since 2004. No public API, developer portal or documentation was found on its website.
image: https://static1.squarespace.com/static/628674c7b1df690b3d795ede/t/62867bf03a635b1a6f0b3d28/1652980720404/logo-theme-orange.png?format=1500w
layout: provider
modified: '2026-12-24'
name: Vcaretec
nav: Providers
network: true
overview: 'Vcaretec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Contact Center, Call Center Outsourcing, and Business Process Outsourcing.


  Vcaretec''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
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
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vcaretec Domain Security
  slug: vcaretec-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vcaretec
tags:
- Company
- Customer Service
- Contact Center
- Call Center Outsourcing
- Business Process Outsourcing
- Customer Experience
- IT Consulting
website: https://www.vcaretec.com
---
