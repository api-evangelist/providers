---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Wonolo API V2 is a RESTful, JSON-only integration API for the Wonolo on-demand staffing platform. It performs CRUD operations against platform resources — Users (both Workers/Wonoloers and Employe
  name: Wonolo API V2
  slug: wonolo-api-v2
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.wonolo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wonolo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wonolo
- group: operate
  title: ''
  type: Support
  url: https://support-business.wonolo.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support-worker.wonolo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.wonolo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.wonolo.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://api.wonolo.com/users/sign_in
- group: agent
  href: https://artifacts.apis.io/wonolo/well-known/wonolo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wonolo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wonolo/security/wonolo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonolo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wonolo/llms/wonolo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wonolo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wonolo/terms/wonolo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wonolo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wonolo/privacy/wonolo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wonolo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wonolo/eligibility/wonolo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wonolo-eligibility.yml
coverage:
  checked: '2026-08-05'
  detail: Wonolo's API is live — https://api.wonolo.com/api_v2/info answers 200 anonymously — but its public reference at wonolo.readme.io now returns a hard 404 and the Developer Center at developer.wonolo.com is a dangling Netlify custom domain (cert covers only *.netlify.app, origin 404s), so the api_v2 contract is reachable today only by customers Wonolo has issued an api_key/secret_key to.
  evidence:
  - status: 200
    url: https://api.wonolo.com/api_v2/info
  - status: 404
    url: https://wonolo.readme.io/docs/getting-started
  - status: 404
    url: https://wonolo-developer-center.netlify.app/
  - status: 404
    url: https://api.wonolo.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: Wonolo is an on-demand staffing marketplace, founded in 2013 and headquartered in San Francisco, that connects businesses needing flexible frontline labor with a pool of vetted independent workers ("Wonoloers") for warehousing, manufacturing, food production, retail, hospitality and general labor jobs. Businesses post job requests and are matched to available workers in real time without resumes or interviews, for one-off, ongoing and temp-to-hire needs. Wonolo operates a REST integration API (V2) on api.wonolo.com that lets customers create and manage job requests, jobs, workers and users programmatically and receive webhook callbacks, so scheduling, timekeeping, HR and CRM systems can be wired directly into the staffing platform.
image: https://framerusercontent.com/assets/PBgIa3TL1hQKy1ZdIQ2vbm12CE.png
layout: provider
modified: '2026-08-05'
name: Wonolo
nav: Providers
network: true
overview: 'Wonolo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Workforce, Human Resources, and Marketplace.


  Wonolo''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 18.8
      score: 22.0
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wonolo/wonolo-2026-09-02T170922.png
security:
- kind: authentication
  name: Wonolo Authentication
  slug: wonolo-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Wonolo Domain Security
  slug: wonolo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wonolo
tags:
- Company
- Staffing
- Workforce
- Human Resources
- Marketplace
- Gig Economy
- Recruiting
- Labor
- On-Demand
website: https://www.wonolo.com/
---
