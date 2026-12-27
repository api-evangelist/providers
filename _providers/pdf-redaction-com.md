---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pdf-redaction-com/plans/pdf-redaction-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdf-redaction-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdf-redaction-com/changelog/pdf-redaction-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pdf-redaction-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pdf-redaction-com/authentication/pdf-redaction-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdf-redaction-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pdf-redaction-com/llms/pdf-redaction-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdf-redaction-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pdf-redaction-com/hosts/pdf-redaction-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdf-redaction-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdf-redaction-com/vendors/pdf-redaction-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdf-redaction-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdf-redaction.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://pdf-redaction.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdf-redaction.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdf-redaction.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://pdf-redaction.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdf-redaction.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://pdf-redaction.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://pdf-redaction.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.pdf-redaction.com/api/docs
- group: auth
  href: https://artifacts.apis.io/pdf-redaction-com/security/pdf-redaction-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf-redaction-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdf-redaction.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.pdf-redaction.com/mcp
  - status: 200
    url: https://pdf-redaction.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Private AI PDF Redaction Tool is an AI‑powered platform that permanently removes personal and sensitive data from PDF documents. It offers an API, on‑premise studio, and online service for businesses and individuals, supporting custom redaction rules, professional services, and compliance needs. The solution is provided by StabRise and integrates with workflows via SDKs and webhooks.
image: https://pdf-redaction.com/images/card.png
layout: provider
modified: '2026-11-20'
name: Private AI PDF Redaction Tool
nav: Providers
network: true
overview: 'Private AI PDF Redaction Tool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, PDF, Redaction, and Privacy.


  Private AI PDF Redaction Tool''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 10 more developer resources.'
plans:
- name: Private AI PDF Redaction Tool Plans Pricing
  plan_count: 4
  slug: pdf-redaction-com-plans-pricing
random_paper: 36
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Private AI PDF Redaction Tool Authentication
  slug: pdf-redaction-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Private AI PDF Redaction Tool Domain Security
  slug: pdf-redaction-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdf-redaction-com
tags:
- Company
- Artificial Intelligence
- PDF
- Redaction
- Privacy
website: https://pdf-redaction.com/
---
