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
  band: agent-aware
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
    error_semantics: documented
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Web API for submitting files (PE, PDF, Office documents, Flash, Java applets, Android applications, archives) and URLs to the Lastline analysis cloud for high-resolution behavioral malware analysis, t
  name: Lastline Analyst API
  slug: analyst-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/lastline/lifecycle/lastline-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lastline-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/lastline/hosts/lastline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lastline-hosts.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: company
  title: ''
  type: Website
  url: http://www.lastline.com/
- group: start
  title: ''
  type: Portal
  url: https://user.lastline.com/portal
- group: build
  href: https://artifacts.apis.io/lastline/packages/lastline-packages.yml
  title: ''
  type: Packages
  url: packages/lastline-packages.yml
- group: build
  href: https://artifacts.apis.io/lastline/packages/lastline-packages.yml
  title: ''
  type: SDKs
  url: packages/lastline-packages.yml
- group: design
  href: https://artifacts.apis.io/lastline/lifecycle/lastline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lastline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lastline/conformance/lastline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lastline-conformance.yml
- group: operate
  href: https://artifacts.apis.io/lastline/changelog/lastline-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lastline-changelog.yml
- group: build
  href: https://artifacts.apis.io/lastline/cli/lastline-cli.yml
  title: ''
  type: CLI
  url: cli/lastline-cli.yml
- group: docs
  title: ''
  type: Documentation
  url: https://analysis.lastline.com/analysis/api-docs/html/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://analysis.lastline.com/analysis/api-docs/html/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://analysis.lastline.com/analysis/api-docs/html/overview.html#getting-started
- group: operate
  title: ''
  type: Support
  url: https://my.vmware.com/group/vmware/get-help
- group: auth
  href: https://artifacts.apis.io/lastline/security/lastline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastline-domain-security.yml
coverage:
  checked: '2026-11-25'
  detail: The surviving Lastline Analyst API reference on analysis.lastline.com is Sphinx HTML describing client functions (get_completed, get_result) with no OpenAPI or METHOD+path listing, and lastline.com itself no longer answers after the VMware/Broadcom acquisition.
  evidence:
  - status: 200
    url: https://analysis.lastline.com/analysis/api-docs/html/api.html
  - status: 404
    url: https://analysis.lastline.com/openapi.json
  - status: 404
    url: https://analysis.lastline.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Lastline was a Santa Barbara, California cybersecurity company founded in 2011, building high-resolution malware analysis and network detection and response (NDR) technology based on full-system emulation sandboxing. Its developer-facing surface is the Lastline Analyst API (marketed in the company's earliest years as the Previct Analyst API), an asynchronous web API for submitting files and URLs to the Lastline analysis cloud and retrieving detailed behavioral analysis reports, indicators of compromise and analysis artifacts. Lastline was acquired by VMware in 2020 and the technology was folded into VMware NSX Network Detection and Response; VMware was subsequently acquired by Broadcom. The lastline.com marketing site is retired and no longer answers HTTP, but the customer portal at user.lastline.com is live and branded "NSX - Network Detection and Response" behind a Broadcom Inc. TLS certificate, and the full Analyst API reference plus its first-party Python client downloads
  remain served. This profile captures that surviving API surface from the live first-party documentation, together with probes recording what is no longer published.
image: https://user.lastline.com/favicon.ico
layout: provider
modified: '2026-08-21'
name: Lastline
nav: Providers
network: true
overview: 'Lastline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Malware Analysis, Sandboxing, and Threat Intelligence.


  Lastline''s developer surface includes developer portal, changelog, CLI, documentation, API reference, getting-started guide, support, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 24.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 23.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lastline/lastline-2026-07-25T224746.png
security:
- kind: authentication
  name: Lastline Authentication
  slug: lastline-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Lastline Domain Security
  slug: lastline-domain-security
  summary_line: TLSv1.3
slug: lastline
tags:
- Company
- Cybersecurity
- Malware Analysis
- Sandboxing
- Threat Intelligence
- Network Detection and Response
- Security
- Acquired
website: http://www.lastline.com/
---
