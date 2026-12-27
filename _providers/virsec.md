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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Virsec Security Platform Centralized Management Server (CMS) exposes a RESTful API for procuring information from CMS. From VSP 3.0.0 and above, the available APIs are listed by category in the CM
  name: Virsec Security Platform CMS API
  slug: virsec-cms-api
- description: The Centralized Probe Management (CPM) API simplifies upgrade and troubleshooting of VSP Probes deployed across application platforms. Served from the customer's CMS host under /rms, it covers probe i
  name: Virsec Centralized Probe Management (CPM) API
  slug: virsec-cpm-api
artifact_total: 5
asyncapis:
- description: ''
  name: Virsec Cms Webhooks
  slug: virsec-cms-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/virsec/security/virsec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virsec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virsec.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.virsec.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.virsec.com/docs/available-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.virsec.com/docs/vsp-introduction
- group: operate
  title: ''
  type: Support
  url: https://docs.virsec.com/docs/download-and-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://virsec.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/virsec
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Virsec
- group: agent
  href: https://artifacts.apis.io/virsec/llms/virsec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virsec-llms.txt
- group: auth
  href: https://artifacts.apis.io/virsec/authentication/virsec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virsec-authentication.yml
- group: design
  href: https://artifacts.apis.io/virsec/conventions/virsec-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virsec-conventions.yml
- group: design
  href: https://artifacts.apis.io/virsec/errors/virsec-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/virsec-error-codes.yml
- group: design
  href: https://artifacts.apis.io/virsec/lifecycle/virsec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virsec-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/virsec/changelog/virsec-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/virsec-changelog.yml
- group: build
  href: https://artifacts.apis.io/virsec/cli/virsec-cli.yml
  title: ''
  type: CLI
  url: cli/virsec-cli.yml
- group: design
  href: https://artifacts.apis.io/virsec/asyncapi/virsec-cms-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/virsec-cms-webhooks.yml
- group: design
  href: https://artifacts.apis.io/virsec/conformance/virsec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virsec-conformance.yml
- group: other
  href: https://artifacts.apis.io/virsec/privacy/virsec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virsec-privacy-policy.yml
created: '2026-08-05'
description: 'Virsec Systems is a San Jose, California cybersecurity company that builds the Virsec Security Platform (VSP), a deny-by-default, allow-on-trust zero trust runtime defense for cloud and legacy server workloads. VSP combines host protection, memory exploit protection and web protection with a Centralized Management Server (CMS) and distributed Probes, stopping ransomware, remote code execution, living-off-the-land and zero-day attacks at runtime without patching. The platform is customer-deployed (on-prem VM, EC2/Azure/GCP, Kubernetes/Helm or SaaS CMS) and exposes a customer-facing REST surface: a CMS API reference served from the CMS console under Help > API Documentation, the Centralized Probe Management (CPM) API under /rms for probe install, upgrade, migration, log/stat/data collection and vsp-cli execution, and configurable outbound webhooks that push detected incidents into existing SIEM, ITSM and ticketing systems (QRadar, Splunk, Syslog, Zendesk).'
image: https://virsec.com/__l5e/assets-v1/f87abfa8-cf1d-4877-98d4-aecff7f5f2c3/virsec-logo.png
layout: provider
modified: '2026-08-05'
name: Virsec
nav: Providers
network: true
overview: 'Virsec is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Application Security, and Workload Protection.


  The Virsec catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Virsec''s developer surface includes documentation, API reference, getting-started guide, support, authentication, changelog, CLI, and 12 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 32.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 32.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virsec/virsec-2026-09-02T170011.png
security:
- kind: authentication
  name: Virsec Authentication
  slug: virsec-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Virsec Domain Security
  slug: virsec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: virsec
tags:
- Company
- Security
- Cybersecurity
- Application Security
- Workload Protection
- Runtime Application Self-Protection
- Zero Trust
- Endpoint Security
- Memory Protection
- Ransomware
- Vulnerability Management
- On-Premises
website: https://virsec.com
---
