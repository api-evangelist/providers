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
- description: Referrizer provides a marketing automation API documented at the Business portal. No machine‑readable OpenAPI spec was found; the documentation is HTML only.
  name: Referrizer API
  slug: referrizer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/referrizer/llms/referrizer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/referrizer-llms.txt
- group: agent
  href: https://artifacts.apis.io/referrizer/well-known/referrizer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/referrizer-well-known.yml
- group: other
  href: https://artifacts.apis.io/referrizer/hosts/referrizer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/referrizer-hosts.yml
- group: other
  href: https://artifacts.apis.io/referrizer/vendors/referrizer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/referrizer-vendors.yml
- group: build
  href: https://artifacts.apis.io/referrizer/packages/referrizer-packages.yml
  title: ''
  type: SDKs
  url: packages/referrizer-packages.yml
- group: build
  href: https://artifacts.apis.io/referrizer/packages/referrizer-packages.yml
  title: ''
  type: Packages
  url: packages/referrizer-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.referrizer.com/
- group: start
  title: ''
  type: Login
  url: https://app.referrizer.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://support.referrizer.com/category/welcome-to-referrizer/getting-started
- group: auth
  href: https://artifacts.apis.io/referrizer/security/referrizer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/referrizer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://referrizer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://business.referrizer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://business.referrizer.com/
- group: company
  title: ''
  type: Blog
  url: https://business.referrizer.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.referrizer.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://business.referrizer.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: API reference page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://business.referrizer.com/api-docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Referrizer provides marketing automation solutions for small businesses, offering tools for referrals, reviews, AI voice agents, offers, reputation management, lead management, loyalty programs, email and text marketing, and smart line communications. Their platform helps businesses capture leads, retain customers, and automate interactions across multiple channels, aiming to increase revenue and streamline marketing efforts.
image: https://business.referrizer.com/wp-content/uploads/2025/02/website-icon.png
layout: provider
modified: '2026-11-16'
name: Referrizer
nav: Providers
network: true
overview: 'Referrizer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing Automation, Referral Marketing, Reputation Management, Lead Management, and Loyalty Program.


  Referrizer''s developer surface includes support, getting-started guide, documentation, engineering blog, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 20.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Referrizer Domain Security
  slug: referrizer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: referrizer
tags:
- Marketing Automation
- Referral Marketing
- Reputation Management
- Lead Management
- Loyalty Program
- Email Marketing
- SMS Marketing
- AI Assistant
website: https://referrizer.com/
---
