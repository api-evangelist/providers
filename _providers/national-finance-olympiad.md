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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for National Finance Olympiad services, discovered via GraphQL endpoint.
  name: National Finance Olympiad API
  slug: national-finance-olympiad-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/national-finance-olympiad/llms/national-finance-olympiad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/national-finance-olympiad-llms.txt
- group: agent
  href: https://artifacts.apis.io/national-finance-olympiad/well-known/national-finance-olympiad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/national-finance-olympiad-well-known.yml
- group: other
  href: https://artifacts.apis.io/national-finance-olympiad/hosts/national-finance-olympiad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/national-finance-olympiad-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nationalfinanceolympiad.com/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://nationalfinanceolympiad.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nationalfinanceolympiad.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://nationalfinanceolympiad.com/blog
- group: auth
  href: https://artifacts.apis.io/national-finance-olympiad/security/national-finance-olympiad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-finance-olympiad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nationalfinanceolympiad.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL schema, or other machine‑readable contract could be retrieved from the provider's documented API reference.
  evidence:
  - status: 404
    url: https://shop.nationalfinanceolympiad.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: National Finance Olympiad (NFO) is a non‑profit organization that runs an annual competition to promote financial literacy among students in India. Participants solve real‑world finance challenges, develop budgeting and investment strategies, and engage with industry mentors. The Olympiad aims to foster economic understanding, encourage responsible financial behavior, and build a community of young finance enthusiasts across schools and colleges.
image: https://framerusercontent.com/images/kzSpkLGlg2376N6a8UWH4ACU6FE.png
layout: provider
modified: '2026-12-23'
name: National Finance Olympiad
nav: Providers
network: true
overview: 'National Finance Olympiad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Education, Competitions, and Non-Profit.


  National Finance Olympiad''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: National Finance Olympiad Domain Security
  slug: national-finance-olympiad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: national-finance-olympiad
tags:
- Company
- Finance
- Education
- Competitions
- Non-Profit
website: https://www.nationalfinanceolympiad.com
---
