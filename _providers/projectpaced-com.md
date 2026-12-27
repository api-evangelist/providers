---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: MCP (Multi-Client Protocol) endpoint for connecting AI assistants like Claude and ChatGPT.
  name: Project Paced MCP
  slug: project-paced-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/projectpaced-com/plans/projectpaced-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/projectpaced-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://projectpaced.com/security
- group: design
  href: https://artifacts.apis.io/projectpaced-com/conformance/projectpaced-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/projectpaced-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/projectpaced-com/llms/projectpaced-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectpaced-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/projectpaced-com/well-known/projectpaced-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/projectpaced-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/projectpaced-com/hosts/projectpaced-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/projectpaced-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/projectpaced-com/vendors/projectpaced-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/projectpaced-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://projectpaced.com/security
- group: auth
  href: https://artifacts.apis.io/projectpaced-com/security/projectpaced-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/projectpaced-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/projectpaced-com/security/projectpaced-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/projectpaced-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/projectpaced-com/security/projectpaced-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectpaced-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectpaced.com/
- group: docs
  title: ''
  type: Documentation
  url: https://projectpaced.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://projectpaced.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://projectpaced.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://project paced.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://projectpaced.com/privacy
coverage:
  checked: '2026-11-21'
  detail: MCP documentation page does not provide a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://projectpaced.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Project Paced provides AI‑assisted project timeline creation and management. Users can generate, edit, and share presentation‑ready timelines via integrations with ChatGPT, Claude, and other AI assistants. The platform offers enterprise features such as resource capacity planning, status reporting, and EU data residency. It targets teams needing clear visual project plans, reducing manual spreadsheet work and improving stakeholder communication.
image: https://projectpaced.com/hero.png
layout: provider
modified: '2026-11-21'
name: Project Paced
nav: Providers
network: true
overview: 'Project Paced is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Project Management, Timelines, and Collaboration.


  Project Paced''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Project Paced Plans Pricing
  plan_count: 2
  slug: projectpaced-com-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Project Paced Domain Security
  slug: projectpaced-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Project Paced Vulnerability Disclosure
  slug: projectpaced-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Project Paced Trust Center
  slug: projectpaced-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: projectpaced-com
tags:
- Company
- Artificial Intelligence
- Project Management
- Timelines
- Collaboration
- Enterprise
website: https://projectpaced.com/
---
