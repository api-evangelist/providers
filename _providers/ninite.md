---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ninite/plans/ninite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninite-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ninite/cli/ninite-cli.yml
  title: ''
  type: CLI
  url: cli/ninite-cli.yml
- group: other
  href: https://artifacts.apis.io/ninite/hosts/ninite-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ninite-hosts.yml
- group: other
  href: https://artifacts.apis.io/ninite/vendors/ninite-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ninite-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ninite/security/ninite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ninite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ninite/security/ninite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ninite.com/
- group: operate
  title: ''
  type: Support
  url: https://ninite.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ninite.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ninite.com/terms
- group: start
  title: ''
  type: Login
  url: https://ninite.com/signin
- group: company
  title: ''
  type: Newsroom
  url: https://ninite.com/press
- group: auth
  title: ''
  type: Security
  url: https://ninite.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ninite
coverage:
  checked: '2026-12-24'
  detail: Ninite ships a Windows .exe installer whose only programmable surface is a command-line switch set (documented at ninite.com/help/features/switches.html) and a browser-based Ninite Pro console that manages a proprietary agent; no HTTP API, SDK, OpenAPI, GraphQL, AsyncAPI, gRPC, WSDL or MCP surface is documented on ninite.com, no developer portal or api./docs./developers. host exists, and github.com/ninite lists zero public repositories.
  evidence:
  - status: 200
    url: https://ninite.com/help/features/switches.html
  - status: 200
    url: https://ninite.com/pro/
  - status: 404
    url: https://ninite.com/api
  - status: 404
    url: https://ninite.com/docs
  - status: 404
    url: https://ninite.com/developers
  - status: 404
    url: https://ninite.com/openapi.json
  - status: 404
    url: https://ninite.com/.well-known/api-catalog
  - status: 200
    url: https://api.github.com/orgs/ninite/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ninite is a Windows software installer and patch-management service operated by Secure By Design Inc. (New York, NY) that lets home users install or update many popular desktop applications at once with no toolbars, no bundled crapware, and no next-button clicking. The company also sells Ninite Pro, a browser-based patch-management console that uses a lightweight agent to install, update, and uninstall apps across fleets of Windows PCs for IT teams and MSPs, and Nintune, which adds app patching to Microsoft Intune environments.
image: https://ninite.com/static/favicon-50c60524c110e749f013a1ca48f80b80.png
layout: provider
modified: '2026-12-24'
name: Ninite
nav: Providers
network: true
overview: 'Ninite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Windows, Software Installer, Patch Management, Application Deployment, and Endpoint Management.


  Ninite''s developer surface includes CLI, support, and 12 more developer resources.'
plans:
- name: Ninite Plans Pricing
  plan_count: 3
  slug: ninite-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ninite Domain Security
  slug: ninite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ninite Vulnerability Disclosure
  slug: ninite-vulnerability-disclosure
  summary_line: no policy recorded
slug: ninite
tags:
- Windows
- Software Installer
- Patch Management
- Application Deployment
- Endpoint Management
- IT Operations
- MSP Tools
- Software Updates
website: https://ninite.com/
---
