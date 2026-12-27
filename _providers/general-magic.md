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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/general-magic/well-known/general-magic-cal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/general-magic-cal-security.txt
- group: other
  href: https://artifacts.apis.io/general-magic/vendors/general-magic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/general-magic-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.generalmagic.insure/
- group: operate
  href: https://artifacts.apis.io/general-magic/changelog/general-magic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/general-magic-changelog.yml
- group: other
  href: https://artifacts.apis.io/general-magic/a2a/general-magic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/general-magic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/general-magic/well-known/general-magic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/general-magic-well-known.yml
- group: other
  href: https://artifacts.apis.io/general-magic/hosts/general-magic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/general-magic-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://generalmagic.inc/support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.generalmagic.insure/edward/admin/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.generalmagic.insure
- group: auth
  href: https://artifacts.apis.io/general-magic/security/general-magic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-magic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generalmagic.inc
- group: company
  title: ''
  type: Blog
  url: https://generalmagic.inc/blog
- group: company
  title: ''
  type: Press
  url: https://generalmagic.inc/press
- group: start
  title: ''
  type: Login
  url: https://app.generalmagic.insure
- group: start
  title: ''
  type: DemoSchedule
  url: https://cal.com/opensesame-jai/30min
- group: company
  title: ''
  type: Careers
  url: https://generalmagic.inc/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://generalmagic.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generalmagic.inc/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/general-magic/terms/general-magic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-magic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-magic/privacy/general-magic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-magic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-magic/eligibility/general-magic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-magic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/general-magic/ai-preferences/general-magic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/general-magic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/general-magic/data-license/general-magic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-magic-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Docs pages return JavaScript shells and no machine‑readable spec was found.
  evidence:
  - status: 307
    url: https://app.generalmagic.insure/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: General Magic provides an AI operating system for insurance brokerages, delivering insurance‑specific artificial intelligence that automates underwriting, servicing, and quality assurance. Their platform enables brokerages to deploy AI agents across messaging channels, improving customer experience, reducing manual effort, and scaling operations without expanding staff. The company focuses on modernizing insurance workflows with AI‑driven insights and automation, targeting the insurance industry’s unique regulatory and operational challenges.
image: https://framerusercontent.com/assets/T9jTY7FIRZMnEzoLInjZmulEuCw.png
layout: provider
modified: '2026-10-29'
name: General Magic
nav: Providers
network: true
overview: 'General Magic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Brokerage, and Automation.


  General Magic''s developer surface includes documentation, changelog, support, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 16.6
      score: 18.4
      weight: 0.15
    base: 25.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 37.2
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 25.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-magic/general-magic-2026-11-03T132548.png
security:
- kind: domain-security
  name: General Magic Domain Security
  slug: general-magic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: general-magic
tags:
- Company
- Artificial Intelligence
- Insurance
- Brokerage
- Automation
website: https://generalmagic.inc
---
