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
api_count: 1
apis:
- description: Lockchain.ai provides an AI‑native global digital assets intelligence and risk management platform for institutional investors.
  name: Lockchain API
  slug: lockchain-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/lockchain-ai/well-known/lockchain-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lockchain-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/lockchain-ai/well-known/lockchain-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lockchain-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lockchain-ai/hosts/lockchain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lockchain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lockchain-ai/vendors/lockchain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lockchain-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.lockchain.ai
- group: auth
  href: https://artifacts.apis.io/lockchain-ai/security/lockchain-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lockchain-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lockchain-ai/security/lockchain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lockchain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lockchain.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lockchain.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://lockchain.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lockchain.ai/privacy-policy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://lockchain.ai/security-policy
- group: commercial
  title: ''
  type: Legal
  url: https://lockchain.ai/legal
coverage:
  checked: '2026-12-06'
  detail: Provider docs are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: 403
    url: https://api.lockchain.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lockchain.ai provides an AI‑native global digital assets intelligence and risk management platform for institutional investors. It automates risk, compliance, and monitoring workflows, offering real‑time monitoring across assets, networks, protocols, and counterparties, and delivers customizable watchlists, scoring frameworks, and actionable insights to help institutions safely participate in digital assets.
image: https://www.lockchain.ai/home-rp.webp
layout: provider
modified: '2026-12-06'
name: Lockchain.ai
nav: Providers
network: true
overview: 'Lockchain.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Assets, Risk Management, and Institutional.


  Lockchain.ai''s developer surface includes documentation, engineering blog, legal docs, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lockchain-ai/lockchain-ai-2026-12-08T225143.png
security:
- kind: domain-security
  name: Lockchain.ai Domain Security
  slug: lockchain-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lockchain.ai Vulnerability Disclosure
  slug: lockchain-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lockchain-ai
tags:
- Company
- Artificial Intelligence
- Digital Assets
- Risk Management
- Institutional
website: https://lockchain.ai/
---
