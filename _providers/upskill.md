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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Upskill provides the Skylight AR platform API, but no machine‑readable contract was found.
  name: Upskill API
  slug: upskill-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/upskill/security/upskill-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/upskill-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upskill/well-known/upskill-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upskill-security.txt
- group: agent
  href: https://artifacts.apis.io/upskill/well-known/upskill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upskill-well-known.yml
- group: other
  href: https://artifacts.apis.io/upskill/hosts/upskill-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upskill-hosts.yml
- group: other
  href: https://artifacts.apis.io/upskill/vendors/upskill-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upskill-vendors.yml
- group: build
  href: https://artifacts.apis.io/upskill/packages/upskill-packages.yml
  title: ''
  type: SDKs
  url: packages/upskill-packages.yml
- group: build
  href: https://artifacts.apis.io/upskill/packages/upskill-packages.yml
  title: ''
  type: Packages
  url: packages/upskill-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.teamviewer.com/en/resources/trust-center/
- group: operate
  title: ''
  type: Support
  url: https://www.teamviewer.com/en/global/support/documents/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teamviewer.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamviewer.com/legal/privacy-and-cookies/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamviewer.com/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.teamviewer.com/en/global/company/press/
- group: start
  title: ''
  type: Login
  url: https://community.teamviewer.com/English/entry/signin
- group: other
  title: ''
  type: Leadership
  url: https://www.teamviewer.com/en/global/company/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.teamviewer.com/en-us/products/frontline/use-cases/training-onboarding/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.service.teamviewer.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamviewer
- group: auth
  href: https://artifacts.apis.io/upskill/security/upskill-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upskill-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upskill/security/upskill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upskill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamviewer.com/en/special/acquisitions/#Upskill
created: '2026-12-25'
description: Upskill, founded in 2010, provides an augmented reality platform called Skylight that integrates with TeamViewer Frontline to deliver real‑time visual assistance for industrial manufacturing, inspection, and audit use cases. The company operates offices in Tyson’s Corner, VA and Austin, TX, and continues to expand under TeamViewer ownership.
image: https://www.teamviewer.com/poster.png
layout: provider
modified: '2026-12-25'
name: Upskill
nav: Providers
network: true
overview: 'Upskill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Upskill''s developer surface includes support, pricing, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 23.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upskill Domain Security
  slug: upskill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Upskill Vulnerability Disclosure
  slug: upskill-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: upskill
tags:
- Company
website: https://www.teamviewer.com/en/special/acquisitions/#Upskill
---
