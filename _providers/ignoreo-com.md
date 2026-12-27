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
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: IGNOREO Agentic Access
  operation_count: 23
  slug: ignoreo-com-agentic-access
  summary_line: 23 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Backgammon API from IGNOREO — 1 operation(s) for backgammon.
  name: IGNOREO Backgammon API
  slug: ignoreo-com-backgammon-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Chess API from IGNOREO — 1 operation(s) for chess.
  name: IGNOREO Chess API
  slug: ignoreo-com-chess-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Email Check API from IGNOREO — 1 operation(s) for email check.
  name: IGNOREO Email Check API
  slug: ignoreo-com-email-check-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Free API from IGNOREO — 6 operation(s) for free.
  name: IGNOREO Free API
  slug: ignoreo-com-free-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Id Check API from IGNOREO — 1 operation(s) for id check.
  name: IGNOREO Id Check API
  slug: ignoreo-com-id-check-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Lockbox API from IGNOREO — 9 operation(s) for lockbox.
  name: IGNOREO Lockbox API
  slug: ignoreo-com-lockbox-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Page Proof API from IGNOREO — 1 operation(s) for page proof.
  name: IGNOREO Page Proof API
  slug: ignoreo-com-page-proof-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Privacy Guard API from IGNOREO — 1 operation(s) for privacy guard.
  name: IGNOREO Privacy Guard API
  slug: ignoreo-com-privacy-guard-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Site Check API from IGNOREO — 1 operation(s) for site check.
  name: IGNOREO Site Check API
  slug: ignoreo-com-site-check-api
- baseURL: https://ignoreo.com
  baseurl_source: declared
  description: The Vin Check API from IGNOREO — 1 operation(s) for vin check.
  name: IGNOREO Vin Check API
  slug: ignoreo-com-vin-check-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/ignoreo-com/agentic-access/ignoreo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ignoreo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ignoreo-com/rules/ignoreo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ignoreo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ignoreo-com/errors/ignoreo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ignoreo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ignoreo-com/conformance/ignoreo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ignoreo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ignoreo-com/llms/ignoreo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ignoreo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ignoreo-com/hosts/ignoreo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ignoreo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ignoreo-com/vendors/ignoreo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ignoreo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ignoreo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ignoreo.com/s/privacy-guard
- group: auth
  href: https://artifacts.apis.io/ignoreo-com/security/ignoreo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignoreo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ignoreo.com/
created: '2026-11-12'
description: IGNOREO provides small add‑ons that let AI agents pay for themselves safely. The platform offers pay‑per‑use tools with no sign‑up or subscription, focusing on privacy, security and easy integration for developers.
layout: provider
modified: '2026-11-12'
name: IGNOREO
nav: Providers
network: true
overview: 'IGNOREO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Backgammon API, Chess API, Email Check API, and 7 more. Tagged areas include Artificial Intelligence, Tools, Pay-per-use, Privacy, and Security.


  The IGNOREO catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: IGNOREO API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: ignoreo-com-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ignoreo-com/ignoreo-com-2026-12-08T215938.png
security:
- kind: domain-security
  name: IGNOREO Domain Security
  slug: ignoreo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ignoreo-com
tags:
- Artificial Intelligence
- Tools
- Pay-per-use
- Privacy
- Security
website: https://ignoreo.com/
---
