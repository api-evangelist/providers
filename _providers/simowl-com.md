---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://simowl.com/api/public/v1
  baseurl_source: declared
  description: 'Read-only catalog of SimOwl prepaid, data-only travel eSIMs. Each plan has a buy_url: the page opens with the plan selected, the person enters their email and pays; the eSIM QR code arrives by email w'
  name: SimOwl travel eSIM API V1 API
  slug: simowl-travel-esim-api-v1-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/simowl-com/plans/simowl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simowl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simowl-com/rules/simowl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/simowl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/simowl-com/conventions/simowl-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/simowl-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/simowl-com/conventions/simowl-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simowl-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simowl-com/authentication/simowl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simowl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/simowl-com/errors/simowl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simowl-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simowl-com/conformance/simowl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simowl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simowl-com/llms/simowl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simowl-com-llms.txt
- group: other
  href: https://artifacts.apis.io/simowl-com/hosts/simowl-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simowl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/simowl-com/vendors/simowl-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simowl-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simowl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simowl.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://simowl.com/esim-wholesale
- group: docs
  title: ''
  type: APIReference
  url: https://simowl.com/wholesale/api-docs
- group: auth
  href: https://artifacts.apis.io/simowl-com/security/simowl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simowl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simowl.com
- group: docs
  title: ''
  type: Documentation
  url: https://simowl.com/api/public/v1/openapi.json
created: '2026-12-21'
description: SimOwl provides prepaid, data‑only travel eSIMs for over 200 countries and multi‑country regions. Customers can purchase an eSIM online, receive a QR code by email within minutes, and install it on compatible unlocked phones. The service offers flexible plans, no roaming fees, and the ability to top‑up data anytime without reinstalling.
image: https://simowl.com/api/og?t=SimOwl&s=SimOwl%3A+travel+eSIM+for+200%2B+countries
layout: provider
modified: '2026-12-21'
name: SimOwl
nav: Providers
network: true
overview: 'SimOwl publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: travel eSIM API V1 API. Tagged areas include Travel, eSIM, Prepaid, and Mobile Data.


  The SimOwl catalog on APIs.io includes 1 Spectral governance ruleset.


  SimOwl''s developer surface includes authentication, getting-started guide, API reference, documentation, and 13 more developer resources.'
plans:
- name: SimOwl Plans Pricing
  plan_count: 17
  slug: simowl-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: SimOwl API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: simowl-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 42.7
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SimOwl Authentication
  slug: simowl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SimOwl Domain Security
  slug: simowl-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: simowl-com
tags:
- Travel
- eSIM
- Prepaid
- Mobile Data
website: https://simowl.com
---
