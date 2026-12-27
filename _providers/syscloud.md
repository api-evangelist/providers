---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
api_count: 1
apis:
- description: SysCloud provides backup and security APIs for SaaS applications. Documentation is available at the developer portal.
  name: SysCloud API
  slug: syscloud-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/syscloud/plans/syscloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syscloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/syscloud/changelog/syscloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/syscloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/syscloud/authentication/syscloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syscloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/syscloud/conformance/syscloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syscloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/syscloud/hosts/syscloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/syscloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/syscloud/vendors/syscloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/syscloud-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.syscloud.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.syscloud.com/ja/getting-started-with-the-msp-portal
- group: docs
  title: ''
  type: Documentation
  url: https://developer.syscloud.com/
- group: auth
  href: https://artifacts.apis.io/syscloud/security/syscloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syscloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syscloud.com
- group: operate
  title: ''
  type: Support
  url: https://www.syscloud.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.syscloud.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syscloud.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syscloud.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Developer portal renders a JavaScript shell with no discoverable machine‑readable spec.
  evidence:
  - status: 200
    url: https://developer.syscloud.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: SysCloud provides unified SaaS and identity backup solutions, offering automated, immutable protection for cloud applications such as Microsoft 365, Google Workspace, Salesforce, and more. Founded in 2013, the platform helps IT administrators safeguard data, ensure compliance, and recover from ransomware or accidental loss, with add‑on services for security, compliance, and eDiscovery.
image: https://images.prismic.io/product-website/b07cd468-ff7f-443e-82bb-76666b2efe59_syscloud-logo.png?auto=compress,format
layout: provider
modified: '2026-12-22'
name: SysCloud
nav: Providers
network: true
overview: 'SysCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SaaS Backup, Data Protection, Cloud Security, Identity and Access Management, and Compliance.


  SysCloud''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, support, engineering blog, and 8 more developer resources.'
plans:
- name: SysCloud Plans Pricing
  plan_count: 15
  slug: syscloud-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SysCloud Authentication
  slug: syscloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SysCloud Domain Security
  slug: syscloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syscloud
tags:
- SaaS Backup
- Data Protection
- Cloud Security
- Identity and Access Management
- Compliance
website: https://www.syscloud.com
---
