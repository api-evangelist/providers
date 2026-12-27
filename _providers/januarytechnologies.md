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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via the help portal, but no machine‑readable specification (OpenAPI/GraphQL/AsyncAPI) was found.
  name: January API
  slug: january-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/januarytechnologies/well-known/januarytechnologies-january-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/januarytechnologies-january-security.txt
- group: auth
  href: https://artifacts.apis.io/januarytechnologies/security/januarytechnologies-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/januarytechnologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/januarytechnologies/well-known/januarytechnologies-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/januarytechnologies-www-security.txt
- group: auth
  href: https://artifacts.apis.io/januarytechnologies/well-known/januarytechnologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/januarytechnologies-security.txt
- group: agent
  href: https://artifacts.apis.io/januarytechnologies/well-known/januarytechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/januarytechnologies-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.january.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.january.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.january.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://help.january.com/
- group: auth
  href: https://artifacts.apis.io/januarytechnologies/security/januarytechnologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/januarytechnologies-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/januarytechnologies/hosts/januarytechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/januarytechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/januarytechnologies/vendors/januarytechnologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/januarytechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/januarytechnologies/security/januarytechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/januarytechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://january.com
coverage:
  checked: '2026-12-23'
  detail: documentation pages are reachable but no machine‑readable API specification (OpenAPI/GraphQL/AsyncAPI) was attempted and not found
  evidence:
  - status: 200
    url: https://help.january.com/hc/en-us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: 'Januarytechnologies is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-04'
name: Januarytechnologies
nav: Providers
network: true
overview: 'Januarytechnologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Debt Collection, Creditors, Fintech, and Compliance.


  Januarytechnologies'' developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/januarytechnologies/januarytechnologies-2026-12-08T221605.png
security:
- kind: domain-security
  name: Januarytechnologies Domain Security
  slug: januarytechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Januarytechnologies Vulnerability Disclosure
  slug: januarytechnologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: januarytechnologies
tags:
- Debt Collection
- Creditors
- Fintech
- Compliance
website: https://january.com
---
