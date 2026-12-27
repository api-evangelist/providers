---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/patched/cli/patched-cli.yml
  title: ''
  type: CLI
  url: cli/patched-cli.yml
- group: operate
  href: https://artifacts.apis.io/patched/changelog/patched-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/patched-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/patched.codes/trust/4q1kw2wobytrchao0wg6s7
- group: auth
  href: https://artifacts.apis.io/patched/security/patched-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/patched-trust-center.yml
- group: design
  href: https://artifacts.apis.io/patched/conformance/patched-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patched-conformance.yml
- group: other
  href: https://artifacts.apis.io/patched/hosts/patched-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/patched-hosts.yml
- group: other
  href: https://artifacts.apis.io/patched/vendors/patched-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/patched-vendors.yml
- group: build
  href: https://artifacts.apis.io/patched/packages/patched-packages.yml
  title: ''
  type: SDKs
  url: packages/patched-packages.yml
- group: build
  href: https://artifacts.apis.io/patched/packages/patched-packages.yml
  title: ''
  type: Packages
  url: packages/patched-packages.yml
- group: auth
  href: https://artifacts.apis.io/patched/security/patched-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patched-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patched.codes
- group: company
  title: ''
  type: Blog
  url: https://patched.codes/blogs
- group: operate
  title: ''
  type: ChangeLog
  url: https://patched.codes/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patched.codes/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patched.codes/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/patched-codes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://patched.codes/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://patched.codes/privacy
coverage:
  checked: '2026-12-23'
  detail: Patched now sells AI-executed regulated operations (fraud, banking ops, reconciliation) as a managed service with sales-led pricing, and patched.codes links no docs, API reference or contract; the docs, app and API hosts of its earlier Patchwork developer product (docs.patched.codes, app.patched.codes, patchwork.patched.codes) no longer resolve in DNS, leaving only the open-source patchwork-cli last released 2025-04-16.
  evidence:
  - status: 200
    url: https://patched.codes
  - status: 200
    url: https://patched.codes/changelog
  - status: 200
    url: https://github.com/patched-codes/patchwork
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Patched provides AI‑driven automation for regulated operational workflows, handling tasks such as fraud and risk investigations, banking customer operations, and transaction reconciliation. The service executes high‑sensitivity workflows on dedicated infrastructure with full auditability, SLA ownership, and compliance by design, targeting enterprises that need reliable, auditable outcomes.
layout: provider
modified: '2026-12-23'
name: Patched
nav: Providers
network: true
overview: 'Patched is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Regulated Operations, Fraud and Risk, Banking Ops, Reconciliation, and Compliance.


  Patched''s developer surface includes CLI, changelog, engineering blog, and 15 more developer resources.'
plans:
- name: Patched Plans Pricing
  plan_count: 0
  slug: patched-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Patched Rate Limits
  slug: patched-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 20.4
      score: 21.4
      weight: 0.15
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 19.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Patched Domain Security
  slug: patched-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Patched Trust Center
  slug: patched-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I, RBI SAR for Data Localization
slug: patched
tags:
- Regulated Operations
- Fraud and Risk
- Banking Ops
- Reconciliation
- Compliance
website: https://patched.codes
---
