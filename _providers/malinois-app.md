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
- description: Malinois provides security guides and an MCP endpoint. No public machine‑readable API contract was found.
  name: Malinois API
  slug: malinois-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/malinois-app/llms/malinois-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/malinois-app-llms.txt
- group: other
  href: https://artifacts.apis.io/malinois-app/hosts/malinois-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/malinois-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/malinois-app/vendors/malinois-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/malinois-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/malinois-app/packages/malinois-app-packages.yml
  title: ''
  type: SDKs
  url: packages/malinois-app-packages.yml
- group: build
  href: https://artifacts.apis.io/malinois-app/packages/malinois-app-packages.yml
  title: ''
  type: Packages
  url: packages/malinois-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://malinois.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://malinois.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://malinois.app/en/guides
- group: auth
  href: https://artifacts.apis.io/malinois-app/security/malinois-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malinois-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://malinois.app/
coverage:
  checked: '2026-11-17'
  detail: Documentation is public but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://malinois.app/en/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Malinois offers a security scanner and continuous monitoring service for applications built with AI builders. Users connect their live app via a link, receive passive external scans, daily automated re‑checks, email alerts on new leaks, plain‑English remediation steps, a security badge, and an inspection history report. The service is sold through monthly subscription plans for single apps, portfolios of up to five apps, and agencies managing up to fifteen apps.
image: https://malinois.app/img/og-malinois.png
layout: provider
modified: '2026-11-17'
name: malinois-app
nav: Providers
network: true
overview: 'malinois-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Monitoring, Ai Apps, Continuous Scanning, and Subscription.


  malinois-app''s developer surface includes documentation and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/malinois-app/malinois-app-2026-12-08T225857.png
security:
- kind: domain-security
  name: malinois-app Domain Security
  slug: malinois-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: malinois-app
tags:
- Security
- Monitoring
- Ai Apps
- Continuous Scanning
- Subscription
website: https://malinois.app/
---
