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
  href: https://artifacts.apis.io/spark-studio/hosts/spark-studio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spark-studio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/spark-studio/security/spark-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkstudio.co
- group: company
  title: ''
  type: Blog
  url: https://sparkstudio.co/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://sparkstudio.co/news/
- group: start
  title: ''
  type: Login
  url: https://sparkstudio.co/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkstudio.co/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkstudio.co/terms-and-conditions/
- group: company
  title: ''
  type: About
  url: https://sparkstudio.co/about-us/
- group: operate
  title: ''
  type: FAQ
  url: https://sparkstudio.co/faq/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spark-studio-jw/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TeamSparkStudio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sparkstudio.co/delete-account/
coverage:
  checked: '2026-12-23'
  detail: Spark Studio is a consumer kids live-classes site (a JavaScript-rendered Next.js app at sparkstudio.co) whose sitemap lists courses, booking, dashboard and legal pages but no developer, docs or API page; api.sparkstudio.co does not resolve and no OpenAPI, GraphQL, MCP, llms.txt or agent card was found.
  evidence:
  - status: 200
    url: https://sparkstudio.co
  - status: 200
    url: https://sparkstudio.co/sitemap.xml
  - status: 404
    url: https://sparkstudio.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Spark Studio is an online extracurricular learning platform for children aged 4-18, offering live 1-on-1 and small-batch classes in public speaking, storytelling, spoken English, art, animation, photography, western vocals, keyboard and guitar, plus recorded lectures, games and certificates. A Y Combinator (Summer 2021) company, the brand is operated by Jungleworks (Socomo Technologies), with Indian operations under Socomo Technologies Pvt Ltd in Mohali, Punjab. It publishes no public API or developer program.
image: https://spark-studio-india-bkt2.s3.ap-south-1.amazonaws.com/assets-sparkstudio-co/staging/pwa-icon-512x512.png
layout: provider
modified: '2026-12-23'
name: Spark Studio
nav: Providers
network: true
overview: 'Spark Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Kids.


  Spark Studio''s developer surface includes engineering blog, FAQ, and 11 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.4
      score: 12.2
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spark Studio Domain Security
  slug: spark-studio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spark-studio
tags:
- Company
- Education
- EdTech
- E-Learning
- Kids
- Extracurricular
- India
website: https://sparkstudio.co
---
