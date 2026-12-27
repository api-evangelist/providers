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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/flywheelio/authentication/flywheelio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flywheelio-authentication.yml
- group: design
  href: https://artifacts.apis.io/flywheelio/conformance/flywheelio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flywheelio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flywheelio/well-known/flywheelio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flywheelio-security.txt
- group: agent
  href: https://artifacts.apis.io/flywheelio/well-known/flywheelio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flywheelio-well-known.yml
- group: other
  href: https://artifacts.apis.io/flywheelio/hosts/flywheelio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flywheelio-hosts.yml
- group: other
  href: https://artifacts.apis.io/flywheelio/vendors/flywheelio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flywheelio-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.flywheel.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flywheel.io/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.flywheel.io/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flywheel.io/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://flywheel.io/leadership/
- group: company
  title: ''
  type: Blog
  url: https://flywheel.io/resources/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flywheel.io/admin/users_and_access/tutorial_getting_started_users_and_access/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.flywheel.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/flywheelio/security/flywheelio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flywheelio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flywheel.io/
coverage:
  checked: '2026-12-02'
  detail: Documentation is public HTML without machine‑readable OpenAPI or other contracts.
  evidence:
  - status: 200
    url: https://docs.flywheel.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Flywheel provides a medical imaging data management platform that streamlines the handling of imaging data, automates research workflows, and enables AI development. It offers secure data activation, organization, harmonization, and enrichment for downstream analysis, with built-in audit trails and regulatory‑ready infrastructure. The platform serves academic medical centers, biopharma, medtech, and other healthcare sectors, supporting clinical trials, research, and AI model development.
image: https://flywheel.io/wp-content/uploads/2026/06/Video-scaled.jpg
layout: provider
modified: '2026-12-01'
name: Flywheel
nav: Providers
network: true
overview: 'Flywheel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging, Data Management, Artificial Intelligence, Healthcare, and Research.


  Flywheel''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flywheelio/flywheelio-2026-12-08T210253.png
security:
- kind: authentication
  name: Flywheel Authentication
  slug: flywheelio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flywheel Domain Security
  slug: flywheelio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: flywheelio
tags:
- Medical Imaging
- Data Management
- Artificial Intelligence
- Healthcare
- Research
website: https://flywheel.io/
---
