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
  - sandbox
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
- description: REST API to automate the Nevis Authentication Cloud — passwordless registration, authentication and transaction signing (FIDO2 / passkeys, Access App, OATH TOTP, SMS OTP, recovery codes), user and aut
  name: Nevis Authentication Cloud REST API
  slug: nevis-authentication-cloud-rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/nevis/security/nevis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nevis.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nevis.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nevis.net/authcloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nevis.net/authcloud/api-doc/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nevis.net/authcloud/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.nevis.net/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nevissecurity
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nevis.net/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nevis.net/en/legal
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nevis.net
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.nevis.net/authcloud/changelog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nevis.net/authcloud/changelog
- group: operate
  href: https://artifacts.apis.io/nevis/changelog/nevis-changelog.yml
  title: Nevis Authentication Cloud changelog (structured)
  type: ChangeLog
  url: changelog/nevis-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nevis/authentication/nevis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nevis-authentication.yml
- group: build
  href: https://artifacts.apis.io/nevis/packages/nevis-packages.yml
  title: ''
  type: Packages
  url: packages/nevis-packages.yml
- group: build
  href: https://artifacts.apis.io/nevis/packages/nevis-packages.yml
  title: ''
  type: SDKs
  url: packages/nevis-packages.yml
- group: agent
  href: https://artifacts.apis.io/nevis/mcp/nevis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nevis-mcp.yml
- group: design
  href: https://artifacts.apis.io/nevis/conventions/nevis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nevis-conventions.yml
- group: design
  href: https://artifacts.apis.io/nevis/conformance/nevis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevis-conformance.yml
- group: design
  href: https://artifacts.apis.io/nevis/lifecycle/nevis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nevis-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/nevis/sandbox/nevis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nevis-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/nevis/llms/nevis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevis-llms.txt
- group: other
  href: https://artifacts.apis.io/nevis/privacy/nevis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nevis-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/nevis/deprecation/nevis-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/nevis-deprecation-policy.yml
created: '2026-07-17'
description: Nevis (Nevis Security AG) is a Swiss customer identity and access management (CIAM) and passwordless authentication provider. Its Authentication Cloud adds passwordless login and transaction signing to applications using FIDO2 passkeys, the Nevis Access App device authenticator, OATH TOTP, SMS OTP and recovery codes, exposed through a versioned REST API and native iOS / Android Mobile Authentication SDKs. Nevis also offers the on-premises Identity Suite and Nevis ID, serving banks, insurers and government with secure, standards-based (FIDO2 / WebAuthn) authentication.
image: https://www.nevis.net/hubfs/Nevis/images/logotype.svg
layout: provider
modified: '2026-07-20'
name: Nevis
nav: Providers
network: true
overview: 'Nevis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Authentication, Identity, Passwordless, and FIDO2.


  Nevis'' developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, authentication, sandbox, and 18 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 33.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nevis/nevis-2026-08-07T185048.png
security:
- kind: authentication
  name: Nevis Authentication
  slug: nevis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nevis Domain Security
  slug: nevis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nevis
tags:
- Company
- Authentication
- Identity
- Passwordless
- FIDO2
- Passkeys
- CIAM
- Transaction Signing
- Security
website: https://www.nevis.net
---
