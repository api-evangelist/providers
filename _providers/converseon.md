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
- group: agent
  href: https://artifacts.apis.io/converseon/llms/converseon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/converseon-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/converseon
- group: other
  href: https://artifacts.apis.io/converseon/hosts/converseon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/converseon-hosts.yml
- group: other
  href: https://artifacts.apis.io/converseon/vendors/converseon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/converseon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/converseon/security/converseon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converseon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://converseon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://converseon.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://converseon.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://converseon.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://converseon.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://converseon.com/support
- group: company
  title: ''
  type: Blog
  url: https://converseon.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://converseon.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://converseon.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://converseon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://converseon.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/converseon/workspace
coverage:
  checked: '2026-12-18'
  detail: API reference page returns only HTML with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://converseon.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Converseon provides AI‑powered natural language processing solutions that help enterprises extract actionable insights from unstructured data such as social media, news, and voice‑of‑customer content. Their platform offers trusted model governance, customizable and pre‑built models, and a suite of analytics tools to improve data quality, enable predictive intelligence, and support market research workflows. Converseon serves sectors including finance, consumer goods, and public relations, delivering scalable, secure, and compliant AI services.
image: https://converseon.com/wp-content/uploads/2024/12/Group-31.png
layout: provider
modified: '2026-10-10'
name: Converseon
nav: Providers
network: true
overview: 'Converseon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Natural Language Processing, Analytics, and Enterprise.


  Converseon''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 13.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/converseon/converseon-2026-11-03T125300.png
security:
- kind: domain-security
  name: Converseon Domain Security
  slug: converseon-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: converseon
tags:
- Company
- Artificial Intelligence
- Natural Language Processing
- Analytics
- Enterprise
website: https://converseon.com/
---
