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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
asyncapis:
- description: ''
  name: Truffle Security Webhooks
  slug: truffle-security-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/truffle-security/security/truffle-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truffle-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trufflesecurity.com
- group: start
  title: ''
  type: Portal
  url: https://docs.trufflesecurity.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trufflesecurity.com
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/trufflesecurity/trufflehog#floppy_disk-installation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trufflesecurity
- group: company
  title: ''
  type: Blog
  url: https://trufflesecurity.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trufflesecurity.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://github.com/trufflesecurity/trufflehog
- group: operate
  title: ''
  type: Support
  url: https://trufflesecurity.com/contact
- group: build
  href: https://artifacts.apis.io/truffle-security/packages/truffle-security-packages.yml
  title: ''
  type: Packages
  url: packages/truffle-security-packages.yml
- group: build
  href: https://artifacts.apis.io/truffle-security/cli/truffle-security-cli.yml
  title: ''
  type: CLI
  url: cli/truffle-security-cli.yml
- group: agent
  href: https://artifacts.apis.io/truffle-security/llms/truffle-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truffle-security-llms.txt
- group: operate
  href: https://artifacts.apis.io/truffle-security/changelog/truffle-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truffle-security-changelog.yml
- group: agent
  href: https://artifacts.apis.io/truffle-security/well-known/truffle-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truffle-security-well-known.yml
- group: design
  href: https://artifacts.apis.io/truffle-security/conformance/truffle-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truffle-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/truffle-security/asyncapi/truffle-security-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truffle-security-webhooks.yml
created: '2026-07-17'
description: Truffle Security Co. is an open-source security software company founded in 2021 and backed by a16z. It builds TruffleHog, the widely adopted secrets-scanning engine that detects, verifies, and helps remediate leaked credentials across source code, git history, container images, cloud storage, SaaS tools, and CI/CD pipelines. TruffleHog classifies 800+ credential types, actively verifies whether a found secret is live, and ships as a Go CLI (open source, AGPL-3.0) plus a commercial TruffleHog Enterprise platform with continuous monitoring, 20+ integrations (GitHub, GitLab, Confluence, Jira, Slack, SharePoint, GCP, and more), a triage dashboard, and a v3 Enterprise API. Products include TruffleHog open source, TruffleHog Enterprise, Analyze, and Forager.
image: https://github.com/trufflesecurity.png
layout: provider
modified: '2026-07-21'
name: Truffle Security
nav: Providers
network: true
overview: 'Truffle Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Secrets Detection, Secrets Scanning, and DevSecOps.


  The Truffle Security catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Truffle Security''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 32.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truffle-security/truffle-security-2026-09-02T164359.png
security:
- kind: domain-security
  name: Truffle Security Domain Security
  slug: truffle-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truffle-security
tags:
- Company
- Security
- Secrets Detection
- Secrets Scanning
- DevSecOps
- Application Security
- Credential Scanning
- Truffle Hog
- Open Source
website: https://trufflesecurity.com
---
