---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Brainattic knowledge base, documented at the provider's docs site.
  name: Brainattic API
  slug: brainattic-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/brainattic-ai/authentication/brainattic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brainattic-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/brainattic-ai/llms/brainattic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainattic-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/brainattic-ai/well-known/brainattic-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainattic-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/brainattic-ai/well-known/brainattic-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainattic-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/brainattic-ai/well-known/brainattic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainattic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/brainattic-ai/hosts/brainattic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainattic-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brainattic.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://brainattic.ai/support
- group: auth
  title: ''
  type: Security
  url: https://brainattic.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainattic.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.brainattic.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://brainattic.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/brainattic-ai/security/brainattic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brainattic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brainattic-ai/security/brainattic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainattic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainattic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://brainattic.ai/docs
- group: commercial
  href: https://artifacts.apis.io/brainattic-ai/terms/brainattic-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brainattic-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brainattic-ai/privacy/brainattic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brainattic-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brainattic-ai/eligibility/brainattic-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brainattic-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brainattic-ai/ai-preferences/brainattic-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brainattic-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brainattic-ai/data-license/brainattic-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brainattic-ai-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Docs pages are served as HTML rendered by JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://brainattic.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Brainattic provides a governed knowledge base that teams and AI agents can read and write. It operates over an MCP with hybrid search and customizable rules, supporting Claude, ChatGPT, and Mistral. The platform emphasizes data governance, security, and seamless integration for enterprise knowledge management.
image: https://brainattic.ai/assets/brainattic-og.png
layout: provider
modified: '2026-11-02'
name: brainattic
nav: Providers
network: true
overview: 'brainattic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Base, Artificial Intelligence, Enterprise, Governance, and MCP.


  brainattic''s developer surface includes authentication, support, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 25.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: brainattic Authentication
  slug: brainattic-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: brainattic Domain Security
  slug: brainattic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: brainattic Vulnerability Disclosure
  slug: brainattic-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brainattic-ai
tags:
- Knowledge Base
- Artificial Intelligence
- Enterprise
- Governance
- MCP
- Company
website: https://brainattic.ai/
---
