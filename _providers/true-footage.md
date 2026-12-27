---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Backend API for the TrueTracts appraiser console — the subscription platform that performs market definition, comparable selection, time and feature adjustments, heat mapping and 1004MC generation for
  name: TrueTracts API
  slug: truetracts-api
- description: A second production True Footage platform API, discovered through Certificate Transparency (api.trueengine.truefootage.tech) with its own Auth0 custom identity domain at auth.trueengine.truefootage.te
  name: TrueEngine API
  slug: trueengine-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/true-footage/plans/true-footage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/true-footage-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/true-footage/security/true-footage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/true-footage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truefootage.tech/
- group: company
  title: ''
  type: About
  url: https://www.truefootage.tech/about
- group: company
  title: ''
  type: Blog
  url: https://www.truefootage.tech/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.truefootage.tech/tools
- group: start
  title: ''
  type: SignUp
  url: https://truetracts.truefootage.tech/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truefootage.tech/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truefootage.tech/privacy-policy
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.truefootage.tech/tools/truetracts/ttresourcecenter
- group: company
  title: ''
  type: Careers
  url: https://www.truefootage.tech/join-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/true-footage
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@truefootagetech
- group: agent
  href: https://artifacts.apis.io/true-footage/well-known/true-footage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/true-footage-well-known.yml
- group: auth
  href: https://artifacts.apis.io/true-footage/authentication/true-footage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/true-footage-authentication.yml
- group: design
  href: https://artifacts.apis.io/true-footage/conformance/true-footage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/true-footage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/true-footage/llms/true-footage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/true-footage-llms.txt
- group: commercial
  href: https://artifacts.apis.io/true-footage/terms/true-footage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/true-footage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/true-footage/privacy/true-footage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/true-footage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/true-footage/eligibility/true-footage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/true-footage-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/true-footage/data-license/true-footage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/true-footage-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Both production API hosts answer 401 {"detail":"authorization header is expected"} on /openapi.json and /docs exactly as they do on every business path, so the FastAPI-shaped contract is served but only to a paid TrueTracts tenant token — there is no public reference, portal, or spec anywhere to read instead.
  evidence:
  - status: 401
    url: https://api.truetracts.truefootage.tech/openapi.json
  - status: 401
    url: https://api.trueengine.truefootage.tech/docs
  - status: 404
    url: https://www.truefootage.tech/llms.txt
  - status: 200
    url: https://auth.truetracts.truefootage.tech/.well-known/openid-configuration
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: 'True Footage is a US residential real estate valuation company that pairs staff appraisers with proprietary analytics software, founded in 2021 and operating as a distributed team across appraisal markets nationwide. It runs two connected businesses: an appraisal services arm producing purchase, refinance, HELOC, FHA/VA, PMI-removal, tax-appeal, divorce and date-of-death valuations for lenders, AMCs, investors and homeowners; and an appraiser software arm selling TrueTracts, Spark and Synapse — a subscription console that automates market definition, comparable selection, time and feature adjustments using generalized additive models, heat-mapped location similarity and 1004MC form completion, and exports a PDF workfile. TrueTracts is sold at $49 and $99 per month and integrates with the TOTAL, ACI and ClickFORMS form fillers. The company has raised roughly $119M. There is no public developer program: the platform APIs are real and reachable but reject every unauthenticated
  request, and no OpenAPI, developer portal or API reference is published.'
image: https://cdn.prod.website-files.com/673cdf161331913bdbf34fa9/684127ba41eae9cf49e4fe40_graph_image.png
layout: provider
modified: '2026-08-05'
name: True Footage
nav: Providers
network: true
overview: 'True Footage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Appraisal, Valuation, and PropTech.


  True Footage''s developer surface includes engineering blog, pricing, signup flow, YouTube channel, authentication, and 16 more developer resources.'
plans:
- name: True Footage Plans Pricing
  plan_count: 2
  slug: true-footage-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 23.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/true-footage/true-footage-2026-09-02T164328.png
security:
- kind: authentication
  name: True Footage Authentication
  slug: true-footage-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: True Footage Domain Security
  slug: true-footage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: true-footage
tags:
- Company
- Real Estate
- Appraisal
- Valuation
- PropTech
- Mortgage
- Property Data
- Analytics
- Machine Learning
website: https://www.truefootage.tech/
---
