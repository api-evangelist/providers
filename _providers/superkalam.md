---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  href: https://artifacts.apis.io/superkalam/plans/superkalam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superkalam-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/superkalam/llms/superkalam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superkalam-llms.txt
- group: other
  href: https://artifacts.apis.io/superkalam/hosts/superkalam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superkalam-hosts.yml
- group: other
  href: https://artifacts.apis.io/superkalam/vendors/superkalam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superkalam-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://superkalam.com/pricing
- group: auth
  href: https://artifacts.apis.io/superkalam/security/superkalam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superkalam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superkalam.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superkalam.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superkalam.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://superkalam.com/help-and-support
- group: start
  title: ''
  type: Login
  url: https://dashboard.superkalam.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superkalam
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://superkalam.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: SuperKalam (Snapstack Technologies) is a consumer UPSC-prep app whose site, llms.txt and Markdown catalog document only the student product; api.superkalam.com is its private app backend (root returns a NestJS 404) with no published docs or contract, and superkalam.com/developers is 404.
  evidence:
  - status: 200
    url: https://superkalam.com/llms.txt
  - status: 200
    url: https://superkalam.com/api/md/_catalog
  - status: 404
    url: https://api.superkalam.com/
  - status: 404
    url: https://superkalam.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SuperKalam, operated by Snapstack Technologies Private Limited, is an AI-backed UPSC Civil Services preparation platform from India. It offers instant AI evaluation of handwritten or typed Mains answers against fixed criteria with model answers, Foundation Notes for the Prelims and Mains syllabus, MCQ and previous-year-question practice, AI doubt resolution, daily current affairs mapped to the GS syllabus, and personalised daily targets, delivered on Android, iOS and the web. It publishes an llms.txt and Markdown twins of its public pages, but no public developer API.
image: https://superkalam.com/assets/images/og-thumbnail-home-page.webp
layout: provider
modified: '2026-12-24'
name: SuperKalam
nav: Providers
network: true
overview: 'SuperKalam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Test Preparation.


  SuperKalam''s developer surface includes pricing, support, and 11 more developer resources.'
plans:
- name: SuperKalam Plans Pricing
  plan_count: 2
  slug: superkalam-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 18.4
      score: 13.4
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SuperKalam Domain Security
  slug: superkalam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superkalam
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Test Preparation
- India
- Consumer
website: https://superkalam.com
---
