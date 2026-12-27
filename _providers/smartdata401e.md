---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.smartdatainc.com/compliance/
- group: agent
  href: https://artifacts.apis.io/smartdata401e/llms/smartdata401e-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartdata401e-llms.txt
- group: other
  href: https://artifacts.apis.io/smartdata401e/hosts/smartdata401e-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartdata401e-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartdatainc.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartdatainc.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/smartdata401e/security/smartdata401e-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartdata401e-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartdata401e/security/smartdata401e-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartdata401e-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartdatainc.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://smartdatainc.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Smartdata401e provides AI‑enabled custom software development and platform engineering services, delivering healthcare software solutions and enterprise SaaS applications to organizations in healthcare, financial services, retail, real‑estate, transportation and other industries. The company combines domain expertise, reusable components and AI‑driven automation to modernise existing systems and build new intelligent applications.
image: https://dkk4qeqny48s0.cloudfront.net/wp-content/uploads/2025/02/sD-logo.png
layout: provider
modified: '2026-12-21'
name: Smartdata401e
nav: Providers
network: true
overview: Smartdata401e is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Custom Software Development, Healthcare Software, Enterprise Saas, and Platform Engineering.
plans:
- name: Smartdata401e Plans Pricing
  plan_count: 0
  slug: smartdata401e-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Smartdata401e Rate Limits
  slug: smartdata401e-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smartdata401e Domain Security
  slug: smartdata401e-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Smartdata401e Trust Center
  slug: smartdata401e-trust-center
  summary_line: HIPAA, GDPR
slug: smartdata401e
tags:
- Artificial Intelligence
- Custom Software Development
- Healthcare Software
- Enterprise Saas
- Platform Engineering
- IoT
- Fintech
- Digital Commerce
website: https://smartdatainc.com
---
