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
    auth_clarity: served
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Liquibase API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Liquibase API
  slug: liquibase-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/liquibase/rules/liquibase-rules.yml
  title: ''
  type: Spectral
  url: rules/liquibase-rules.yml
- group: design
  href: https://artifacts.apis.io/liquibase/vocabulary/liquibase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liquibase-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/liquibase/authentication/liquibase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquibase-authentication.yml
- group: design
  href: https://artifacts.apis.io/liquibase/conformance/liquibase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquibase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liquibase/llms/liquibase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquibase-llms.txt
- group: auth
  href: https://artifacts.apis.io/liquibase/well-known/liquibase-javadocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liquibase-javadocs-security.txt
- group: auth
  href: https://artifacts.apis.io/liquibase/well-known/liquibase-javadoc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liquibase-javadoc-security.txt
- group: agent
  href: https://artifacts.apis.io/liquibase/well-known/liquibase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquibase-well-known.yml
- group: other
  href: https://artifacts.apis.io/liquibase/hosts/liquibase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liquibase-hosts.yml
- group: other
  href: https://artifacts.apis.io/liquibase/vendors/liquibase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liquibase-vendors.yml
- group: build
  href: https://artifacts.apis.io/liquibase/packages/liquibase-packages.yml
  title: ''
  type: SDKs
  url: packages/liquibase-packages.yml
- group: build
  href: https://artifacts.apis.io/liquibase/packages/liquibase-packages.yml
  title: ''
  type: Packages
  url: packages/liquibase-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.liquibase.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquibase.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.liquibase.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquibase.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liquibase.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.liquibase.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.liquibase.com/company/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.liquibase.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.liquibase.com/community/release-notes/5-0
- group: company
  title: ''
  type: Blog
  url: https://www.liquibase.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquibase.com/
- group: auth
  href: https://artifacts.apis.io/liquibase/security/liquibase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquibase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liquibase.com
coverage:
  checked: '2026-12-06'
  detail: Documentation site renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.liquibase.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Liquibase provides a database change management platform that automates, governs, and tracks schema changes across a wide range of databases. The Liquibase Secure platform offers enterprise‑grade features such as policy enforcement, change governance, risk intelligence, and integration with CI/CD pipelines, helping organizations reduce deployment risk, ensure compliance, and accelerate delivery. It supports over 70 databases, offers AI‑ready capabilities, and includes tools for audit readiness and security compliance.
image: https://cdn.prod.website-files.com/65266fce90932cab2b87433d/65aa6612055cec8b4f66ab87_og.webp
layout: provider
modified: '2026-12-05'
name: Liquibase
nav: Providers
network: true
overview: 'Liquibase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Database, DevOps, Change Management, Automation, and Governance.


  The Liquibase catalog on APIs.io includes 1 Spectral governance ruleset.


  Liquibase''s developer surface includes authentication, support, pricing, getting-started guide, changelog, engineering blog, documentation, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Liquibase API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: liquibase-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.35
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 46.5
    discoverability: 78.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquibase/liquibase-2026-12-08T224903.png
security:
- kind: authentication
  name: Liquibase Authentication
  slug: liquibase-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Liquibase Domain Security
  slug: liquibase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liquibase
tags:
- Database
- DevOps
- Change Management
- Automation
- Governance
website: https://www.liquibase.com
---
