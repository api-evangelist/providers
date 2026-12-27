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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pangeaapp/llms/pangeaapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pangeaapp-llms.txt
- group: other
  href: https://artifacts.apis.io/pangeaapp/hosts/pangeaapp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pangeaapp-hosts.yml
- group: build
  href: https://artifacts.apis.io/pangeaapp/integrations/pangeaapp-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pangeaapp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pangeaapp/vendors/pangeaapp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pangeaapp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pangeaapp/security/pangeaapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pangeaapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pangea.app
- group: start
  title: ''
  type: SignUp
  url: https://www.pangea.app/match
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.pangea.app/resources/faq
- group: company
  title: ''
  type: Blog
  url: https://www.pangea.app/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.pangea.app/about/press
- group: company
  title: ''
  type: About
  url: https://www.pangea.app/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/app-pangea
coverage:
  checked: '2026-12-23'
  detail: Pangea.app is a fractional-talent hiring marketplace whose site, FAQ and own llms.txt describe hiring, contracts and payments (via Stripe and Deel) but no developer API, SDK, docs host or MCP server, and api.pangea.app did not answer.
  evidence:
  - status: 200
    url: https://www.pangea.app
  - status: 200
    url: https://www.pangea.app/llms.txt
  - status: 200
    url: https://www.pangea.app/resources/faq
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pangea.app (Pangea.app, Inc., Y Combinator-backed) is a hiring platform for AI-native fractional talent, connecting companies with vetted marketing, design, product and operations operators for fractional and contract-to-hire work. The platform handles job posts, candidate matching, interviews, assignments, contracts and invoicing, with payments and 1099 issuance through Stripe and contract hand-off to Deel. Pangea publishes no public developer API; its machine-readable surface is an llms.txt on its website.
image: https://cdn.prod.website-files.com/601b11355524e6d8f07a33a6/642c37f3ce8554129e2f850e_big%20favicon.png
layout: provider
modified: '2026-12-23'
name: Pangea.app
nav: Providers
network: true
overview: 'Pangea.app is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Freelance Marketplace, Fractional Talent, and Recruiting.


  Pangea.app''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
plans:
- name: Pangea.app Plans Pricing
  plan_count: 0
  slug: pangeaapp-plans-pricing
random_paper: 21
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pangea.app Domain Security
  slug: pangeaapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pangeaapp
tags:
- Company
- Hiring
- Freelance Marketplace
- Fractional Talent
- Recruiting
- Future Of Work
website: https://www.pangea.app
---
