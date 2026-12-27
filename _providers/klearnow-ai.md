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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/klearnow-ai/llms/klearnow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klearnow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/klearnow-ai/well-known/klearnow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klearnow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/klearnow-ai/hosts/klearnow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klearnow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/klearnow-ai/vendors/klearnow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klearnow-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klearnow.ai/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://klearnow.ai/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.klearnow.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klearnow.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://klearnow.ai/news
- group: auth
  href: https://artifacts.apis.io/klearnow-ai/security/klearnow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klearnow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klearnow.ai
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite probing known hosts.
  evidence:
  - status: unreachable
    url: https://api.klearnow.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: KlearNow.AI provides AI‑driven trade compliance and customs brokerage solutions, turning documents into filing‑ready data, offering a global trade data platform, and delivering managed trade services. Their products include KlearData, KlearHub, and Managed Trade, helping freight forwarders, customs brokers, and self‑filers automate clearance workflows, reduce errors, and gain real‑time import visibility.
image: https://klearnow.ai/wp-content/uploads/2026/03/KlearNow-Logo-Final_KN-Logo-2-Horizontal.png
layout: provider
modified: '2026-12-05'
name: KlearNow.AI
nav: Providers
network: true
overview: 'KlearNow.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trade, Compliance, Artificial Intelligence, and Customs.


  KlearNow.AI''s developer surface includes support and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/klearnow-ai/klearnow-ai-2026-12-08T223003.png
security:
- kind: domain-security
  name: KlearNow.AI Domain Security
  slug: klearnow-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: klearnow-ai
tags:
- Company
- Trade
- Compliance
- Artificial Intelligence
- Customs
website: https://klearnow.ai
---
