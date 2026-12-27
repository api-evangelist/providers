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
- description: Documentation and support portal for Cognota Learning Operations platform.
  name: Cognota Help Center
  slug: cognota-help-center
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cognotalearnopssoftware/well-known/cognotalearnopssoftware-cognota-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cognotalearnopssoftware-cognota-security.txt
- group: commercial
  href: https://artifacts.apis.io/cognotalearnopssoftware/plans/cognotalearnopssoftware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cognotalearnopssoftware-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cognotalearnopssoftware/llms/cognotalearnopssoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cognotalearnopssoftware-llms.txt
- group: auth
  href: https://artifacts.apis.io/cognotalearnopssoftware/well-known/cognotalearnopssoftware-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cognotalearnopssoftware-help-security.txt
- group: agent
  href: https://artifacts.apis.io/cognotalearnopssoftware/well-known/cognotalearnopssoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cognotalearnopssoftware-well-known.yml
- group: other
  href: https://artifacts.apis.io/cognotalearnopssoftware/hosts/cognotalearnopssoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognotalearnopssoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/cognotalearnopssoftware/vendors/cognotalearnopssoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cognotalearnopssoftware-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cognota.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cognota.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.cognota.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://cognota.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://cognota.com/sign-up-cognota-assist-marketplace/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cognota.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://cognota.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://cognota.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cognota.com/en/articles/12241145-cognota-getting-started-toolkit
- group: docs
  title: ''
  type: Documentation
  url: https://help.cognota.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cognota
- group: auth
  href: https://artifacts.apis.io/cognotalearnopssoftware/security/cognotalearnopssoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognotalearnopssoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cognota.com
- group: commercial
  href: https://artifacts.apis.io/cognotalearnopssoftware/terms/cognotalearnopssoftware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cognotalearnopssoftware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cognotalearnopssoftware/privacy/cognotalearnopssoftware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cognotalearnopssoftware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cognotalearnopssoftware/eligibility/cognotalearnopssoftware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cognotalearnopssoftware-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cognotalearnopssoftware/ai-preferences/cognotalearnopssoftware-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cognotalearnopssoftware-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cognotalearnopssoftware/data-license/cognotalearnopssoftware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cognotalearnopssoftware-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: Help center pages are rendered via JavaScript and no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://help.cognota.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: Cognota is the first Learning Operations platform, helping L&D and talent professionals transform workforce enablement. It offers a unified LearnOps® operating system with features like workflow, marketplace, AI agents, and analytics, serving enterprise customers such as Truist, Sun Life, BMS, GE, and Ace Hardware.
image: https://cognota.com/wp-content/uploads/2026/09/capacity-callouts-signal-legend-transparent-shadow-matched.png
layout: provider
modified: '2026-10-09'
name: Cognotalearnopssoftware
nav: Providers
network: true
overview: 'Cognotalearnopssoftware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Learn Ops, Learning Operations, Talent Development, HR Software, and Marketplace.


  Cognotalearnopssoftware''s developer surface includes support, signup flow, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Cognotalearnopssoftware Plans Pricing
  plan_count: 1
  slug: cognotalearnopssoftware-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.1
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 32.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cognotalearnopssoftware/cognotalearnopssoftware-2026-11-03T124802.png
security:
- kind: domain-security
  name: Cognotalearnopssoftware Domain Security
  slug: cognotalearnopssoftware-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cognotalearnopssoftware
tags:
- Learn Ops
- Learning Operations
- Talent Development
- HR Software
- Marketplace
- AI Governance
website: https://cognota.com
---
