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
- description: ICV Workflow Guides | Auditro Documentation
  name: Auditro API
  slug: auditro-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/auditro-co/llms/auditro-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auditro-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/auditro-co/well-known/auditro-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auditro-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/auditro-co/hosts/auditro-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auditro-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/auditro-co/vendors/auditro-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auditro-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auditro-co/security/auditro-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auditro-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auditro.co/
- group: docs
  title: ''
  type: Documentation
  url: https://auditro.co/docs/
- group: start
  title: ''
  type: Login
  url: https://app.auditro.co/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auditro.co/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://app.auditro.co/suppliers/register
- group: operate
  title: ''
  type: Support
  url: https://auditro.co/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auditro.co/terms/
- group: commercial
  href: https://artifacts.apis.io/auditro-co/terms/auditro-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auditro-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auditro-co/privacy/auditro-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auditro-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auditro-co/eligibility/auditro-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auditro-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auditro-co/ai-preferences/auditro-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auditro-co-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://auditro.co/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Auditro provides ICV and Emiratisation planning software for UAE companies, helping finance, HR, and procurement teams understand how Emirati hires and supplier spend affect MoHRE quota and In‑Country Value scores. The platform offers forecasting, compliance tracking, and evidence management for multi‑entity groups across Abu Dhabi, Dubai, and the wider UAE market.
image: https://auditro.co/socials/auditro-og.png
layout: provider
modified: '2026-11-02'
name: Auditro
nav: Providers
network: true
overview: 'Auditro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ICV, Emiratisation, Procurement, Finance, and Human Resources.


  Auditro''s developer surface includes documentation, signup flow, support, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 18.8
      score: 16.3
      weight: 0.15
    base: 17.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auditro-co/auditro-co-2026-12-08T193253.png
security:
- kind: domain-security
  name: Auditro Domain Security
  slug: auditro-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auditro-co
tags:
- ICV
- Emiratisation
- Procurement
- Finance
- Human Resources
- United Arab Emirates
- Score Planning
website: https://auditro.co/
---
