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
    openapi_examples: partial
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
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Pay-per-call HTTP tools for AI agents: QR code images, web page extraction, metadata and file hosting.'
  name: QRCode.Pub API
  slug: qrcodepub-api
- baseURL: https://qrcode.pub
  baseurl_source: declared
  description: 'Pay-per-call HTTP tools for AI agents: QR code images, web page → Markdown extraction, page metadata and 30-day file hosting. Pay per call with USDC — x402 (Base or Solana) or MPP (USDC.e on Tempo, US'
  name: QRCode.Pub tools for agents Api API
  slug: qrcode-pub-tools-for-agents-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/qrcode-pub/rules/qrcode-pub-rules.yml
  title: ''
  type: Spectral
  url: rules/qrcode-pub-rules.yml
- group: design
  href: https://artifacts.apis.io/qrcode-pub/errors/qrcode-pub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qrcode-pub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qrcode-pub/conformance/qrcode-pub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrcode-pub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qrcode-pub/llms/qrcode-pub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrcode-pub-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrcode-pub/mcp/qrcode-pub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qrcode-pub-mcp.yml
- group: other
  href: https://artifacts.apis.io/qrcode-pub/hosts/qrcode-pub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrcode-pub-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrcode-pub/vendors/qrcode-pub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrcode-pub-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qrcode-pub/security/qrcode-pub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrcode-pub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrcode.pub/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrcode.pub/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrcode.pub/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://qrcode.pub/qr-code-api
created: '2026-11-22'
description: QRCode.Pub provides dynamic QR codes that never expire, allowing users to pay once and edit the destination link at any time without subscription. The service offers both free static QR codes and paid dynamic codes with unlimited scans, analytics, and no scan caps. It targets individuals, businesses, and agencies needing flexible QR solutions for menus, flyers, and more.
layout: provider
mcp_servers:
- description: Remote MCP server at qrcode.pub.
  name: QRCode.Pub MCP Server
  slug: qrcode-pub-mcp-yml
modified: '2026-11-22'
name: QRCode.Pub
nav: Providers
network: true
overview: 'QRCode.Pub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including tools for agents Api API, and 1 more. Tagged areas include QR Codes, Dynamic, Marketing, and Software-as-a-Service.


  The QRCode.Pub catalog on APIs.io includes 1 Spectral governance ruleset.


  QRCode.Pub''s developer surface includes API reference and 11 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: QRCode.Pub API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: qrcode-pub-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 45.8
    developer_ergonomics: 7.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: QRCode.Pub Domain Security
  slug: qrcode-pub-domain-security
  summary_line: TLSv1.3
slug: qrcode-pub
tags:
- QR Codes
- Dynamic
- Marketing
- Software-as-a-Service
website: https://qrcode.pub/
---
