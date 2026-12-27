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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rapidratings/well-known/rapidratings-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rapidratings-help-security.txt
- group: agent
  href: https://artifacts.apis.io/rapidratings/well-known/rapidratings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapidratings-well-known.yml
- group: other
  href: https://artifacts.apis.io/rapidratings/hosts/rapidratings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rapidratings-hosts.yml
- group: other
  href: https://artifacts.apis.io/rapidratings/vendors/rapidratings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rapidratings-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rapidratings.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.rapidratings.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.rapidratings.com/network/signup?clientCode=rVf9kZ-1926
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapidratings.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.rapidratings.com/our-insights/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.rapidratings.com/company/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.rapidratings.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.rapidratings.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RapidRatings
- group: auth
  href: https://artifacts.apis.io/rapidratings/security/rapidratings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidratings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rapidratings.com/
- group: commercial
  href: https://artifacts.apis.io/rapidratings/terms/rapidratings-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rapidratings-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rapidratings/privacy/rapidratings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapidratings-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rapidratings/eligibility/rapidratings-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rapidratings-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rapidratings/ai-preferences/rapidratings-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rapidratings-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rapidratings/data-license/rapidratings-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rapidratings-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://rapidratings.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: RapidRatings provides enterprise‑level risk management solutions that assess supply‑chain, third‑party, and credit risk for businesses. Their platform offers tools such as Financial Health Ratings (FHR), RiskPulse, ActionPath, and MCP integration to help companies evaluate and improve the financial stability of suppliers and partners. RapidRatings also offers professional services, workshops, and a badge program to support risk mitigation and compliance across industries.
image: https://cdn.prod.website-files.com/6344850f6651847c3d7112cb/6448c237de882e63dba203de_RR%20Opengraph_1.png
layout: provider
modified: '2026-10-21'
name: RapidRatings
nav: Providers
network: true
overview: 'RapidRatings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Risk Management, Supply Chain, Credit, and Third Party.


  RapidRatings'' developer surface includes support, signup flow, documentation, and 17 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rapidratings/rapidratings-2026-11-03T141937.png
security:
- kind: domain-security
  name: RapidRatings Domain Security
  slug: rapidratings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rapidratings
tags:
- Company
- Risk Management
- Supply Chain
- Credit
- Third Party
website: https://rapidratings.com/
---
