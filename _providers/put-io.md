---
access_model:
  confidence: medium
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/put-io/well-known/put-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/put-io-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/put-io/plans/put-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/put-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/put-io/authentication/put-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/put-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/put-io/llms/put-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/put-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/put-io/well-known/put-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/put-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/put-io/well-known/put-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/put-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/put-io/hosts/put-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/put-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/put-io/vendors/put-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/put-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/put-io/packages/put-io-packages.yml
  title: ''
  type: SDKs
  url: packages/put-io-packages.yml
- group: build
  href: https://artifacts.apis.io/put-io/packages/put-io-packages.yml
  title: ''
  type: Packages
  url: packages/put-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.put.io
- group: auth
  href: https://artifacts.apis.io/put-io/security/put-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/put-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://put.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.put.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://put.io/about
- group: operate
  title: ''
  type: Support
  url: https://help.put.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/putdotio
- group: commercial
  title: ''
  type: Pricing
  url: https://put.io/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://put.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://put.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/put-io/terms/put-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/put-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/put-io/privacy/put-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/put-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/put-io/eligibility/put-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/put-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/put-io/ai-preferences/put-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/put-io-ai-preferences.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented API hosts.
  evidence:
  - status: 404
    url: https://api.put.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: put.io is a cloud storage service that lets users download files from public sources such as torrents, direct links, and video sites, storing them in a personal cloud. Users can stream media on various devices, manage files via web, apps, or CLI, and automate actions with IFTTT, FTP/WebDAV, and other integrations. The service emphasizes privacy, offering private storage without public sharing, and provides a RESTful API for programmatic access to file management, transfers, and account information.
image: https://put.io/_astro/og.DFwNIy47.png
layout: provider
modified: '2026-10-28'
name: put.io
nav: Providers
network: true
overview: 'put.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Storage, Media Streaming, File Management, and Automation.


  put.io''s developer surface includes authentication, getting-started guide, support, pricing, and 20 more developer resources.'
plans:
- name: put.io Plans Pricing
  plan_count: 1
  slug: put-io-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/put-io/put-io-2026-11-03T141732.png
security:
- kind: authentication
  name: put.io Authentication
  slug: put-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: put.io Domain Security
  slug: put-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: put-io
tags:
- Cloud Storage
- Media Streaming
- File Management
- Automation
website: https://put.io/
---
