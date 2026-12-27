---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for provisioning, monitoring, and managing Zenlayer resources, documented at the Zenlayer console documentation site.
  name: Zenlayer API
  slug: zenlayer-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/zenlayer/rate-limits/zenlayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenlayer-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/zenlayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/zenlayer/cli/zenlayer-cli.yml
  title: ''
  type: CLI
  url: cli/zenlayer-cli.yml
- group: operate
  href: https://artifacts.apis.io/zenlayer/changelog/zenlayer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zenlayer-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://cloud.zenlayer.com/contact-us/report-vulnerability
- group: auth
  href: https://artifacts.apis.io/zenlayer/authentication/zenlayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenlayer-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zenlayer/llms/zenlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenlayer-llms.txt
- group: auth
  href: https://artifacts.apis.io/zenlayer/well-known/zenlayer-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenlayer-status-security.txt
- group: auth
  href: https://artifacts.apis.io/zenlayer/well-known/zenlayer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenlayer-security.txt
- group: auth
  href: https://artifacts.apis.io/zenlayer/well-known/zenlayer-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenlayer-console-security.txt
- group: auth
  href: https://artifacts.apis.io/zenlayer/well-known/zenlayer-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenlayer-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/zenlayer/well-known/zenlayer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenlayer-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenlayer/hosts/zenlayer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zenlayer-hosts.yml
- group: other
  href: https://artifacts.apis.io/zenlayer/vendors/zenlayer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zenlayer-vendors.yml
- group: build
  href: https://artifacts.apis.io/zenlayer/packages/zenlayer-packages.yml
  title: ''
  type: SDKs
  url: packages/zenlayer-packages.yml
- group: build
  href: https://artifacts.apis.io/zenlayer/packages/zenlayer-packages.yml
  title: ''
  type: Packages
  url: packages/zenlayer-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zenlayer.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.zenlayer.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenlayer.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.console.zenlayer.com/welcome/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.zenlayer.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.console.zenlayer.com/welcome/recent-changes/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.zenlayer.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.console.zenlayer.com/welcome/elastic-compute/networking/byoip/05-onboarding-lifecycle
- group: docs
  title: ''
  type: Documentation
  url: https://docs.console.zenlayer.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenlayer
- group: auth
  href: https://artifacts.apis.io/zenlayer/security/zenlayer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zenlayer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zenlayer/security/zenlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenlayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenlayer.com/
coverage:
  checked: '2026-12-25'
  detail: Documentation is publicly readable but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found after probing common locations.
  evidence:
  - status: 6
    url: https://api.zenlayer.com/openapi.json
  - status: 404
    url: https://docs.console.zenlayer.com/welcome/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Zenlayer provides a distributed cloud platform for AI and edge computing, offering services such as bare‑metal servers, virtual machines, cloud networking, AI gateway, and global accelerator. The company operates a high‑performance backbone with over 400 edge locations worldwide, enabling low‑latency AI inference, high‑speed data transfer, and multi‑cloud connectivity for enterprises. Zenlayer’s platform is accessible via a self‑service console and public APIs for provisioning, monitoring, and managing resources across the globe.
image: https://www.zenlayer.com/wp-content/uploads/2026/01/KV-banner.gif
layout: provider
modified: '2026-12-25'
name: Zenlayer
nav: Providers
network: true
overview: 'Zenlayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Edge Computing, Artificial Intelligence, and Distributed Network.


  Zenlayer''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 22 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: Zenlayer Rate Limits
  slug: zenlayer-rate-limits
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 31.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.1
    discoverability: 76.8
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zenlayer Authentication
  slug: zenlayer-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zenlayer Domain Security
  slug: zenlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zenlayer Vulnerability Disclosure
  slug: zenlayer-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zenlayer
tags:
- Company
- Cloud
- Edge Computing
- Artificial Intelligence
- Distributed Network
website: https://www.zenlayer.com/
---
