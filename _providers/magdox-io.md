---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only MCP endpoint that lets a member connect their own AI tool (Claude, Cursor, Visual Studio Code) with a personal key valid up to 90 days, to read what that member can already see in FDIE. Host
  name: FDIE by Magdox MCP Endpoint
  slug: fdie-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/magdox-io/mcp/magdox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/magdox-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/magdox-io/plans/magdox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magdox-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/magdox-io/llms/magdox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magdox-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/magdox-io/well-known/magdox-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magdox-io-security.txt
- group: auth
  href: https://artifacts.apis.io/magdox-io/well-known/magdox-io-console-us-magdox-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magdox-io-console-us-magdox-io-security.txt
- group: auth
  href: https://artifacts.apis.io/magdox-io/well-known/magdox-io-console-in-magdox-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magdox-io-console-in-magdox-io-security.txt
- group: auth
  href: https://artifacts.apis.io/magdox-io/well-known/magdox-io-console-eu-magdox-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magdox-io-console-eu-magdox-io-security.txt
- group: agent
  href: https://artifacts.apis.io/magdox-io/well-known/magdox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magdox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/magdox-io/hosts/magdox-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/magdox-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/magdox-io/integrations/magdox-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/magdox-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/magdox-io/vendors/magdox-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/magdox-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://magdox.io/security/advisories/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Magdox
- group: auth
  href: https://artifacts.apis.io/magdox-io/security/magdox-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magdox-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/magdox-io/security/magdox-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magdox-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magdox-io/security/magdox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magdox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magdox.io/
- group: company
  title: ''
  type: Blog
  url: https://magdox.io/blog/
- group: start
  title: ''
  type: Login
  url: https://console.in.magdox.io/sign-in/
- group: operate
  title: ''
  type: Support
  url: https://magdox.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magdox.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magdox.io/legal/terms/
- group: other
  title: ''
  type: DataResidency
  url: https://magdox.io/trust/data-location/
- group: other
  title: ''
  type: Subprocessors
  url: https://magdox.io/legal/dpa/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://magdox.io/trust/vulnerabilities-incidents/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://magdox.io/legal/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://console.eu.magdox.io/mcp
  - status: 401
    url: https://console.in.magdox.io/mcp
  - status: 200
    url: https://magdox.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: MAGDOX Private Limited (India) makes FDIE by Magdox (Firmware Delta Intelligence Engine), a hosted firmware and code security service for makers of IP cameras, NVRs, routers, gateways, doorbells and other connected devices. It unpacks firmware images, builds CycloneDX and SPDX SBOMs, matches components to NVD, OSV, CISA KEV and EPSS, finds hard-coded secrets and failing security checks, compares releases, monitors shipped releases and prepares compliance evidence for the EU CRA, EN 18031, UK PSTI, India's ER-01 and NCCS ITSAR. Customers reach it through regional consoles (India, EU, US), a customer-only API with CI tokens for release gates, and a read-only MCP endpoint for their own AI tools; access is by request, with no self-service sign-up.
image: https://magdox.io/og-image.png?v=14
layout: provider
mcp_servers:
- description: 'Magdox''s privacy policy documents an MCP endpoint for FDIE by Magdox: a member creates a personal key (valid at most 90 days) so their own AI tool (Claude, Cursor, Visual Studio Code) can read, read-o'
  name: FDIE by Magdox MCP endpoint
  slug: fdie-by-magdox-mcp-endpoint
modified: '2026-12-25'
name: Magdox
nav: Providers
network: true
overview: 'Magdox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Firmware Security, IoT Security, SBOM, and Vulnerability Management.


  Magdox''s developer surface includes engineering blog, support, and 24 more developer resources.'
plans:
- name: Magdox Plans Pricing
  plan_count: 2
  slug: magdox-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Magdox Rate Limits
  slug: magdox-io-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magdox Domain Security
  slug: magdox-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Magdox Vulnerability Disclosure
  slug: magdox-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Magdox Trust Center
  slug: magdox-io-trust-center
  summary_line: trust center published
slug: magdox-io
tags:
- Company
- Firmware Security
- IoT Security
- SBOM
- Vulnerability Management
- Compliance
- MCP
website: https://magdox.io/
---
