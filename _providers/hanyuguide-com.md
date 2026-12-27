---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The HanyuGuide API is referenced on the pricing page but no machine‑readable contract was found.
  name: HanyuGuide API
  slug: hanyuguide-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hanyuguide-com/plans/hanyuguide-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hanyuguide-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://hanyuguide.com/ai-connections#support
- group: agent
  href: https://artifacts.apis.io/hanyuguide-com/llms/hanyuguide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hanyuguide-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/hanyuguide-com/well-known/hanyuguide-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hanyuguide-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hanyuguide-com/well-known/hanyuguide-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hanyuguide-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hanyuguide-com/hosts/hanyuguide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hanyuguide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hanyuguide-com/vendors/hanyuguide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hanyuguide-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hanyuguide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hanyuguide.com/privacy
- group: start
  title: ''
  type: Login
  url: https://hanyuguide.com/login
- group: company
  title: ''
  type: Blog
  url: https://hanyuguide.com/blog
- group: auth
  href: https://artifacts.apis.io/hanyuguide-com/security/hanyuguide-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hanyuguide-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hanyuguide-com/security/hanyuguide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanyuguide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hanyuguide.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hanyuguide.com/pricing
- group: company
  title: ''
  type: About
  url: https://hanyuguide.com/about
coverage:
  checked: '2026-11-11'
  detail: Pricing page references an API but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved despite probing known paths.
  evidence:
  - status: 0
    url: https://api.hanyuguide.com/openapi.json
  - status: 404
    url: https://hanyuguide.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: HanyuGuide provides guided Chinese lessons for adult beginners, offering real conversations with audio, clear grammar notes, and practice. The platform includes timed reviews to help learners remember, and the first lesson is free. It aims to teach Chinese from zero, one lesson at a time, supporting multiple languages and locales.
image: https://hanyuguide.com/images/og/hanyuguide-share-en.png
layout: provider
modified: '2026-11-10'
name: HanyuGuide
nav: Providers
network: true
overview: 'HanyuGuide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Language Learning, Chinese, Online Courses, and Adult Learning.


  HanyuGuide''s developer surface includes engineering blog, pricing, and 14 more developer resources.'
plans:
- name: HanyuGuide Plans Pricing
  plan_count: 3
  slug: hanyuguide-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 18.4
      score: 28.5
      weight: 0.15
    base: 21.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 23.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hanyuguide-com/hanyuguide-com-2026-12-08T213854.png
security:
- kind: domain-security
  name: HanyuGuide Domain Security
  slug: hanyuguide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HanyuGuide Vulnerability Disclosure
  slug: hanyuguide-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hanyuguide-com
tags:
- Education
- Language Learning
- Chinese
- Online Courses
- Adult Learning
website: https://hanyuguide.com/
---
