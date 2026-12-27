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
  band: human-only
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/heimdall-power/llms/heimdall-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heimdall-power-llms.txt
- group: auth
  href: https://artifacts.apis.io/heimdall-power/well-known/heimdall-power-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heimdall-power-security.txt
- group: auth
  href: https://artifacts.apis.io/heimdall-power/well-known/heimdall-power-heimdallpower-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heimdall-power-heimdallpower-security.txt
- group: agent
  href: https://artifacts.apis.io/heimdall-power/well-known/heimdall-power-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heimdall-power-well-known.yml
- group: build
  href: https://artifacts.apis.io/heimdall-power/packages/heimdall-power-packages.yml
  title: ''
  type: SDKs
  url: packages/heimdall-power-packages.yml
- group: build
  href: https://artifacts.apis.io/heimdall-power/packages/heimdall-power-packages.yml
  title: ''
  type: Packages
  url: packages/heimdall-power-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.heimdallpower.com/trust-center
- group: operate
  title: ''
  type: Support
  url: https://www.heimdallpower.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.heimdallpower.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.heimdallpower.com/news/nrk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heimdallpower
- group: auth
  href: https://artifacts.apis.io/heimdall-power/security/heimdall-power-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heimdall-power-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/heimdall-power/hosts/heimdall-power-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heimdall-power-hosts.yml
- group: other
  href: https://artifacts.apis.io/heimdall-power/vendors/heimdall-power-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/heimdall-power-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heimdall-power/security/heimdall-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heimdall-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heimdallpower.com
- group: company
  title: ''
  type: About
  url: https://www.heimdallpower.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heimdallpower.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.heimdallpower.com/contact
- group: other
  title: ''
  type: Solutions
  url: https://www.heimdallpower.com/solutions
coverage:
  checked: '2026-12-03'
  detail: Heimdall Power's website provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.heimdallpower.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Heimdall Power helps utilities optimize the power grid with real-time sensors and software for smarter capacity management. The company provides advanced analytics, forecasting, and automated control solutions to improve grid reliability, reduce outages, and enable efficient energy distribution across regions.
image: https://cdn.prod.website-files.com/6837014cb4393ef80839a179/68d2b1ba79c041a7661d3616_HeimdallPower_OpenGraph.png
layout: provider
modified: '2026-12-03'
name: Heimdall Power
nav: Providers
network: true
overview: 'Heimdall Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Utilities, Grid, and Analytics.


  Heimdall Power''s developer surface includes support and 19 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 13.2
      score: 19.2
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.9
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heimdall-power/heimdall-power-2026-12-08T214205.png
security:
- kind: domain-security
  name: Heimdall Power Domain Security
  slug: heimdall-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Heimdall Power Vulnerability Disclosure
  slug: heimdall-power-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: heimdall-power
tags:
- Company
- Energy
- Utilities
- Grid
- Analytics
- Software
website: https://heimdallpower.com
---
