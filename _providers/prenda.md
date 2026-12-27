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
- group: auth
  href: https://artifacts.apis.io/prenda/security/prenda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prenda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prenda.com/
- group: company
  title: ''
  type: Blog
  url: https://www.prenda.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.prenda.com/knowledge
- group: start
  title: ''
  type: SignUp
  url: https://discover.prenda.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prenda.com/page/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prenda.com/page/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prenda-school
- group: company
  title: ''
  type: About
  url: https://www.prenda.com/who-we-are
- group: operate
  title: ''
  type: Contact
  url: https://www.prenda.com/contact
- group: company
  title: ''
  type: Press
  url: https://www.prenda.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.prenda.com/page/jobs
- group: build
  href: https://artifacts.apis.io/prenda/packages/prenda-packages.yml
  title: ''
  type: Packages
  url: packages/prenda-packages.yml
- group: design
  href: https://artifacts.apis.io/prenda/components/prenda-components.yml
  title: ''
  type: Components
  url: components/prenda-components.yml
- group: agent
  href: https://artifacts.apis.io/prenda/llms/prenda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prenda-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/prenda_stock/
- group: commercial
  href: https://artifacts.apis.io/prenda/terms/prenda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prenda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prenda/privacy/prenda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prenda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prenda/eligibility/prenda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prenda-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prenda/ai-preferences/prenda-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prenda-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prenda/data-license/prenda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prenda-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Prenda ships a closed, end-user microschool platform: api./developer./docs./dev./app.prenda.com all NXDOMAIN, and /openapi.json, /llms.txt and every /.well-known path 404 on all four live hosts, leaving the MIT-licensed Prenda Design System React library as the only developer-facing artifact the company publishes.'
  evidence:
  - status: 404
    url: https://www.prenda.com/openapi.json
  - status: 404
    url: https://www.prenda.com/llms.txt
  - status: 404
    url: https://www.prenda.com/.well-known/api-catalog
  - status: 404
    url: https://www.prenda.com/.well-known/agent-card.json
  - status: 0
    url: https://api.prenda.com/
  - status: 200
    url: https://github.com/prenda-school
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Prenda, Inc. is a Mesa, Arizona education technology company that makes it possible for an adult to open and run a K-8 microschool — a tight-knit learning community of roughly five to ten students — out of a home, studio, or office. Founded by Kelly Smith out of the Prenda Code Club he started at a public library in 2013, Prenda opened its first microschool in January 2018 and now supports more than 1,000 "guides" running microschools for nearly 10,000 learners across multiple US states, funded largely through school-choice and education savings account programs. The product is a plug-and-play software platform bundled with curriculum, training, and coaching: guides use it to manage enrollment, run adaptive diagnostic assessments in math and reading, track learner progress against Prenda''s four-mode "connect, conquer, collaborate, create" learning day, process payments, and publish a marketing site for their school. Prenda is venture-backed, having raised a $20M round led
  by 776 in 2022. The platform is closed and end-user facing — Prenda publishes no public API, developer portal, or machine-readable contract of any kind. Its only public developer surface is the Prenda Design System, an open-source MUI v6 React component and icon library published from the prenda-school GitHub organization.'
image: https://cdn.prod.website-files.com/61783ff414c9d8285b7d8e7a/64764d133a61e6cc9217b146_Dezirea%20Contreras_1st%20-%207th_2022-2023_GILBERT%20AZ263%201.png
layout: provider
modified: '2026-08-26'
name: Prenda
nav: Providers
network: true
overview: 'Prenda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Education Technology, Microschools, and K-12.


  Prenda''s developer surface includes engineering blog, support, signup flow, and 18 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prenda/prenda-2026-09-02T151933.png
security:
- kind: domain-security
  name: Prenda Domain Security
  slug: prenda-domain-security
  summary_line: TLSv1.3
slug: prenda
tags:
- Company
- Education
- Education Technology
- Microschools
- K-12
- LMS
- Curriculum
- School Choice
- Homeschooling
- Design Systems
website: https://www.prenda.com/
---
