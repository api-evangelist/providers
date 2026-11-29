---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Syllogi Agentic Access
  operation_count: 26
  slug: syllogi-eu-agentic-access
  summary_line: 26 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: AI search, question answering with source references and AI summaries. Rate-limited and counted against the AI quota of the plan or the trial.
  name: Syllogi AI API
  slug: syllogi-eu-ai-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Alert subscriptions on acts, prefixes, document types or searches, and the organisation's Atom/RSS change feed.
  name: Syllogi Alerts API
  slug: syllogi-eu-alerts-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: EU legal acts by CELEX number, the change history of the stored text and consolidated versions as valid on a day.
  name: Syllogi Documents API
  slug: syllogi-eu-documents-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Full-text search over metadata and stored text in English and German, EuroVoc terms and collection statistics.
  name: Syllogi Search API
  slug: syllogi-eu-search-api
- baseURL: https://api.syllogi.eu
  baseurl_source: declared
  description: Signed outbound webhooks for new and changed acts.
  name: Syllogi Webhooks API
  slug: syllogi-eu-webhooks-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.syllogi.eu/llms.txt
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/agentic-access/syllogi-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/syllogi-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/rules/syllogi-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/syllogi-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/vocabulary/syllogi-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/syllogi-eu-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/security/syllogi-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/syllogi-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/errors/syllogi-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/syllogi-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/syllogi-eu/conformance/syllogi-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syllogi-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/llms/syllogi-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syllogi-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syllogi-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syllogi-eu-api-security.txt
- group: agent
  href: https://artifacts.apis.io/syllogi-eu/well-known/syllogi-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syllogi-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/syllogi-eu/hosts/syllogi-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syllogi-eu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/authentication/syllogi-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syllogi-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/security/syllogi-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/syllogi-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/syllogi-eu/security/syllogi-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syllogi-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syllogi.eu
- group: docs
  title: ''
  type: Documentation
  url: https://www.syllogi.eu/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.syllogi.eu/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syllogi.eu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syllogi.eu/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.syllogi.eu/support
created: '2026-11-22'
description: 'EU law from official sources as an API: EUR‑Lex and EASA documents with metadata and, for about 84,000 of about 235,000 acts, full text in English and German, consolidated versions of key acts as valid on a day with article‑level diffs, search and AI search with source references, alerts, signed webhooks and an Atom/RSS change feed. Also available as a read‑only MCP server for AI assistants.'
image: https://www.syllogi.eu/og-image.png
layout: provider
modified: '2026-11-22'
name: Syllogi
nav: Providers
network: true
overview: 'Syllogi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI API, Alerts API, Documents API, and 2 more. Tagged areas include EU Law, Legislation, Search, Webhook, and Company.


  The Syllogi catalog on APIs.io includes 1 Spectral governance ruleset.


  Syllogi''s developer surface includes API reference, authentication, documentation, pricing, support, and 17 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Syllogi API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: syllogi-eu-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 39.8
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Syllogi Authentication
  slug: syllogi-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Syllogi Domain Security
  slug: syllogi-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Syllogi Vulnerability Disclosure
  slug: syllogi-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: syllogi-eu
tags:
- EU Law
- Legislation
- Search
- Webhook
- Company
website: https://www.syllogi.eu
---
