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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to analytics, assets, authentication, comments, groups and more.
  name: Leverage Edu GraphQL API
  slug: leverage-edu-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/leverageedu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leverageedu/llms/leverageedu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leverageedu-llms.txt
- group: other
  href: https://artifacts.apis.io/leverageedu/hosts/leverageedu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leverageedu-hosts.yml
- group: other
  href: https://artifacts.apis.io/leverageedu/vendors/leverageedu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leverageedu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leverageedu.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leverageedu.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://leverageedu.com/news/
- group: company
  title: ''
  type: Blog
  url: https://leverageedu.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leverageedu.com/
- group: auth
  href: https://artifacts.apis.io/leverageedu/security/leverageedu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leverageedu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leverageedu.com
created: '2026-12-05'
description: Leverage Edu is an AI-native global talent mobility and upskilling platform that helps students and professionals study abroad, secure work placements, obtain visas, loans, accommodation, and continuous career support across 40 countries. Founded in 2017, it offers services ranging from admissions counseling to online degree programs, financial services, and career development, aiming to increase employability and support young people worldwide.
image: https://publicassets.leverageedu.com/homepage/homepageV4/misc/og-image-new.webp
layout: provider
modified: '2026-12-05'
name: Leverageedu
nav: Providers
network: true
overview: 'Leverageedu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Talent Mobility, Upskilling, and International.


  Leverageedu''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 13.0
  provenance:
    mcp: unknown
    skills: unknown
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
screenshot: https://apis.io/screenshots/leverageedu/leverageedu-2026-12-08T224512.png
security:
- kind: domain-security
  name: Leverageedu Domain Security
  slug: leverageedu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leverageedu
tags:
- Company
- Education
- Talent Mobility
- Upskilling
- International
website: https://leverageedu.com
---
