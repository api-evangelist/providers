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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Beltic services (no public OpenAPI spec discovered).
  name: Beltic API
  slug: beltic-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/beltic/changelog/beltic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beltic-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.beltic.com/security
- group: design
  href: https://artifacts.apis.io/beltic/conformance/beltic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beltic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beltic/well-known/beltic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beltic-well-known.yml
- group: other
  href: https://artifacts.apis.io/beltic/hosts/beltic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beltic-hosts.yml
- group: other
  href: https://artifacts.apis.io/beltic/vendors/beltic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beltic-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.beltic.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.beltic.com/changelog
- group: auth
  href: https://artifacts.apis.io/beltic/security/beltic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beltic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/beltic/security/beltic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beltic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beltic.com
- group: operate
  title: ''
  type: Support
  url: https://www.beltic.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.beltic.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beltichq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.beltic.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beltic.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beltic.com/legal/privacy
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the provider's documented API host.
  evidence:
  - status: 403
    url: https://api.beltic.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Beltic provides AI‑native verification infrastructure that secures agent traffic across websites, APIs, and MCP servers. It offers real‑time visibility, policy enforcement, and automated risk assessment, helping platforms detect and block fraudulent or unauthorized agents while enabling seamless user experiences. Backed by Norwest Venture Partners, Beltic aims to make agentic interactions trustworthy and transparent.
image: https://www.beltic.com/og?title=Infrastructure%20for%20incoming%20agent%20traffic
layout: provider
modified: '2026-12-10'
name: Beltic
nav: Providers
network: true
overview: 'Beltic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Verification, Security, and Agent Traffic.


  Beltic''s developer surface includes changelog, support, engineering blog, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 42.9
  previous_composite: 23.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beltic Domain Security
  slug: beltic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Beltic Trust Center
  slug: beltic-trust-center
  summary_line: SOC 2, ISO 27001
slug: beltic
tags:
- Company
- Artificial Intelligence
- Verification
- Security
- Agent Traffic
website: https://beltic.com
---
