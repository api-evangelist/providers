---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/stayqrious/plans/stayqrious-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stayqrious-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stayqrious/llms/stayqrious-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stayqrious-llms.txt
- group: other
  href: https://artifacts.apis.io/stayqrious/hosts/stayqrious-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stayqrious-hosts.yml
- group: other
  href: https://artifacts.apis.io/stayqrious/vendors/stayqrious-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stayqrious-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stayqrious/security/stayqrious-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stayqrious-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stayqrious.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.stayqrious.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stayqrious.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stayqrious.com/terms-of-use/
- group: commercial
  title: ''
  type: Pricing
  url: https://stayqrious.com/admissions/
- group: operate
  title: ''
  type: Support
  url: https://stayqrious.com/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stayqrious
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stayqrious
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@StayQrious
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stayqrious.com/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://stayqrious.com/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://stayqrious.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: StayQrious is an online school whose only software is its own student learning app at app.stayqrious.com (the same noindex login SPA is served on api.stayqrious.com); its site and llms.txt name no API, docs, SDK or developer program, and its GitHub org holds only forks.
  evidence:
  - status: 200
    url: https://stayqrious.com/
  - status: 200
    url: https://stayqrious.com/llms.txt
  - status: 200
    url: https://api.stayqrious.com/
  - status: 200
    url: https://github.com/stayqrious
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: StayQrious (StayQrious Neoschool, operated by StayQrious India Private Limited) is a Y Combinator-backed, Cambridge-accredited remote project-based school for Grades 3-8, founded in 2020 and serving families across India and the Gulf. Children learn in pods of eight with one coach through real projects, on its own learning platform. It publishes no public developer API, SDK, webhooks or MCP server; its machine-readable surface is an llms.txt site index.
image: https://stayqrious.com/assets/og-default.jpg
layout: provider
modified: '2026-12-23'
name: StayQrious
nav: Providers
network: true
overview: 'StayQrious is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Online School, and K-12.


  StayQrious'' developer surface includes engineering blog, pricing, support, YouTube channel, and 13 more developer resources.'
plans:
- name: StayQrious Plans Pricing
  plan_count: 1
  slug: stayqrious-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 18.4
      score: 21.9
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StayQrious Domain Security
  slug: stayqrious-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stayqrious
tags:
- Company
- Education
- EdTech
- Online School
- K-12
- India
- Project-Based Learning
website: https://stayqrious.com/
---
