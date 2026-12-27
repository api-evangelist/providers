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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The my.anydesk I REST API automates retrieval and management of AnyDesk account data from the my.anydesk management console: license and account details, registered clients and their aliases/online st'
  name: AnyDesk REST API
  slug: anydesk-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://anydesk.com/blog/
- group: company
  title: ''
  type: Website
  url: https://anydesk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://my.anydesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.anydesk.com/
- group: docs
  title: ''
  type: APIReference
  url: https://support.anydesk.com/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.anydesk.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.anydesk.com/docs/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anydesk
- group: start
  title: ''
  type: SignUp
  url: https://my.anydesk.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://anydesk.com/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anydesk.com/en/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://support.anydesk.com/docs/gdpr-compliance
- group: agent
  href: https://artifacts.apis.io/anydesk/llms/anydesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anydesk-llms.txt
- group: build
  href: https://artifacts.apis.io/anydesk/packages/anydesk-packages.yml
  title: ''
  type: Packages
  url: packages/anydesk-packages.yml
- group: build
  href: https://artifacts.apis.io/anydesk/packages/anydesk-packages.yml
  title: ''
  type: SDKs
  url: packages/anydesk-packages.yml
- group: auth
  href: https://artifacts.apis.io/anydesk/authentication/anydesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anydesk-authentication.yml
- group: design
  href: https://artifacts.apis.io/anydesk/conventions/anydesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anydesk-conventions.yml
- group: agent
  href: https://artifacts.apis.io/anydesk/well-known/anydesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anydesk-well-known.yml
- group: design
  href: https://artifacts.apis.io/anydesk/conformance/anydesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anydesk-conformance.yml
- group: auth
  href: https://artifacts.apis.io/anydesk/security/anydesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anydesk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/anydesk/mcp/anydesk-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/anydesk-mcp.yml
- group: other
  href: https://artifacts.apis.io/anydesk/privacy/anydesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anydesk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anydesk/compliance/anydesk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anydesk-compliance.yml
created: '2026-07-17'
description: AnyDesk is a German remote desktop and remote access software company whose clients provide cross-platform remote control, unattended access, remote support and file transfer for Windows, macOS, Linux, Android and iOS. For administrators, the my.anydesk management console centralizes license, client, address book and session management, and exposes a JSON-over-HTTPS REST API (my.anydesk I REST API, v1.1.1) that automates retrieval and management of account data — license and account details, registered clients, session history and comments, aliases and address books — so teams can integrate AnyDesk with billing, ticketing and session-logging systems. AnyDesk ships an official open-source Python library for the API and supports SSO/SAML for console access.
image: https://anydesk.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: AnyDesk
nav: Providers
network: true
overview: 'AnyDesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Work, Remote Desktop, Remote Access, and Remote Support.


  AnyDesk''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, pricing, and 16 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 31.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 32.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anydesk/anydesk-2026-07-25T200502.png
security:
- kind: authentication
  name: AnyDesk Authentication
  slug: anydesk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AnyDesk Domain Security
  slug: anydesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anydesk
tags:
- Company
- Remote Work
- Remote Desktop
- Remote Access
- Remote Support
- IT Management
- REST API
- Security
website: https://anydesk.com/
---
