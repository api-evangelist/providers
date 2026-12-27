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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Relyence provides reliability and quality software tools; API documentation is hosted at help.relyence.com but no machine-readable contract was found.
  name: Relyence API
  slug: relyence-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://relyence.com/2024/06/24/compliance-with-relyence/
- group: agent
  href: https://artifacts.apis.io/relyence/llms/relyence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relyence-llms.txt
- group: other
  href: https://artifacts.apis.io/relyence/hosts/relyence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relyence-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.relyence.com/Account/Register
- group: docs
  title: ''
  type: Documentation
  url: https://help.relyence.com/
- group: auth
  href: https://artifacts.apis.io/relyence/security/relyence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relyence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/relyence/security/relyence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relyence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relyence.com/
- group: company
  title: ''
  type: Blog
  url: https://relyence.com/relyence-blog/
- group: operate
  title: ''
  type: Support
  url: https://relyence.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relyence.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relyence.com/terms-of-service/
- group: commercial
  title: ''
  type: Pricing
  url: https://relyence.com/pricing-request/
coverage:
  checked: '2026-11-09'
  detail: Help portal renders documentation via JavaScript and no OpenAPI, GraphQL, or other machine-readable contract could be retrieved.
  evidence:
  - status: 404
    url: https://help.relyence.com/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Relyence provides best‑in‑class reliability and quality software tools and services, including FMEA, FRACAS, Fault Tree analysis, reliability prediction, RBD, maintainability, Weibull analysis, and ALT. Their platform supports free trials and aims to improve product reliability across industries.
image: https://relyence.com/wp-content/uploads/2020/05/Relyence-Logo-200x200-1.png
layout: provider
modified: '2026-11-09'
name: Relyence
nav: Providers
network: true
overview: 'Relyence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reliability, Software, Tools, and Quality.


  Relyence''s developer surface includes signup flow, documentation, engineering blog, support, pricing, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relyence Domain Security
  slug: relyence-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Relyence Trust Center
  slug: relyence-trust-center
  summary_line: SOC 2, GDPR
slug: relyence
tags:
- Company
- Reliability
- Software
- Tools
- Quality
website: https://relyence.com/
---
