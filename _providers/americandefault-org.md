---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to American Default data (authentication required)
  name: American Default GraphQL API
  slug: american-default-graphql-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/americandefault-org/llms/americandefault-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/americandefault-org-llms.txt
- group: other
  href: https://artifacts.apis.io/americandefault-org/hosts/americandefault-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/americandefault-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/americandefault-org/vendors/americandefault-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/americandefault-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://americandefault.org/press/
- group: docs
  title: ''
  type: Documentation
  url: https://americandefault.org/guides/car-repossession-rates/
- group: operate
  title: ''
  type: ChangeLog
  url: https://americandefault.org/methodology/releases/
- group: auth
  href: https://artifacts.apis.io/americandefault-org/security/americandefault-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/americandefault-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://americandefault.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://americandefault.org/about/
- group: operate
  title: ''
  type: Support
  url: https://americandefault.org/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://americandefault.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://americandefault.org/terms/
- group: commercial
  href: https://artifacts.apis.io/americandefault-org/terms/americandefault-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/americandefault-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/americandefault-org/privacy/americandefault-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/americandefault-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/americandefault-org/eligibility/americandefault-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/americandefault-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/americandefault-org/ai-preferences/americandefault-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/americandefault-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/americandefault-org/data-license/americandefault-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/americandefault-org-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://americandefault.org/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-01'
  detail: GraphQL endpoint at https://americandefault.org/api/graphql requires authentication (401)
  evidence:
  - status: 401
    url: https://americandefault.org/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-01'
description: American Default Research is an independent data project that tracks U.S. household financial distress. It publishes the American Distress Index and provides county‑level, state‑level, and national distress scores, methodology, data sources, and analysis. The site offers free data downloads, visualizations, and research reports to help policymakers, journalists, and the public understand economic hardship trends.
image: https://americandefault.org/apple-touch-icon.png
layout: provider
modified: '2026-11-01'
name: American Default Research
nav: Providers
network: true
overview: 'American Default Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Research, Economics, and US.


  American Default Research''s developer surface includes documentation, changelog, getting-started guide, support, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/americandefault-org/americandefault-org-2026-12-08T192123.png
security:
- kind: authentication
  name: American Default Research Authentication
  slug: americandefault-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: American Default Research Domain Security
  slug: americandefault-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: americandefault-org
tags:
- Finance
- Data
- Research
- Economics
- US
website: https://americandefault.org/
---
