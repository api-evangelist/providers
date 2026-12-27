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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/alertchecker-com/well-known/alertchecker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alertchecker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/alertchecker-com/hosts/alertchecker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alertchecker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/alertchecker-com/vendors/alertchecker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alertchecker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alertchecker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alertchecker.com/privacy
- group: auth
  href: https://artifacts.apis.io/alertchecker-com/security/alertchecker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alertchecker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alertchecker.com/
- group: company
  title: ''
  type: Blog
  url: https://alertchecker.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://alertchecker.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://alertchecker.com/help
- group: operate
  title: ''
  type: Contact
  url: https://alertchecker.com/contact
- group: commercial
  href: https://artifacts.apis.io/alertchecker-com/terms/alertchecker-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alertchecker-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alertchecker-com/privacy/alertchecker-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alertchecker-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alertchecker-com/eligibility/alertchecker-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alertchecker-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alertchecker-com/ai-preferences/alertchecker-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alertchecker-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alertchecker-com/data-license/alertchecker-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alertchecker-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public API or documentation found; attempts to locate OpenAPI, GraphQL, or docs returned 404 pages.
  evidence:
  - status: 404
    url: https://alertchecker.com/redoc
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: AlertChecker is a web‑based service that lets users ask a simple yes/no question or describe a condition in natural language. It continuously monitors relevant public web information and notifies users by email or browser push when the answer changes to “yes”. Launched in September 2025, the platform supports natural‑language condition monitoring, public‑web data tracking, and multi‑channel alerts.
image: https://alertchecker.com/logo-icon.png
layout: provider
modified: '2026-11-01'
name: AlertChecker
nav: Providers
network: true
overview: 'AlertChecker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Notification, Natural-Language, Web, and Alerts.


  AlertChecker''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.15
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/alertchecker-com/alertchecker-com-2026-12-08T191901.png
security:
- kind: domain-security
  name: AlertChecker Domain Security
  slug: alertchecker-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alertchecker-com
tags:
- Monitoring
- Notification
- Natural-Language
- Web
- Alerts
website: https://alertchecker.com/
---
