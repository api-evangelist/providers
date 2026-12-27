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
- description: API reference for the Python scripting capabilities in KNIME.
  name: Knime Python Scripting API
  slug: knime-python-scripting-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/knime/changelog/knime-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/knime-changelog.yml
- group: auth
  href: https://artifacts.apis.io/knime/well-known/knime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knime-security.txt
- group: auth
  href: https://artifacts.apis.io/knime/well-known/knime-hub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knime-hub-security.txt
- group: agent
  href: https://artifacts.apis.io/knime/well-known/knime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knime-well-known.yml
- group: other
  href: https://artifacts.apis.io/knime/hosts/knime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knime-hosts.yml
- group: other
  href: https://artifacts.apis.io/knime/vendors/knime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knime-vendors.yml
- group: build
  href: https://artifacts.apis.io/knime/packages/knime-packages.yml
  title: ''
  type: SDKs
  url: packages/knime-packages.yml
- group: build
  href: https://artifacts.apis.io/knime/packages/knime-packages.yml
  title: ''
  type: Packages
  url: packages/knime-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.knime.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.knime.com/security/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knime.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.knime.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.knime.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.knime.com/user/login
- group: other
  title: ''
  type: Leadership
  url: https://www.knime.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.knime.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.knime.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.knime.com/ap/latest/python_installation_guide/reference/scripting-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.knime.com/ap/latest/python_installation_guide/tutorials/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.knime.com/
- group: auth
  href: https://artifacts.apis.io/knime/security/knime-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knime-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/knime/security/knime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knime/security/knime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knime.com
coverage:
  checked: '2026-12-05'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://docs.knime.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Knime is a data analytics platform offering a visual workflow environment for building, deploying, and managing data science and machine learning pipelines. It provides a modular ecosystem of extensions, integrations with enterprise systems, and a community hub for sharing workflows. The company focuses on open‑source core technology combined with commercial offerings for enterprise customers, enabling data‑driven decision making across industries.
image: https://www.knime.com/sites/default/files/public/2024-05/generic-opengraph-homepage-new.png
layout: provider
modified: '2026-12-05'
name: Knime
nav: Providers
network: true
overview: 'Knime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Machine Learning, Workflow Automation, and Open Source.


  Knime''s developer surface includes changelog, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 23.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knime/knime-2026-12-08T223119.png
security:
- kind: domain-security
  name: Knime Domain Security
  slug: knime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Knime Vulnerability Disclosure
  slug: knime-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Knime Trust Center
  slug: knime-trust-center
  summary_line: trust center published
slug: knime
tags:
- Company
- Data Analytics
- Machine Learning
- Workflow Automation
- Open Source
website: https://www.knime.com
---
