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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AuditFellow provides AI-powered audit methodology via MCP tools.
  name: AuditFellow API
  slug: auditfellow-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/auditfellow-app/plans/auditfellow-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auditfellow-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/auditfellow-app/llms/auditfellow-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditfellow-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/auditfellow-app/well-known/auditfellow-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auditfellow-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/auditfellow-app/hosts/auditfellow-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auditfellow-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/auditfellow-app/vendors/auditfellow-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auditfellow-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auditfellow-app/security/auditfellow-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditfellow-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auditfellow.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://auditfellow.app/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditfellow.app/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auditfellow.app/terms.html
- group: operate
  title: ''
  type: Support
  url: https://auditfellow.app/#contact
- group: commercial
  href: https://artifacts.apis.io/auditfellow-app/terms/auditfellow-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auditfellow-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auditfellow-app/privacy/auditfellow-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditfellow-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auditfellow-app/eligibility/auditfellow-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auditfellow-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auditfellow-app/ai-preferences/auditfellow-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auditfellow-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/auditfellow-app/data-license/auditfellow-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auditfellow-app-data-license.yml
created: '2026-11-02'
image: https://auditfellow.app/og/card.png
layout: provider
modified: '2026-11-02'
name: AuditFellow
nav: Providers
network: true
overview: 'AuditFellow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audit, Artificial Intelligence, Compliance, and Risk Management.


  AuditFellow''s developer surface includes pricing, support, and 14 more developer resources.'
plans:
- name: AuditFellow Plans Pricing
  plan_count: 1
  slug: auditfellow-app-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance: null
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
screenshot: https://apis.io/screenshots/auditfellow-app/auditfellow-app-2026-12-08T193249.png
security:
- kind: domain-security
  name: AuditFellow Domain Security
  slug: auditfellow-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: auditfellow-app
tags:
- Company
- Audit
- Artificial Intelligence
- Compliance
- Risk Management
- Automation
website: https://auditfellow.app/
---
