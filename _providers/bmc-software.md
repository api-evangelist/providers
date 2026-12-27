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
api_count: 1
apis:
- description: REST API for Control-M that lets developers programmatically build, schedule, run, and manage application and data workflows as code (Jobs-as-Code), including deploy, run, provision, and config servic
  name: Control-M Automation API
  slug: control-m-automation-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bmc.com/blogs/feed/
- group: agent
  href: https://artifacts.apis.io/bmc-software/well-known/bmc-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bmc-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/bmc-software/hosts/bmc-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bmc-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/bmc-software/vendors/bmc-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bmc-software-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.bmc.com/corporate/trust-center/trust-center.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.bmc.com/newsroom/newsroom.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bmc.com/newsroom/releases/mibmc.html
- group: auth
  href: https://artifacts.apis.io/bmc-software/security/bmc-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bmc-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bmc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bmc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bmc.com/docs/dashboard.action
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bmc.com/docs/display/public/workloadautomation/Control-M+Automation+API+-+Getting+Started+Guide
- group: operate
  title: ''
  type: Support
  url: https://www.bmc.com/support/support-central.html
- group: company
  title: ''
  type: Blog
  url: https://www.bmc.com/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bmc.com/forms/pricing-request.html
- group: start
  title: ''
  type: SignUp
  url: https://www.bmc.com/product-trials-demos.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bmc.com/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bmc.com/legal/privacy-policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/controlm
- group: build
  href: https://artifacts.apis.io/bmc-software/packages/bmc-software-packages.yml
  title: ''
  type: Packages
  url: packages/bmc-software-packages.yml
- group: build
  href: https://artifacts.apis.io/bmc-software/packages/bmc-software-packages.yml
  title: ''
  type: SDKs
  url: packages/bmc-software-packages.yml
- group: build
  href: https://artifacts.apis.io/bmc-software/cli/bmc-software-cli.yml
  title: ''
  type: CLI
  url: cli/bmc-software-cli.yml
- group: commercial
  href: https://artifacts.apis.io/bmc-software/terms/bmc-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bmc-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bmc-software/privacy/bmc-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bmc-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bmc-software/eligibility/bmc-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bmc-software-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bmc-software/data-license/bmc-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bmc-software-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://docs.bmc.com/mcp
  - status: 200
    url: https://www.bmc.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: BMC Software is an enterprise software company providing automation, service management, and mainframe solutions for large organizations. Its flagship products include Control-M for application and data workflow orchestration, the BMC AMI portfolio (Automated Mainframe Intelligence) for DevOps, operations, storage, security, and data protection, and BMC Helix for IT service and operations management. BMC exposes programmatic access primarily through the Control-M Automation API (a REST API with Jobs-as-Code), an official Python client (ctm-python-client), a command-line interface (ctm), and a VS Code extension, all maintained under the github.com/controlm organization. Approximately 80% of the Forbes Global 100 rely on BMC technology across financial services, healthcare, manufacturing, telecommunications, and the public sector.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bmc-software.png
layout: provider
modified: '2026-10-06'
name: BMC Software
nav: Providers
network: true
overview: 'BMC Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Automation, Workflow Orchestration, and Mainframe.


  BMC Software''s developer surface includes changelog, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 58.9
    operational_transparency: 19.0
  previous_composite: 29.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bmc-software/bmc-software-2026-07-25T203516.png
security:
- kind: domain-security
  name: BMC Software Domain Security
  slug: bmc-software-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bmc-software
tags:
- Company
- AI Infrastructure
- Automation
- Workflow Orchestration
- Mainframe
- ITSM
- DevOps
- Enterprise Software
website: https://www.bmc.com/
---
