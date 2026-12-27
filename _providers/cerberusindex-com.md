---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cerberusindex-com/llms/cerberusindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cerberusindex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cerberusindex-com/a2a/cerberusindex-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cerberusindex-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/cerberusindex-com/hosts/cerberusindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cerberusindex-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cerberusindex.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cerberusindex.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/cerberusindex-com/security/cerberusindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerberusindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cerberusindex.com/
- group: commercial
  href: https://artifacts.apis.io/cerberusindex-com/terms/cerberusindex-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cerberusindex-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cerberusindex-com/privacy/cerberusindex-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerberusindex-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cerberusindex-com/eligibility/cerberusindex-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cerberusindex-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cerberusindex-com/data-license/cerberusindex-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cerberusindex-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the provider's hosts.
  evidence:
  - status: 404
    url: https://cerberusindex.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: 'Paste any XRP Ledger token for a free safety verdict. The only XRPL safety service that publishes its own hit rate: across 388 tracked launches, tokens this screen rejected died 3.2x more often than tokens it passed (38% vs 12% dead or drained after 69 days). Free for people, MCP-native for AI agents. One call before any irreversible action. AI agents pay per call (USDC via x402, no account, no API key) for live safety verdicts: XRPL token rug-checks, cross-chain address risk, pre-sign transaction intent, and endpoint & tool-poisoning trust — the full four-layer suite, live now.'
image: https://cerberusindex.com/og-card.png
layout: provider
modified: '2026-11-03'
name: Cerberus Index
nav: Providers
network: true
overview: Cerberus Index is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Safety, XRPL, and Tokens.
random_paper: 39
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cerberusindex-com/cerberusindex-com-2026-12-08T195731.png
security:
- kind: domain-security
  name: Cerberus Index Domain Security
  slug: cerberusindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cerberusindex-com
tags:
- Company
- Artificial Intelligence
- Safety
- XRPL
- Tokens
- Autonomous Agents
website: https://cerberusindex.com/
---
