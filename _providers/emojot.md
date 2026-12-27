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
- description: Emojot provides a suite of customer experience solutions; the developer portal lists API documentation but no machine‑readable spec was found.
  name: Emojot API
  slug: emojot-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/emojot/conformance/emojot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emojot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emojot/llms/emojot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emojot-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emojot.com/terms-of-service/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.emojot.com/
- group: other
  href: https://artifacts.apis.io/emojot/hosts/emojot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emojot-hosts.yml
- group: other
  href: https://artifacts.apis.io/emojot/vendors/emojot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/emojot-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emojot/security/emojot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emojot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emojot.com/
coverage:
  checked: '2026-12-21'
  detail: Docs are served as HTML shells; no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL found despite probing common spec URLs.
  evidence:
  - status: 403
    url: https://api.emojot.com/openapi.json
  - status: 404
    url: https://emojot.com/openapi.json
  - status: 404
    url: https://ws.emojot.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Emojist is an AI‑powered customer experience platform that helps businesses capture feedback, analyze sentiment, and drive real‑time engagement across all touchpoints. The company offers smart solutions to reimagine customer interactions, providing tools for surveys, chat, and analytics, all accessible via a developer portal. While the portal lists API documentation, no machine‑readable spec was found during probing.
image: https://emojot.com/wp-content/uploads/2025/03/Home-_-Cover-1024x569.webp
layout: provider
modified: '2026-12-01'
name: Emojot
nav: Providers
network: true
overview: 'Emojot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Experience, Feedback, and Analytics.


  Emojot''s developer surface includes documentation and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 12.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.9
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emojot Domain Security
  slug: emojot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emojot
tags:
- Company
- Artificial Intelligence
- Customer Experience
- Feedback
- Analytics
website: https://emojot.com/
---
