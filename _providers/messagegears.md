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
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/messagegears/changelog/messagegears-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/messagegears-changelog.yml
- group: design
  href: https://artifacts.apis.io/messagegears/conformance/messagegears-conformance.yml
  title: ''
  type: Conformance
  url: conformance/messagegears-conformance.yml
- group: agent
  href: https://artifacts.apis.io/messagegears/llms/messagegears-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/messagegears-llms.txt
- group: other
  href: https://artifacts.apis.io/messagegears/hosts/messagegears-hosts.yml
  title: ''
  type: Hosts
  url: hosts/messagegears-hosts.yml
- group: other
  href: https://artifacts.apis.io/messagegears/vendors/messagegears-vendors.yml
  title: ''
  type: Vendors
  url: vendors/messagegears-vendors.yml
- group: build
  href: https://artifacts.apis.io/messagegears/packages/messagegears-packages.yml
  title: ''
  type: SDKs
  url: packages/messagegears-packages.yml
- group: build
  href: https://artifacts.apis.io/messagegears/packages/messagegears-packages.yml
  title: ''
  type: Packages
  url: packages/messagegears-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.messagegears.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://messagegears.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://messagegears.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://messagegears.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.messagegears.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://messagegears.com/resources/blog/manual-qa/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.messagegears.com/llms-accelerator-getting-started.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.messagegears.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/messagegears
- group: auth
  href: https://artifacts.apis.io/messagegears/security/messagegears-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/messagegears-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://messagegears.com/
coverage:
  checked: '2026-12-16'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.messagegears.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: MessageGears provides a data-native cross-channel marketing platform that enables brands to launch email, mobile, SMS, and web‑push campaigns directly from data warehouses such as Snowflake, Databricks, and BigQuery. The platform offers zero‑copy data access, advanced segmentation, reverse‑ETL, AI decisioning, real‑time triggers, and personalization APIs, allowing marketers to activate customer profiles without duplicating data. It emphasizes privacy, scalability, and integration with existing data‑team guardrails, positioning itself as a unified solution for large‑scale, data‑driven marketing initiatives.
image: https://messagegears.com/wp-content/uploads/2024/10/meet-messagegears.png
layout: provider
modified: '2026-12-15'
name: MessageGears
nav: Providers
network: true
overview: 'MessageGears is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Data Integration, Cross-Channel, and Automation.


  MessageGears'' developer surface includes changelog, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 21.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MessageGears Domain Security
  slug: messagegears-domain-security
  summary_line: TLSv1.3 · DMARC
slug: messagegears
tags:
- Company
- Marketing
- Data Integration
- Cross-Channel
- Automation
website: https://messagegears.com/
---
