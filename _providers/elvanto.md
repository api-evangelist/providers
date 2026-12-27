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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Elvanto Agentic Access
  operation_count: 21
  slug: elvanto-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Accounts API from Elvanto — 2 operation(s) for accounts.
  name: Elvanto Accounts API
  slug: elvanto-accounts-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Accounts List All API from Elvanto — 1 operation(s) for accounts list all.
  name: Elvanto Accounts List All API
  slug: elvanto-accounts-list-all-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Accounts List API from Elvanto — 1 operation(s) for accounts list.
  name: Elvanto Accounts List API
  slug: elvanto-accounts-list-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Charge Once API from Elvanto — 1 operation(s) for charge once.
  name: Elvanto Charge Once API
  slug: elvanto-charge-once-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Charges API from Elvanto — 2 operation(s) for charges.
  name: Elvanto Charges API
  slug: elvanto-charges-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Charges List API from Elvanto — 1 operation(s) for charges list.
  name: Elvanto Charges List API
  slug: elvanto-charges-list-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Organizations API from Elvanto — 1 operation(s) for organizations.
  name: Elvanto Organizations API
  slug: elvanto-organizations-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Organizations List API from Elvanto — 1 operation(s) for organizations list.
  name: Elvanto Organizations List API
  slug: elvanto-organizations-list-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Payment Methods API from Elvanto — 2 operation(s) for payment methods.
  name: Elvanto Payment Methods API
  slug: elvanto-payment-methods-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Payment Methods List API from Elvanto — 1 operation(s) for payment methods list.
  name: Elvanto Payment Methods List API
  slug: elvanto-payment-methods-list-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Recurring API from Elvanto — 2 operation(s) for recurring.
  name: Elvanto Recurring API
  slug: elvanto-recurring-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Recurring List API from Elvanto — 1 operation(s) for recurring list.
  name: Elvanto Recurring List API
  slug: elvanto-recurring-list-api
- baseURL: https://tithelydev.com/api/v1
  baseurl_source: declared
  description: The Refunds API from Elvanto — 1 operation(s) for refunds.
  name: Elvanto Refunds API
  slug: elvanto-refunds-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/elvanto/agentic-access/elvanto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elvanto-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/elvanto/plans/elvanto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elvanto-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elvanto/rules/elvanto-rules.yml
  title: ''
  type: Spectral
  url: rules/elvanto-rules.yml
- group: agent
  href: https://artifacts.apis.io/elvanto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elvanto/conventions/elvanto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elvanto-conventions.yml
- group: auth
  href: https://artifacts.apis.io/elvanto/authentication/elvanto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elvanto-authentication.yml
- group: design
  href: https://artifacts.apis.io/elvanto/conformance/elvanto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elvanto-conformance.yml
- group: other
  href: https://artifacts.apis.io/elvanto/hosts/elvanto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elvanto-hosts.yml
- group: other
  href: https://artifacts.apis.io/elvanto/vendors/elvanto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elvanto-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.elvanto.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elvanto
- group: start
  title: ''
  type: GettingStarted
  url: https://www.elvanto.com/api/getting-started
- group: auth
  href: https://artifacts.apis.io/elvanto/security/elvanto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elvanto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elvanto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.elvanto.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://help.elvanto.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elvanto.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://get.tithe.ly/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://get.tithe.ly/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.elvanto.com/
coverage:
  checked: '2026-11-16'
  detail: The developer portal page https://www.elvanto.com/api/ returns HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.elvanto.com/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Elvanto provides an all‑inclusive, cloud‑based church management solution that helps churches administer members, coordinate worship, manage pastoral care, children and youth programs, and handle financial giving. The platform offers integrated tools for administration, worship planning, volunteer scheduling, and reporting, all without extra add‑on modules or hidden charges.
image: https://cdn.elvanto.com/img/banner.jpg
layout: provider
modified: '2026-11-16'
name: Elvanto
nav: Providers
network: true
overview: 'Elvanto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Accounts List All API, Accounts List API, and 10 more. Tagged areas include Church Management, Software, Software-as-a-Service, Cloud, and Non-Profit.


  The Elvanto catalog on APIs.io includes 1 Spectral governance ruleset.


  Elvanto''s developer surface includes authentication, support, getting-started guide, documentation, pricing, and 15 more developer resources.'
plans:
- name: Elvanto Plans Pricing
  plan_count: 6
  slug: elvanto-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Elvanto API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: elvanto-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 60.3
    developer_ergonomics: 48.3
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elvanto Authentication
  slug: elvanto-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Elvanto Domain Security
  slug: elvanto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: elvanto-create-account
  slug: elvanto-create-account
  url: https://artifacts.apis.io/elvanto/skills/elvanto-create-account.md
slug: elvanto
tags:
- Church Management
- Software
- Software-as-a-Service
- Cloud
- Non-Profit
website: https://elvanto.com/
---
