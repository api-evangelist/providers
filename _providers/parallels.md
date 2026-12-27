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
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Self-hosted administration REST API for Parallels RAS (Remote Application Server). Applications authenticate with administrator credentials to obtain an authToken, then manage infrastructure (agents, '
  name: Parallels RAS REST API
  slug: parallels-ras-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.parallels.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parallels.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parallels.com/landing/ras-rest-api-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parallels.com/landing/ras-rest-api-guide/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parallels.com/landing/ras-rest-api-guide
- group: operate
  title: ''
  type: Support
  url: https://www.parallels.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.parallels.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Parallels
- group: start
  title: ''
  type: SignUp
  url: https://my.parallels.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parallels.com/
- group: auth
  href: https://artifacts.apis.io/parallels/authentication/parallels-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parallels-authentication.yml
- group: design
  href: https://artifacts.apis.io/parallels/conventions/parallels-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parallels-conventions.yml
- group: design
  href: https://artifacts.apis.io/parallels/lifecycle/parallels-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parallels-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/parallels/changelog/parallels-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parallels-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://kb.parallels.com/en/122073
- group: build
  href: https://artifacts.apis.io/parallels/cli/parallels-cli.yml
  title: ''
  type: CLI
  url: cli/parallels-cli.yml
- group: build
  href: https://artifacts.apis.io/parallels/packages/parallels-packages.yml
  title: ''
  type: Packages
  url: packages/parallels-packages.yml
- group: build
  href: https://artifacts.apis.io/parallels/packages/parallels-packages.yml
  title: ''
  type: SDKs
  url: packages/parallels-packages.yml
- group: agent
  href: https://artifacts.apis.io/parallels/well-known/parallels-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parallels-well-known.yml
- group: agent
  href: https://artifacts.apis.io/parallels/llms/parallels-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallels-llms.txt
- group: auth
  href: https://artifacts.apis.io/parallels/security/parallels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallels-domain-security.yml
created: '2026-07-17'
description: Parallels is a virtualization and remote-access software company (part of Alludo, with the Parallels virtualization division held by KKR) best known for Parallels Desktop for Mac, which runs Windows, Linux and other operating systems on Apple hardware for over 7 million users. Its enterprise line, Parallels RAS (Remote Application Server), delivers virtual apps and desktops (VDI/DaaS) across on-premises and hybrid-cloud deployments. For developers and IT admins, Parallels exposes a self-hosted Parallels RAS REST API (token-authenticated, port 20443) plus a RAS PowerShell administration module and the prlctl/prlsrvctl command-line tools, and publishes official Terraform, Packer, Vagrant, and Docker Machine integrations for Parallels Desktop from its GitHub organization.
image: https://www.parallels.com/static/pl/fileadmin/res/img/general/default-og-logo.png
layout: provider
modified: '2026-07-20'
name: Parallels
nav: Providers
network: true
overview: 'Parallels is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtualization, Remote Desktop, VDI, and DaaS.


  Parallels'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 27.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.08
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 26.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parallels/parallels-2026-08-07T191426.png
security:
- kind: authentication
  name: Parallels Authentication
  slug: parallels-authentication
  summary_line: token · 2 schemes
- kind: domain-security
  name: Parallels Domain Security
  slug: parallels-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parallels
tags:
- Company
- Virtualization
- Remote Desktop
- VDI
- DaaS
- Mac
- Infrastructure
- IT Management
website: https://www.parallels.com/
---
