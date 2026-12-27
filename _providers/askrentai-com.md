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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/askrentai-com/llms/askrentai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askrentai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/askrentai-com/well-known/askrentai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askrentai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/askrentai-com/hosts/askrentai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askrentai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/askrentai-com/vendors/askrentai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askrentai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/askrentai-com/security/askrentai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askrentai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askrentai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://askrentai.com/rent-manager-api-access
- group: start
  title: ''
  type: GettingStarted
  url: https://askrentai.com/connect
- group: start
  title: ''
  type: SignUp
  url: https://askrentai.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askrentai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askrentai.com/privacy
- group: commercial
  href: https://artifacts.apis.io/askrentai-com/terms/askrentai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askrentai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askrentai-com/privacy/askrentai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askrentai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askrentai-com/eligibility/askrentai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askrentai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askrentai-com/ai-preferences/askrentai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askrentai-com-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: OpenAPI spec endpoints returned 401, indicating no public machine‑readable contract.
  evidence:
  - status: 401
    url: https://api.askrentai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AskRentAI provides an AI-powered interface for Rent Manager, enabling Claude, ChatGPT, Gemini, Grok, and custom AI agents to query live rental property data. Users can ask questions about portfolios, receive instant answers, and integrate AI-driven insights into their workflows. The service connects to Rent Manager MCP server, offering natural language access to property management information.
image: https://askrentai.com/og-image.png
layout: provider
modified: '2026-11-01'
name: AskRentAI
nav: Providers
network: true
overview: 'AskRentAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Real Estate, Property Management, and RentManager.


  AskRentAI''s developer surface includes documentation, getting-started guide, signup flow, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.5
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askrentai-com/askrentai-com-2026-12-08T193007.png
security:
- kind: domain-security
  name: AskRentAI Domain Security
  slug: askrentai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: askrentai-com
tags:
- Company
- Artificial Intelligence
- Real Estate
- Property Management
- RentManager
website: https://askrentai.com/
---
