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
- description: Insurance API for contractors offering quote, policy, and COI services. Documentation is at the Guides page.
  name: Acolite API
  slug: acolite-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://acolite.ai/privacy
- group: agent
  href: https://artifacts.apis.io/acolite/llms/acolite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acolite-llms.txt
- group: auth
  href: https://artifacts.apis.io/acolite/well-known/acolite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/acolite-security.txt
- group: agent
  href: https://artifacts.apis.io/acolite/well-known/acolite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acolite-well-known.yml
- group: other
  href: https://artifacts.apis.io/acolite/hosts/acolite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acolite-hosts.yml
- group: other
  href: https://artifacts.apis.io/acolite/vendors/acolite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acolite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acolite.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acolite.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://acolite.ai/guides
- group: auth
  href: https://artifacts.apis.io/acolite/security/acolite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acolite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acolite/security/acolite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acolite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acolite.ai
coverage:
  checked: '2026-12-07'
  detail: Guides page lists insurance services but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://acolite.ai/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Acolite provides AI‑powered insurance brokerage tailored for the construction industry. It aggregates quotes from over ten carriers, including admitted markets and specialty surplus‑lines, delivering rapid COI issuance in under a minute. The platform offers a single point of contact, transparent carrier information on each quote, and automated renewal shopping to keep rates competitive. By leveraging AI, Acolite streamlines policy binding, risk assessment, and compliance for contractors and tradespeople, ensuring faster, clearer coverage decisions.
layout: provider
modified: '2026-12-06'
name: Acolite
nav: Providers
network: true
overview: 'Acolite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Artificial Intelligence, Brokerage, and Construction.


  Acolite''s developer surface includes documentation and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 16.6
      score: 17.5
      weight: 0.15
    base: 13.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acolite/acolite-2026-12-08T090916.png
security:
- kind: domain-security
  name: Acolite Domain Security
  slug: acolite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Acolite Vulnerability Disclosure
  slug: acolite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: acolite
tags:
- Company
- Insurance
- Artificial Intelligence
- Brokerage
- Construction
website: https://acolite.ai
---
