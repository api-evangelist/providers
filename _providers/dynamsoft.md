---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dynamsoft/plans/dynamsoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dynamsoft-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/dynamsoft/authentication/dynamsoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dynamsoft-authentication.yml
- group: agent
  href: https://artifacts.apis.io/dynamsoft/llms/dynamsoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dynamsoft-llms.txt
- group: other
  href: https://artifacts.apis.io/dynamsoft/hosts/dynamsoft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dynamsoft-hosts.yml
- group: other
  href: https://artifacts.apis.io/dynamsoft/vendors/dynamsoft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dynamsoft-vendors.yml
- group: build
  href: https://artifacts.apis.io/dynamsoft/packages/dynamsoft-packages.yml
  title: ''
  type: SDKs
  url: packages/dynamsoft-packages.yml
- group: build
  href: https://artifacts.apis.io/dynamsoft/packages/dynamsoft-packages.yml
  title: ''
  type: Packages
  url: packages/dynamsoft-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.dynamsoft.com/support/livehelp/
- group: auth
  title: ''
  type: Security
  url: https://www.dynamsoft.com/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dynamsoft.com/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.dynamsoft.com/company/news/
- group: start
  title: ''
  type: Login
  url: https://www.dynamsoft.com/api-common/Login/Login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.dynamsoft.com/panorama/release-notes/
- group: auth
  href: https://artifacts.apis.io/dynamsoft/security/dynamsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynamsoft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dynamsoft.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.dynamsoft.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dynamsoft.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dynamsoft.com/purchase-center/
- group: company
  title: ''
  type: Blog
  url: https://www.dynamsoft.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.dynamsoft.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dynamsoft/
- group: other
  href: https://artifacts.apis.io/dynamsoft/privacy/dynamsoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dynamsoft-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dynamsoft/barcode-reader-python-samples
coverage:
  checked: '2026-10-27'
  detail: The developer documentation at https://www.dynamsoft.com/docs/ provides HTML pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.dynamsoft.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Dynamsoft provides SDKs for document capture, barcode reading, and MRZ scanning across web, mobile, and desktop platforms. Their Dynamsoft Web TWAIN product enables developers to integrate scanning and barcode capabilities directly into web applications using JavaScript. The company offers trial licenses, detailed developer documentation, and a range of SDKs for various use cases such as mobile document scanning, barcode reading, and server-side processing.
layout: provider
modified: '2026-10-26'
name: Dynamsoft Web TWAIN
nav: Providers
network: true
overview: 'Dynamsoft Web TWAIN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SDK, Document-Capture, Barcodes, and MRZ.


  Dynamsoft Web TWAIN''s developer surface includes authentication, support, changelog, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Dynamsoft Web TWAIN Plans Pricing
  plan_count: 1
  slug: dynamsoft-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 53.6
    operational_transparency: 28.6
  previous_composite: 29.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dynamsoft/dynamsoft-2026-11-03T131142.png
security:
- kind: authentication
  name: Dynamsoft Web TWAIN Authentication
  slug: dynamsoft-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dynamsoft Web TWAIN Domain Security
  slug: dynamsoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dynamsoft
tags:
- Company
- SDK
- Document-Capture
- Barcodes
- MRZ
- Web
website: https://www.dynamsoft.com/
---
