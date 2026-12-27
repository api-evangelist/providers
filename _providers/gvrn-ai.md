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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for GVRN AI services
  name: GVRN API
  slug: gvrn-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gvrn-ai/llms/gvrn-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gvrn-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/gvrn-ai/hosts/gvrn-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gvrn-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gvrn-ai/vendors/gvrn-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gvrn-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.gvrn.ai/login
- group: auth
  href: https://artifacts.apis.io/gvrn-ai/security/gvrn-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gvrn-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gvrn.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gvrn.ai/services
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gvrn.ai/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.gvrn.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gvrn.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gvrn.ai/privacy-policy
coverage:
  checked: '2026-11-11'
  detail: Docs at https://docs.gvrn.ai/ return HTML shells for spec URLs, preventing machine‑readable OpenAPI discovery.
  evidence:
  - status: 200
    url: https://docs.gvrn.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GVRN provides AI and Web3 legal services for crypto founders, offering fractional general counsel, pre‑TGE advisory, fundraising legal, regulatory advisory across multiple jurisdictions, and accounting. The firm helps startups incorporate, structure token launches, and maintain compliance, leveraging expertise in crypto law, corporate secretarial duties, and offshore entity formation.
image: https://www.gvrn.ai/og-image.png
layout: provider
modified: '2026-11-10'
name: GVRN
nav: Providers
network: true
overview: 'GVRN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Cryptocurrency, Artificial Intelligence, Web3, and Services.


  GVRN''s developer surface includes documentation, getting-started guide, support, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.18
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gvrn-ai/gvrn-ai-2026-12-08T213715.png
security:
- kind: domain-security
  name: GVRN Domain Security
  slug: gvrn-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gvrn-ai
tags:
- Legal Tech
- Cryptocurrency
- Artificial Intelligence
- Web3
- Services
- Company
website: https://www.gvrn.ai/
---
