---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Comfone''s Key2roam Hub lets Global Digital Platforms exchange Mobile User Authentication requests using A2P OTP SMS and API-based Silent Authentication Phone Number Verification (PNV) per GSMA TS.43, '
  name: Comfone Digital Identity (API-based Phone Number Verification)
  slug: comfone-digital-identity-api-based-phone-number-verification
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/comfone/security/comfone-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/comfone-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/comfone/conformance/comfone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comfone-conformance.yml
- group: auth
  href: https://artifacts.apis.io/comfone/well-known/comfone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comfone-security.txt
- group: agent
  href: https://artifacts.apis.io/comfone/well-known/comfone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comfone-well-known.yml
- group: other
  href: https://artifacts.apis.io/comfone/hosts/comfone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comfone-hosts.yml
- group: build
  href: https://artifacts.apis.io/comfone/integrations/comfone-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comfone-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/comfone/vendors/comfone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comfone-vendors.yml
- group: auth
  href: https://artifacts.apis.io/comfone/security/comfone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comfone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comfone/security/comfone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comfone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.comfone.com
- group: company
  title: ''
  type: Blog
  url: https://www.comfone.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comfone.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://pulse.comfone.com/portal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comfone-ag
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCDvV2f_ToZ7AQOUWawMrGhQ
- group: other
  href: https://artifacts.apis.io/comfone/privacy/comfone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comfone-privacy-policy.yml
created: '2026-11-04'
description: Comfone AG (Comfone Ltd.), headquartered at Mingerstrasse 12 in Bern, Switzerland, has provided international mobile roaming solutions since 1997. Its services for mobile network operators include IPX Services (an IP interconnection ecosystem), data and financial Clearing Services (including Phoenix), the Key2roam Roaming Hub with 500+ networks and 80,000+ connections, a Data Management Service, M2M detection and End2End monetisation, a Sponsored Roaming Solution and value-added services. Customers use the Comfone Pulse portal. No public developer API documentation was found on comfone.com.
image: https://www.comfone.com/wp-content/uploads/2024/02/comfone-logo-square.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.comfone.com requiring OAuth.
  name: Comfone website MCP endpoint (WordPress MCP Adapter)
  slug: mcp-oauth-server
modified: '2026-11-04'
name: Comfone
nav: Providers
network: true
overview: 'Comfone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Roaming, IPX, and Clearing Services.


  Comfone''s developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
plans:
- name: Comfone Plans Pricing
  plan_count: 0
  slug: comfone-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Comfone Rate Limits
  slug: comfone-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 20.4
      score: 24.3
      weight: 0.15
    base: 15.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 70.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Comfone Domain Security
  slug: comfone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Comfone Vulnerability Disclosure
  slug: comfone-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: comfone
tags:
- Company
- Telecommunications
- Roaming
- IPX
- Clearing Services
- Mobile Network Operators
- M2M
- Switzerland
website: https://www.comfone.com
---
