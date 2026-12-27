---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FreeSign Agentic Access
  operation_count: 2
  slug: free-sign-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://free-sign.com
  baseurl_source: declared
  description: The Consent API from FreeSign — 1 operation(s) for consent.
  name: FreeSign Consent API
  slug: free-sign-com-consent-api
- baseURL: https://free-sign.com
  baseurl_source: declared
  description: The Envelopes API from FreeSign — 1 operation(s) for envelopes.
  name: FreeSign Envelopes API
  slug: free-sign-com-envelopes-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/free-sign-com/capabilities/free-sign-com-capability-edges.yml
  title: FreeSign Business Capability Map
  type: CapabilityMap
  url: capabilities/free-sign-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/free-sign-com/agentic-access/free-sign-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/free-sign-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/free-sign-com/plans/free-sign-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/free-sign-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/free-sign-com/rules/free-sign-com-rules.yml
  title: ''
  type: Spectral
  url: rules/free-sign-com-rules.yml
- group: design
  href: https://artifacts.apis.io/free-sign-com/errors/free-sign-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/free-sign-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/free-sign-com/conformance/free-sign-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/free-sign-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/free-sign-com/llms/free-sign-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/free-sign-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/free-sign-com/mcp/free-sign-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/free-sign-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/free-sign-com/well-known/free-sign-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/free-sign-com-security.txt
- group: agent
  href: https://artifacts.apis.io/free-sign-com/well-known/free-sign-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/free-sign-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/free-sign-com/hosts/free-sign-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/free-sign-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/free-sign-com/vendors/free-sign-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/free-sign-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://free-sign.com/trust
- group: operate
  title: ''
  type: Support
  url: https://free-sign.com/support
- group: auth
  title: ''
  type: Security
  url: https://free-sign.com/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://free-sign.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://free-sign.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://free-sign.com/guides/
- group: auth
  href: https://artifacts.apis.io/free-sign-com/security/free-sign-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/free-sign-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/free-sign-com/security/free-sign-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/free-sign-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://free-sign.com/
created: '2026-11-08'
description: FreeSign provides a free in-browser electronic signature service that never uploads PDFs. It hashes documents locally, captures signer intent with OTP, issues per‑user certificates, and adds OpenTimestamps proof, delivering a standard PAdES‑B‑T signed PDF verifiable in Adobe Reader, OpenSSL and pyHanko. The platform supports 29 languages, requires no account, and runs entirely in the browser, targeting EU eIDAS AES and US ESIGN/UETA compliance.
image: https://free-sign.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at free-sign.com.
  name: FreeSign MCP Server
  slug: free-sign-com-mcp-yml
modified: '2026-11-08'
name: FreeSign
nav: Providers
network: true
overview: 'FreeSign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Consent API and Envelopes API. Tagged areas include E-Signature, Free Software, Browser App, and Open Source.


  The FreeSign catalog on APIs.io includes 1 Spectral governance ruleset.


  FreeSign''s developer surface includes support, pricing, documentation, and 18 more developer resources.'
plans:
- name: FreeSign Plans Pricing
  plan_count: 2
  slug: free-sign-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: FreeSign API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: free-sign-com-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 47.3
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 9.5
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/free-sign-com/free-sign-com-2026-12-08T210727.png
security:
- kind: domain-security
  name: FreeSign Domain Security
  slug: free-sign-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FreeSign Vulnerability Disclosure
  slug: free-sign-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: free-sign-com
tags:
- E-Signature
- Free Software
- Browser App
- Open Source
website: https://free-sign.com/
---
