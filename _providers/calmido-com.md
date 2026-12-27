---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference listed at https://www.calmido.com/api but no documentation or spec is available.
  name: Calmido API
  slug: calmido-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/calmido-com/security/calmido-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/calmido-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/calmido-com/llms/calmido-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calmido-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/calmido-com/mcp/calmido-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calmido-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/calmido-com/well-known/calmido-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/calmido-com-security.txt
- group: auth
  href: https://artifacts.apis.io/calmido-com/well-known/calmido-com-calmido-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/calmido-com-calmido-security.txt
- group: agent
  href: https://artifacts.apis.io/calmido-com/well-known/calmido-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calmido-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/calmido-com/hosts/calmido-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calmido-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/calmido-com/vendors/calmido-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calmido-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.calmido.com/nl-en/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.calmido.com/nl-en/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.calmido.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.calmido.com/nl-en/privacy
- group: auth
  href: https://artifacts.apis.io/calmido-com/security/calmido-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/calmido-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calmido-com/security/calmido-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calmido-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calmido.com/
- group: commercial
  href: https://artifacts.apis.io/calmido-com/terms/calmido-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calmido-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calmido-com/privacy/calmido-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calmido-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calmido-com/eligibility/calmido-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calmido-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calmido-com/ai-preferences/calmido-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calmido-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calmido-com/data-license/calmido-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calmido-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: API reference page https://www.calmido.com/api returns 404, no machine‑readable spec found.
  evidence:
  - status: 404
    url: https://www.calmido.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Calmido is a Dutch company focused on protecting phone users from AI‑generated voice scams. It offers a free, privacy‑by‑design service that identifies callers using public business data, community reports and an open verification protocol. The platform works across Android, iOS and web, requiring no account to receive warnings. Calmido emphasizes European‑first principles, does not sell data, and provides an open API for phone‑number lookup and scam detection.
image: https://www.calmido.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.calmido.com.
  name: Calmido MCP Server
  slug: calmido-com-mcp-yml
modified: '2026-11-04'
name: Calmido
nav: Providers
network: true
overview: Calmido is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Security, and Privacy.
random_paper: 13
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calmido-com/calmido-com-2026-12-08T195233.png
security:
- kind: domain-security
  name: Calmido Domain Security
  slug: calmido-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Calmido Vulnerability Disclosure
  slug: calmido-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: calmido-com
tags:
- Company
- Artificial Intelligence
- Voice
- Security
- Privacy
website: https://calmido.com/
---
