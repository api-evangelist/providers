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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VPN Proxy Checker Agentic Access
  operation_count: 2
  slug: vpnproxychecker-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Country, network, data center and Tor exit status of an IP address, free with no API key.
  name: IP Lookup API
  slug: ip-lookup-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/vpnproxychecker-com/agentic-access/vpnproxychecker-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vpnproxychecker-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vpnproxychecker-com/rules/vpnproxychecker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vpnproxychecker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vpnproxychecker-com/json-ld/vpnproxychecker-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vpnproxychecker-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vpnproxychecker-com/vocabulary/vpnproxychecker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vpnproxychecker-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vpnproxychecker-com/data-model/vpnproxychecker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vpnproxychecker-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vpnproxychecker-com/errors/vpnproxychecker-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vpnproxychecker-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vpnproxychecker-com/conformance/vpnproxychecker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vpnproxychecker-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vpnproxychecker-com/hosts/vpnproxychecker-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vpnproxychecker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vpnproxychecker-com/vendors/vpnproxychecker-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vpnproxychecker-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vpnproxychecker-com/security/vpnproxychecker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vpnproxychecker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vpnproxychecker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vpnproxychecker.com/ip-lookup-api
- group: docs
  title: ''
  type: APIReference
  url: https://vpnproxychecker.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vpnproxychecker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vpnproxychecker.com/privacy
created: '2026-12-25'
description: VPN Proxy Checker provides a free IP lookup API that returns the country, ASN, network type, cloud provider and Tor exit status for any public IPv4 or IPv6 address. No API key or account is required, and the service allows up to 100 requests per day per IP. The website also offers tools such as VPN detection, IP fraud scoring, WebRTC leak testing, and a VPN status checker. Documentation is publicly available and includes an OpenAPI specification.
image: https://vpnproxychecker.com/og.png
jsonld:
- class_count: 2
  name: Vpnproxychecker Com Context
  property_count: 11
  slug: vpnproxychecker-com-context
layout: provider
modified: '2026-12-25'
name: VPN Proxy Checker
nav: Providers
network: true
overview: 'VPN Proxy Checker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP, Lookup, VPN, and Proxy.


  The VPN Proxy Checker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VPN Proxy Checker''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: VPN Proxy Checker API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: vpnproxychecker-com-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VPN Proxy Checker Domain Security
  slug: vpnproxychecker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vpnproxychecker-com
tags:
- Company
- IP
- Lookup
- VPN
- Proxy
website: https://vpnproxychecker.com/
---
