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
- description: YesWeHack offers a bug bounty and exposure management platform with APIs for program management and vulnerability reporting.
  name: YesWeHack API
  slug: yeswehack-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://vdp.yeswehack.com
- group: auth
  href: https://artifacts.apis.io/yeswehack/well-known/yeswehack-yeswehack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yeswehack-yeswehack-security.txt
- group: auth
  href: https://artifacts.apis.io/yeswehack/well-known/yeswehack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yeswehack-security.txt
- group: auth
  href: https://artifacts.apis.io/yeswehack/well-known/yeswehack-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yeswehack-api-security.txt
- group: agent
  href: https://artifacts.apis.io/yeswehack/well-known/yeswehack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yeswehack-well-known.yml
- group: other
  href: https://artifacts.apis.io/yeswehack/hosts/yeswehack-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yeswehack-hosts.yml
- group: build
  href: https://artifacts.apis.io/yeswehack/packages/yeswehack-packages.yml
  title: ''
  type: SDKs
  url: packages/yeswehack-packages.yml
- group: build
  href: https://artifacts.apis.io/yeswehack/packages/yeswehack-packages.yml
  title: ''
  type: Packages
  url: packages/yeswehack-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yeswehack
- group: auth
  href: https://artifacts.apis.io/yeswehack/security/yeswehack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yeswehack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yeswehack/security/yeswehack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yeswehack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yeswehack.com
coverage:
  checked: '2026-12-25'
  detail: The YesWeHack website provides only JavaScript-rendered pages with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.yeswehack.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: YesWeHack provides an offensive security and exposure management platform that helps organizations continuously discover, assess, and remediate internet‑facing assets and vulnerabilities. Their solution combines bug bounty programs, automated scanning, and expert pentesting to turn findings into actionable evidence, enabling security teams to prioritize risk, reduce alert fatigue, and improve overall exposure management.
image: https://yeswehack.com/assets/images/meta_ywh.png
layout: provider
modified: '2026-12-25'
name: Yeswehack
nav: Providers
network: true
overview: Yeswehack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bug Bounty, Vulnerability Management, Exposure Management, Offensive Security, and Compliance.
random_paper: 4
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yeswehack Domain Security
  slug: yeswehack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yeswehack Vulnerability Disclosure
  slug: yeswehack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yeswehack
tags:
- Bug Bounty
- Vulnerability Management
- Exposure Management
- Offensive Security
- Compliance
- Security Testing
website: https://yeswehack.com
---
