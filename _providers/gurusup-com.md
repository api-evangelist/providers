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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: verified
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for GuruSup platform as described in developer portal.
  name: GuruSup API
  slug: gurusup-api
- baseURL: https://mcp.brain.gurusup.com
  baseurl_source: declared
  description: 'GuruSup API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: GuruSup API
  slug: gurusup-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/gurusup-com/rules/gurusup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gurusup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gurusup-com/vocabulary/gurusup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gurusup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gurusup-com/conformance/gurusup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gurusup-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/gurusup-com/a2a/gurusup-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gurusup-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gurusup-com/well-known/gurusup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gurusup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gurusup-com/hosts/gurusup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gurusup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gurusup-com/vendors/gurusup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gurusup-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/gurusup-com/packages/gurusup-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gurusup-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gurusup-com/packages/gurusup-com-packages.yml
  title: ''
  type: Packages
  url: packages/gurusup-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gurusup.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gurusup.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gurusup.com/press
- group: start
  title: ''
  type: Login
  url: https://os.gurusup.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gurusup.com/brain/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://gurusup.com/brain/developers/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gurusup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gurusup
- group: auth
  href: https://artifacts.apis.io/gurusup-com/security/gurusup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gurusup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gurusup.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gurusup/gurusup-brain-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gurusup/gurusup-brain-cursor-plugin
coverage:
  checked: '2026-11-11'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://gurusup.com/brain/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GuruSup provides an AI-powered customer support automation platform that connects a company's knowledge and tools so AI agents can handle support, sales, and operations tasks in real time. The service boasts 95% autonomous resolution, integrates with over 141 tools, and offers a free starter tier for businesses to automate workflows and improve efficiency.
image: https://gurusup.com/images/og/gurusup-og-en.jpg
layout: provider
modified: '2026-11-10'
name: GuruSup
nav: Providers
network: true
overview: 'GuruSup is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Automation, Software-as-a-Service, and Integration.


  The GuruSup catalog on APIs.io includes 1 Spectral governance ruleset.


  GuruSup''s developer surface includes changelog, documentation, and 19 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: GuruSup API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: gurusup-com-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 25.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.32
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 31.9
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gurusup-com/gurusup-com-2026-12-08T213620.png
security:
- kind: domain-security
  name: GuruSup Domain Security
  slug: gurusup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gurusup-com
tags:
- Artificial Intelligence
- Customer Service
- Automation
- Software-as-a-Service
- Integration
website: https://gurusup.com/
---
