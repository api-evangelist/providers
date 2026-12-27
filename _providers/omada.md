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
    consent_identity: signal
    delegated_identity: served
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Omada Health provides virtual care programs; public documentation is limited to marketing pages without machine‑readable specifications.
  name: Omada Health API
  slug: omada-health-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/omada/well-known/omada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omada-well-known.yml
- group: other
  href: https://artifacts.apis.io/omada/hosts/omada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omada-hosts.yml
- group: other
  href: https://artifacts.apis.io/omada/vendors/omada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omada-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omadahealth.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.omadahealth.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omadahealth.com/
- group: auth
  title: ''
  type: Security
  url: https://www.omadahealth.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omadahealth.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.omadahealth.com/login
- group: auth
  href: https://artifacts.apis.io/omada/security/omada-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/omada-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/omada/security/omada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omadahealth.com/
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI, GraphQL or AsyncAPI spec could be retrieved.
  evidence:
  - status: 200
    url: https://go.omadahealth.com/?check-coverage&mt_source=B2B&mt_medium=omadasiteMAN&mt_campaign=WebPageHome_2503_BND&mt_series=01-2503-HeroGetStarted&mt_version=Standard_Prospectserage
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Omada Health, Inc. provides virtual care programs that combine human coaching, connected health devices, and digital lessons to help individuals manage chronic conditions such as diabetes, hypertension, and weight health. Through personalized health plans, a dedicated care team, and an online community, Omada supports users in achieving lasting lifestyle changes and improving health outcomes. The platform offers programs for pre‑diabetes, diabetes, hypertension, GLP‑1 support, and musculoskeletal health, partnering with employers and health plans to deliver covered, no‑cost services.
layout: provider
modified: '2026-12-17'
name: Omada
nav: Providers
network: true
overview: 'Omada is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Virtual Care, Chronic Conditions, Diabetes, and Hypertension.


  Omada''s developer surface includes support and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 14.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omada Domain Security
  slug: omada-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Omada Vulnerability Disclosure
  slug: omada-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: omada
tags:
- Health
- Virtual Care
- Chronic Conditions
- Diabetes
- Hypertension
website: https://www.omadahealth.com/
---
