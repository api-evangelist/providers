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
  href: https://artifacts.apis.io/bold/security/bold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bold-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bold/llms/bold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bold-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.agebold.com/
- group: company
  title: ''
  type: About
  url: https://www.agebold.com/about
- group: start
  title: ''
  type: SignUp
  url: https://www.agebold.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.agebold.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.agebold.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.agebold.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.agebold.com/resources
- group: company
  title: ''
  type: Press
  url: https://www.agebold.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.agebold.com/careers
- group: company
  title: ''
  type: Partners
  url: https://www.agebold.com/partnerships
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agebold.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agebold.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agebold
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agebold
- group: commercial
  href: https://artifacts.apis.io/bold/terms/bold-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bold-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bold/privacy/bold-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bold-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bold/eligibility/bold-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bold-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bold/ai-preferences/bold-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bold-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bold/data-license/bold-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bold-data-license.yml
created: '2026-07-17'
description: Bold (Age Bold, Inc.) is an AI-enabled healthy-aging company founded in 2019 by Amanda Rees and Hari Arul that combines age-friendly virtual care with senior-focused exercise and nutrition programs for Medicare members. The platform delivers personalized at-home programs — live and on-demand classes, balance and fall-prevention regimens, pain and mobility programs, nutrition coaching, and telehealth visits with clinicians — to adults 65 and older, distributed through Medicare Advantage plans, provider groups, and the CMS ACCESS program rather than sold as a developer platform. Bold reports its balance programs lower fall risk and its pain programs reduce joint pain among participating members, and states its platform is HIPAA compliant and requires no lengthy IT integration for plan partners. The company has raised roughly $27M, with a $17M Series A led by Rethink Impact alongside Andreessen Horowitz Bio + Health, Khosla Ventures, Samsung Next, GingerBread Capital, and Primetime
  Partners. As of this enrichment pass Bold publishes no public developer portal, API documentation, OpenAPI definition, SDKs, or partner API surface — integrations are handled through its partnerships team.
image: https://www.agebold.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Bold
nav: Providers
network: true
overview: 'Bold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthy Aging, Medicare, and Telehealth.


  Bold''s developer surface includes signup flow, support, engineering blog, and 18 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 12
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
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bold/bold-2026-07-25T203532.png
security:
- kind: domain-security
  name: Bold Domain Security
  slug: bold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bold
tags:
- Company
- Digital Health
- Healthy Aging
- Medicare
- Telehealth
- Fitness
- Preventive Care
- Fall Prevention
- Seniors
- Value-Based Care
website: https://www.agebold.com/
---
