---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://gowjbijsfzikvjduqwpz.supabase.co/functions/v1/api/v1
  baseurl_source: declared
  description: 'HiveLearn API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HiveLearn API
  slug: hivelearn-app-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hivelearn-app/plans/hivelearn-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hivelearn-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hivelearn-app/rules/hivelearn-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hivelearn-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hivelearn-app/vocabulary/hivelearn-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hivelearn-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hivelearn-app/conformance/hivelearn-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hivelearn-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hivelearn-app/llms/hivelearn-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivelearn-app-llms.txt
- group: other
  href: https://artifacts.apis.io/hivelearn-app/hosts/hivelearn-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hivelearn-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hivelearn-app/vendors/hivelearn-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hivelearn-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hivelearn.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://hivelearn.app/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hivelearn.app/privacy
- group: auth
  href: https://artifacts.apis.io/hivelearn-app/security/hivelearn-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivelearn-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hivelearn.app/
- group: docs
  title: ''
  type: Documentation
  url: https://hivelearn.app/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://hivelearn.app/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hivelearn.app/getting-started
- group: operate
  title: ''
  type: Support
  url: https://hivelearn.app/support
- group: company
  title: ''
  type: Blog
  url: https://hivelearn.app/blog
coverage:
  checked: '2026-11-11'
  detail: API documentation page returns HTML without a machine‑readable spec.
  evidence:
  - status: 200
    url: https://hivelearn.app/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HiveLearn is an all‑in‑one learning community platform that lets creators run courses, host live events, build community spaces, and process payments with no monthly fee until they start monetizing. The service includes integrated Slack, Discord, and Telegram notifications, gamified learning features, and a flexible pricing model that scales with usage, aiming to empower educators and creators to grow sustainable online education businesses.
image: https://hivelearn.app/og-image.png
layout: provider
modified: '2026-11-11'
name: HiveLearn
nav: Providers
network: true
overview: 'HiveLearn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, LMS, Community, Payments, and No-Code.


  The HiveLearn catalog on APIs.io includes 1 Spectral governance ruleset.


  HiveLearn''s developer surface includes signup flow, documentation, pricing, getting-started guide, support, engineering blog, and 11 more developer resources.'
plans:
- name: HiveLearn Plans Pricing
  plan_count: 5
  slug: hivelearn-app-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: HiveLearn API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: hivelearn-app-rules
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hivelearn-app/hivelearn-app-2026-12-08T214814.png
security:
- kind: domain-security
  name: HiveLearn Domain Security
  slug: hivelearn-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hivelearn-app
tags:
- Education
- LMS
- Community
- Payments
- No-Code
website: https://hivelearn.app/
---
