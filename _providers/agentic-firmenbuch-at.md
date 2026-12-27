---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Das gesamte österreichische Firmenbuch und deutsche Handelsregister in natürlicher Sprache durchsuchen: semantische Suche, Screening nach Finanzkennzahlen, Export als CSV.'
  name: Agentic Firmenbuch API
  slug: agentic-firmenbuch-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/agentic-firmenbuch-at/rate-limits/agentic-firmenbuch-at-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentic-firmenbuch-at-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentic-firmenbuch-at/plans/agentic-firmenbuch-at-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentic-firmenbuch-at-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/agentic-firmenbuch-at/security/agentic-firmenbuch-at-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentic-firmenbuch-at-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/agentic-firmenbuch-at/llms/agentic-firmenbuch-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentic-firmenbuch-at-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentic-firmenbuch-at/mcp/agentic-firmenbuch-at-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentic-firmenbuch-at-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentic-firmenbuch-at/well-known/agentic-firmenbuch-at-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentic-firmenbuch-at-security.txt
- group: auth
  href: https://artifacts.apis.io/agentic-firmenbuch-at/well-known/agentic-firmenbuch-at-agentic-firmenbuch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentic-firmenbuch-at-agentic-firmenbuch-security.txt
- group: agent
  href: https://artifacts.apis.io/agentic-firmenbuch-at/well-known/agentic-firmenbuch-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentic-firmenbuch-at-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentic-firmenbuch-at/hosts/agentic-firmenbuch-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentic-firmenbuch-at-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.agentic-firmenbuch.at/register
- group: auth
  href: https://artifacts.apis.io/agentic-firmenbuch-at/security/agentic-firmenbuch-at-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentic-firmenbuch-at-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentic-firmenbuch-at/security/agentic-firmenbuch-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentic-firmenbuch-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentic-firmenbuch.at/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agentic-firmenbuch.at/
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentic-firmenbuch.at/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agentic-firmenbuch.at/onboarding.html
- group: operate
  title: ''
  type: Support
  url: https://www.agentic-firmenbuch.at/sicherheit
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agentic-firmenbuch.at/preise.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentic-firmenbuch.at/impressum.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentic-firmenbuch.at/datenschutz.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jkbngb/agentic-firmenbuch
- group: other
  href: https://artifacts.apis.io/agentic-firmenbuch-at/privacy/agentic-firmenbuch-at-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentic-firmenbuch-at-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/agentic-firmenbuch-at/data-license/agentic-firmenbuch-at-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentic-firmenbuch-at-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: MCP endpoint https://app.agentic-firmenbuch.at/api/mcp returned 403, indicating the API is gated behind authentication.
  evidence:
  - status: 403
    url: https://app.agentic-firmenbuch.at/api/mcp
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Agentic-Firmenbuch.at provides a searchable interface to the entire Austrian Firmenbuch and German Handelsregister in natural language. Users can perform semantic searches, filter by financial metrics, and export results as CSV. The service offers credits starting at €50 plus VAT and a Pro plan at €79 per month plus VAT, targeting investors, M&A professionals, and researchers.
image: https://www.agentic-firmenbuch.at/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.agentic-firmenbuch.at.
  name: agentic-firmenbuch-at MCP Server
  slug: agentic-firmenbuch-at-mcp-yml
modified: '2026-10-29'
name: agentic-firmenbuch-at
nav: Providers
network: true
overview: 'agentic-firmenbuch-at is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finanzen, Firmenbuch, Österreich, Deutschland, and Daten.


  agentic-firmenbuch-at''s developer surface includes signup flow, documentation, getting-started guide, support, pricing, and 18 more developer resources.'
plans:
- name: agentic-firmenbuch-at Plans Pricing
  plan_count: 2
  slug: agentic-firmenbuch-at-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: agentic-firmenbuch-at Rate Limits
  slug: agentic-firmenbuch-at-rate-limits
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 28.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentic-firmenbuch-at/agentic-firmenbuch-at-2026-11-03T120357.png
security:
- kind: domain-security
  name: agentic-firmenbuch-at Domain Security
  slug: agentic-firmenbuch-at-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: agentic-firmenbuch-at Vulnerability Disclosure
  slug: agentic-firmenbuch-at-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agentic-firmenbuch-at
tags:
- Finanzen
- Firmenbuch
- Österreich
- Deutschland
- Daten
website: https://agentic-firmenbuch.at/
---
