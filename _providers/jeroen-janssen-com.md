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
    agent_card: conformant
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An Agent2Agent (A2A 1.0, JSON-RPC binding) endpoint that accepts a SendMessage text question in English or Dutch and returns the recommended practice line (Liven World, REDE, XD or Speaking), one sent
  name: Jeroen Janssen Practice Routing Agent (A2A)
  slug: practice-routing-agent
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/jeroen-janssen-com/plans/jeroen-janssen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jeroen-janssen-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jeroen-janssen-com/llms/jeroen-janssen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jeroen-janssen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jeroen-janssen-com/hosts/jeroen-janssen-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jeroen-janssen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jeroen-janssen-com/vendors/jeroen-janssen-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jeroen-janssen-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jeroen-janssen-com/security/jeroen-janssen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jeroen-janssen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jeroen-janssen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jeroen-janssen.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://jeroen-janssen.com/writing
- group: company
  title: ''
  type: BlogRSS
  url: https://jeroen-janssen.com/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://jeroen-janssen.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://jeroen-janssen.com/second-opinion
- group: other
  title: ''
  type: AITransparency
  url: https://jeroen-janssen.com/ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/jerjan/
- group: operate
  title: ''
  type: Substack
  url: https://jeroenjanssenat.substack.com
- group: design
  href: https://artifacts.apis.io/jeroen-janssen-com/json-ld/jeroen-janssen-com-business-profile.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jeroen-janssen-com-business-profile.jsonld
created: '2026-12-23'
description: Jeroen Janssen is an Amsterdam-based place strategist for housing whose practice runs four lines -- Liven World (residential development), REDE (resident experience design), XD (a pre-investment experience diagnostic) and Speaking (keynotes). The site publishes an llms.txt, a JSON-LD business profile and an A2A 1.0 routing agent that matches a client question to the right practice line in English or Dutch.
image: https://jeroen-janssen.com/og/home.png
jsonld:
- class_count: 0
  name: Jeroen Janssen Com Business Profile Context
  property_count: 0
  slug: jeroen-janssen-com-business-profile
layout: provider
modified: '2026-12-23'
name: Jeroen Janssen
nav: Providers
network: true
overview: 'Jeroen Janssen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Housing Strategy, Experience Underwriting, Keynotes, ESG, and Development.


  The Jeroen Janssen catalog on APIs.io includes 1 JSON-LD context.


  Jeroen Janssen''s developer surface includes documentation, engineering blog, support, pricing, and 11 more developer resources.'
plans:
- name: Jeroen Janssen Plans Pricing
  plan_count: 1
  slug: jeroen-janssen-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Jeroen Janssen Rate Limits
  slug: jeroen-janssen-com-rate-limits
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 16.6
      score: 5.2
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 50.0
    catalog_earned_first_party: 8.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jeroen Janssen Domain Security
  slug: jeroen-janssen-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jeroen-janssen-com
tags:
- Housing Strategy
- Experience Underwriting
- Keynotes
- ESG
- Development
website: https://jeroen-janssen.com/
---
