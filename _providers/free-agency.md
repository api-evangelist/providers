---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Website
  url: https://www.freeagency.com/
- group: company
  title: ''
  type: Blog
  url: https://intent.freeagency.com
- group: company
  title: ''
  type: BlogRSS
  url: https://intent.freeagency.com/feed
- group: start
  title: ''
  type: SignUp
  url: https://tally.so/r/Bz7QYQ
- group: operate
  title: ''
  type: Contact
  url: https://tally.so/r/kdKARZ
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/freeagency
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/join-free-agency
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/free-agency
- group: auth
  href: https://artifacts.apis.io/free-agency/security/free-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/free-agency-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/free-agency/plans/free-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/free-agency-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/free-agency/llms/free-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/free-agency-llms.txt
coverage:
  checked: '2026-08-13'
  detail: Free Agency's entire public surface is one Next.js waitlist page — /pricing, /docs, /api, /developers and every /.well-known/ path return HTTP 404, api./app./docs./ developer.freeagency.com do not resolve in DNS, and the github.com/free-agency org holds only two forked third-party utility repos, so there is no developer program to read.
  evidence:
  - status: 404
    url: https://www.freeagency.com/openapi.json
  - status: 404
    url: https://www.freeagency.com/.well-known/agent-card.json
  - status: 404
    url: https://www.freeagency.com/developers
  - status: 200
    url: https://www.freeagency.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Free Agency is a careers company and talent marketplace that pairs technology professionals with an AI-powered Talent Agent which proactively surfaces relevant work — full-time roles and short project engagements with defined deliverables, duration, and compensation. Founded by Sherveen Mashayekhi and backed by Bloomberg Beta, the company has raised a $10M Series A and counts talent placed at companies such as OpenAI, Stripe, and Figma. It also publishes Intent, a newsletter for careerists, and runs CareerMakers, a cohort course hosted on Maven. As of August 2026 the entire public surface is a single waitlist landing page with two Tally intake forms — one for individual talent and one "For AI companies" — plus the Intent newsletter and an Ashby-hosted job board. Free Agency exposes no public API, SDK, developer portal, or machine-readable contract of any kind; this profile tracks it in the API Evangelist network as a company stub with a probed, verified absence rather than an
  unexamined gap.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/free-agency.png
layout: provider
modified: '2026-08-13'
name: Free Agency
nav: Providers
network: true
overview: 'Free Agency is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Careers, Talent, Recruiting, and Marketplace.


  Free Agency''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
plans:
- name: Free Agency Plans Pricing
  plan_count: 0
  slug: free-agency-plans-pricing
random_paper: 14
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/free-agency/free-agency-2026-07-25T215123.png
security:
- kind: domain-security
  name: Free Agency Domain Security
  slug: free-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: free-agency
tags:
- Company
- Careers
- Talent
- Recruiting
- Marketplace
- Job
- Artificial Intelligence
- Newsletters
website: https://www.freeagency.com/
---
