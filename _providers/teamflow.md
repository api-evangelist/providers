---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API documented at Teamflow developer docs
  name: Teamflow API
  slug: teamflow-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/teamflow/plans/teamflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teamflow/changelog/teamflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/teamflow-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.teamflow.com/security
- group: design
  href: https://artifacts.apis.io/teamflow/conformance/teamflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teamflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teamflow/llms/teamflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamflow-llms.txt
- group: auth
  href: https://artifacts.apis.io/teamflow/well-known/teamflow-kb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teamflow-kb-security.txt
- group: agent
  href: https://artifacts.apis.io/teamflow/well-known/teamflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamflow/hosts/teamflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teamflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamflow/vendors/teamflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teamflow-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.teamflow.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.teamflow.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamflow.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.teamflow.com/use-cases/management
- group: docs
  title: ''
  type: Documentation
  url: https://www.teamflow.com/docs/TRACKING
- group: company
  title: ''
  type: Blog
  url: https://www.teamflow.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.teamflow.com/blog/how-to-do-onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamflow
- group: auth
  href: https://artifacts.apis.io/teamflow/security/teamflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teamflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/teamflow/security/teamflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamflow.com/
created: '2026-12-23'
description: TeamFlow provides a visual workflow platform that enables teams to map, automate, and share business processes. The web‑based tool lets users create interactive flowcharts, build knowledge graphs of organizational procedures, and integrate with existing software for automation. It emphasizes security and privacy, adhering to ISO/IEC guidelines, and offers features such as templates, real‑time collaboration, and extensive documentation for onboarding and support.
layout: provider
modified: '2026-12-23'
name: Teamflow
nav: Providers
network: true
overview: 'Teamflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workflows, Collaboration, Automation, and Knowledge Graph.


  Teamflow''s developer surface includes changelog, signup flow, pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Teamflow Plans Pricing
  plan_count: 4
  slug: teamflow-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 29.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teamflow Domain Security
  slug: teamflow-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Teamflow Trust Center
  slug: teamflow-trust-center
  summary_line: ISO 27001, HIPAA
slug: teamflow
tags:
- Company
- Workflows
- Collaboration
- Automation
- Knowledge Graph
website: https://www.teamflow.com/
---
