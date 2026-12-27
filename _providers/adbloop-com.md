---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/adbloop-com/plans/adbloop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adbloop-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/adbloop-com/authentication/adbloop-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adbloop-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/adbloop-com/llms/adbloop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adbloop-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/adbloop-com/well-known/adbloop-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adbloop-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adbloop-com/hosts/adbloop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adbloop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adbloop-com/vendors/adbloop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adbloop-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adbloop.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adbloop.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://adbloop.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://adbloop.com/meta-ads-mcp-setup/
- group: auth
  href: https://artifacts.apis.io/adbloop-com/security/adbloop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adbloop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adbloop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://adbloop.com/#pricing
- group: operate
  title: ''
  type: Contact
  url: https://adbloop.com/#contact
- group: start
  title: ''
  type: SignUp
  url: https://app.adbloop.com/signup
- group: commercial
  href: https://artifacts.apis.io/adbloop-com/terms/adbloop-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adbloop-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adbloop-com/privacy/adbloop-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adbloop-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adbloop-com/eligibility/adbloop-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adbloop-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adbloop-com/ai-preferences/adbloop-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adbloop-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adbloop-com/data-license/adbloop-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adbloop-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.adbloop.com/mcp
  - status: 200
    url: https://adbloop.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Adbloop is a Meta Verified technology provider that enables users to bulk‑create Facebook and Instagram advertising campaigns directly from Google Sheets, a web dashboard, or AI assistants like Claude and ChatGPT. Offering over 150 campaign templates, the platform automates ad creation, dynamic creative testing, and management in under two minutes per campaign, all for a flat $19 per month. The service targets marketers and agencies seeking rapid, scalable Meta ad deployment without the complexity of traditional Ads Manager.
image: https://adbloop.com/og-image.png
layout: provider
modified: '2026-10-31'
name: Adbloop
nav: Providers
network: true
overview: 'Adbloop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Automation, Artificial Intelligence, and Software-as-a-Service.


  Adbloop''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Adbloop Plans Pricing
  plan_count: 4
  slug: adbloop-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/adbloop-com/adbloop-com-2026-12-08T091017.png
security:
- kind: authentication
  name: Adbloop Authentication
  slug: adbloop-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adbloop Domain Security
  slug: adbloop-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: adbloop-com
tags:
- Advertising
- Marketing
- Automation
- Artificial Intelligence
- Software-as-a-Service
- Company
website: https://adbloop.com/
---
