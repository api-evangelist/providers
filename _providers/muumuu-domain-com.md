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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference listed at https://muumuu-domain.com/api (no machine‑readable spec discovered)
  name: Muumuu Domain API
  slug: muumuu-domain-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/muumuu-domain-com/llms/muumuu-domain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muumuu-domain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/muumuu-domain-com/well-known/muumuu-domain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/muumuu-domain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/muumuu-domain-com/hosts/muumuu-domain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muumuu-domain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/muumuu-domain-com/vendors/muumuu-domain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muumuu-domain-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/muumuu-domain-com/security/muumuu-domain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muumuu-domain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muumuu-domain.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://muumuu-domain.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://muumuu-domain.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://muumuu-domain.com/checkout/login
- group: operate
  title: ''
  type: Support
  url: https://support.muumuu-domain.com/hc/ja/categories/360003502774
- group: company
  title: ''
  type: Blog
  url: https://muumuu-domain.com/media/
- group: auth
  title: ''
  type: Security
  url: https://muumuu-domain.com/security/domain-lock
coverage:
  checked: '2026-11-18'
  detail: Documentation page https://muumuu-domain.com/api provides reference but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 301
    url: https://muumuu-domain.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: ムームードメインは、日本のドメイン取得・管理サービスを提供する企業です。0円で人気ドメインを取得できるプランや、AIを活用したサイト作成、メール・ビジネスツール、セキュリティ機能（ドメインロック）など、多彩なサービスを展開しています。ユーザーはウェブサイトの構築やWordPressホスティング、Google Workspaceとの統合も利用でき、シンプルな管理画面でドメインの取得・更新・移管が可能です。
image: https://muumuu-domain.com/ogp-image.png
layout: provider
modified: '2026-11-18'
name: ムームードメイン
nav: Providers
network: true
overview: 'ムームードメイン is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain, Registration, Hosting, Security, and Artificial Intelligence.


  ムームードメイン''s developer surface includes documentation, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ムームードメイン Domain Security
  slug: muumuu-domain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: muumuu-domain-com
tags:
- Domain
- Registration
- Hosting
- Security
- Artificial Intelligence
website: https://muumuu-domain.com/
---
