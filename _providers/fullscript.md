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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fullscript/plans/fullscript-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fullscript-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/fullscript/well-known/fullscript-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fullscript-support-security.txt
- group: auth
  href: https://artifacts.apis.io/fullscript/well-known/fullscript-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fullscript-security.txt
- group: auth
  href: https://artifacts.apis.io/fullscript/well-known/fullscript-router-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fullscript-router-security.txt
- group: agent
  href: https://artifacts.apis.io/fullscript/well-known/fullscript-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fullscript-well-known.yml
- group: other
  href: https://artifacts.apis.io/fullscript/hosts/fullscript-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fullscript-hosts.yml
- group: other
  href: https://artifacts.apis.io/fullscript/vendors/fullscript-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fullscript-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://fullscript.com/security
- group: start
  title: ''
  type: Login
  url: https://router.fullscript.com/login
- group: other
  title: ''
  type: Leadership
  url: https://fullscript.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://fullscript.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://fullscript.com/blog
- group: auth
  href: https://artifacts.apis.io/fullscript/security/fullscript-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fullscript-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fullscript/security/fullscript-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullscript-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fullscript.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fullscript.com/fs-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fullscript.com/fs-api
- group: commercial
  title: ''
  type: Pricing
  url: https://fullscript.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.fullscript.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fullscript.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fullscript.com/legal/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://fullscript.com/api/mcp
  - status: 401
    url: https://support.fullscript.com/api/mcp
  - status: 200
    url: https://fullscript.com/
  reason: partner-login
  state: gated
created: '2026-11-15'
description: Fullscript provides a supplement management and lab testing platform for healthcare providers, enabling them to create personalized patient care plans, manage supplement orders, and integrate lab results. The service supports both solo practices and large health systems, offering tools for treatment planning, patient adherence tracking, and seamless data sharing across electronic health records. Fullscript aims to streamline the heavy lifting of supplement and lab coordination, improving outcomes and efficiency for clinicians and patients alike.
image: https://fullscript.com/api/media/file/homepage-thumbnail.webp
layout: provider
modified: '2026-11-15'
name: Fullscript
nav: Providers
network: true
overview: 'Fullscript is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Supplements, Lab Testing, and Patient Care.


  Fullscript''s developer surface includes changelog, engineering blog, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Fullscript Plans Pricing
  plan_count: 1
  slug: fullscript-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 12.1
      score: 22.1
      weight: 0.15
    base: 24.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 51.8
    operational_transparency: 23.8
  previous_composite: 25.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fullscript Domain Security
  slug: fullscript-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fullscript Vulnerability Disclosure
  slug: fullscript-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fullscript
tags:
- Healthcare
- Supplements
- Lab Testing
- Patient Care
website: https://fullscript.com/
---
