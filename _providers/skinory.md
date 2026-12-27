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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Skinory (submitted as g2push) Agentic Access
  operation_count: 2
  slug: skinory-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://skinory.io
  baseurl_source: spec
  description: The Inventories API from Skinory (submitted as g2push) — 1 operation(s) for inventories.
  name: Skinory (submitted as g2push) Inventories API
  slug: skinory-inventories-api
- baseURL: https://skinory.io
  baseurl_source: spec
  description: The Inventory API from Skinory (submitted as g2push) — 1 operation(s) for inventory.
  name: Skinory (submitted as g2push) Inventory API
  slug: skinory-inventory-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://skinory.io/feed-en.xml
- group: agent
  href: https://artifacts.apis.io/skinory/agentic-access/skinory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skinory-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/skinory/rules/skinory-rules.yml
  title: ''
  type: Spectral
  url: rules/skinory-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://skinory.io/en/about
- group: design
  href: https://artifacts.apis.io/skinory/errors/skinory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skinory-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skinory/conformance/skinory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skinory-conformance.yml
- group: other
  href: https://artifacts.apis.io/skinory/overlays/skinory-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skinory-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skinory/llms/skinory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skinory-llms.txt
- group: auth
  href: https://artifacts.apis.io/skinory/well-known/skinory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skinory-security.txt
- group: agent
  href: https://artifacts.apis.io/skinory/well-known/skinory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skinory-well-known.yml
- group: other
  href: https://artifacts.apis.io/skinory/hosts/skinory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skinory-hosts.yml
- group: other
  href: https://artifacts.apis.io/skinory/vendors/skinory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skinory-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://skinory.io/en/news
- group: auth
  href: https://artifacts.apis.io/skinory/authentication/skinory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skinory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skinory/security/skinory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skinory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skinory/security/skinory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skinory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skinory.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skinory.io/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://skinory.io/en/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://skinory.io/en/developers
- group: other
  href: https://artifacts.apis.io/skinory/privacy/skinory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skinory-privacy-policy.yml
created: '2026-09-28'
description: Skinory offers a free, public read‑only JSON API delivering real‑time CS2 and CS:GO skin price data, historical price trends, Steam inventory valuation, and detailed statistics for professional teams and players. The service operates without authentication for basic limits, supports optional API keys for higher quotas, and enforces open CORS for client‑side use. Comprehensive documentation, including endpoint details, rate limits, and licensing information, is available at https://skinory.io/en/developers, with the full OpenAPI 3.1 specification provided at /api/openapi.json.
image: https://skinory.io/og/en.png?brand=skinory-wordmark-12
layout: provider
modified: '2026-10-06'
name: Skinory (submitted as g2push)
nav: Providers
network: true
overview: 'Skinory (submitted as g2push) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inventories API and Inventory API. Tagged areas include Company, Gaming, Skins, CS2, and CS:GO.


  The Skinory (submitted as g2push) catalog on APIs.io includes 1 Spectral governance ruleset.


  Skinory (submitted as g2push)''s developer surface includes authentication, documentation, getting-started guide, and 18 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Skinory (submitted as g2push) API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: skinory-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 35.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.71
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/skinory/skinory-2026-10-11T125954.png
security:
- kind: authentication
  name: Skinory (submitted as g2push) Authentication
  slug: skinory-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Skinory (submitted as g2push) Domain Security
  slug: skinory-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Skinory (submitted as g2push) Vulnerability Disclosure
  slug: skinory-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: skinory
tags:
- Company
- Gaming
- Skins
- CS2
- CS:GO
website: https://skinory.io/
---
