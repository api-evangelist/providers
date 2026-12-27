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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Finster AI offers modular APIs for financial workflows, enabling query agents, transformation, and composable services.
  name: Finster AI Developer Platform
  slug: finster-ai-developer-platform
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/finster-ai/vendors/finster-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finster-ai-vendors.yml
- group: design
  href: https://artifacts.apis.io/finster-ai/conformance/finster-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finster-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finster-ai/llms/finster-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finster-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/finster-ai/well-known/finster-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finster-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/finster-ai/hosts/finster-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finster-ai-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.finster.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finster.ai/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finster.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.finster.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finster.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.finster.ai/resources/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.finster.ai/solutions/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finster.ai/
- group: auth
  href: https://artifacts.apis.io/finster-ai/security/finster-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finster-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finster.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.finster.ai/mcp
  - status: 403
    url: https://api.finster.ai/mcp
  - status: 200
    url: https://www.finster.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-01'
description: Finster AI is an AI-native finance platform that provides enterprise‑grade artificial intelligence solutions for investment banking, asset management, and private credit firms. It automates data synthesis, analysis, and presentation, delivering precise, traceable insights at deal speed while maintaining rigorous security and privacy standards. The platform integrates with existing workflows, offers customizable AI agents, and supports secure, on‑premise deployment for regulated financial institutions.
image: https://framerusercontent.com/images/Rfu0EoWaIShlzkqmfHHT5beec0.png
layout: provider
modified: '2026-12-01'
name: Finster AI
nav: Providers
network: true
overview: 'Finster AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Enterprise, and Automation.


  Finster AI''s developer surface includes documentation and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 18.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finster AI Domain Security
  slug: finster-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finster-ai
tags:
- Company
- Artificial Intelligence
- Finance
- Enterprise
- Automation
website: https://www.finster.ai/
---
