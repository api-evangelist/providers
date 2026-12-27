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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/askmyev-com/plans/askmyev-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askmyev-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://askmyev.com/privacy/
- group: agent
  href: https://artifacts.apis.io/askmyev-com/llms/askmyev-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askmyev-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/askmyev-com/well-known/askmyev-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askmyev-com-security.txt
- group: agent
  href: https://artifacts.apis.io/askmyev-com/well-known/askmyev-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askmyev-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/askmyev-com/hosts/askmyev-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askmyev-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/askmyev-com/vendors/askmyev-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askmyev-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askmyev.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://askmyev.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askmyev.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://askmyev.com/start/signin
- group: docs
  title: ''
  type: Documentation
  url: https://askmyev.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://askmyev.com/setup/
- group: auth
  href: https://artifacts.apis.io/askmyev-com/security/askmyev-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/askmyev-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askmyev-com/security/askmyev-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askmyev-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askmyev.com/
- group: commercial
  href: https://artifacts.apis.io/askmyev-com/terms/askmyev-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askmyev-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askmyev-com/privacy/askmyev-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askmyev-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askmyev-com/eligibility/askmyev-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askmyev-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askmyev-com/ai-preferences/askmyev-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askmyev-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askmyev-com/data-license/askmyev-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askmyev-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation pages.
  evidence:
  - status: 404
    url: https://api.askmyev.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AskMyEV provides an AI-powered assistant for Tesla owners, integrating ChatGPT, Claude, Grok, and Cursor to analyze vehicle data. Users can query battery health, range, charging costs, tire pressure, and alerts through a read‑only interface. The service offers a free trial and aims to simplify Tesla data insights with conversational AI.
image: https://askmyev.com/og/askmyev.jpg
layout: provider
modified: '2026-11-01'
name: AskMyEV
nav: Providers
network: true
overview: 'AskMyEV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tesla, Automotive, and Assistant.


  AskMyEV''s developer surface includes support, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: AskMyEV Plans Pricing
  plan_count: 2
  slug: askmyev-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 24.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askmyev-com/askmyev-com-2026-12-08T193003.png
security:
- kind: domain-security
  name: AskMyEV Domain Security
  slug: askmyev-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AskMyEV Vulnerability Disclosure
  slug: askmyev-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: askmyev-com
tags:
- Company
- Artificial Intelligence
- Tesla
- Automotive
- Assistant
website: https://askmyev.com/
---
