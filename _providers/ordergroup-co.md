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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Order Group Agentic Access
  operation_count: 1
  slug: ordergroup-co-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Public token‑free endpoint for submitting a software project enquiry.
  name: Order Group Public Project Request API
  slug: order-group-public-project-request-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ordergroup-co/agentic-access/ordergroup-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ordergroup-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ordergroup-co/rules/ordergroup-co-rules.yml
  title: ''
  type: Spectral
  url: rules/ordergroup-co-rules.yml
- group: agent
  href: https://artifacts.apis.io/ordergroup-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ordergroup-co/errors/ordergroup-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ordergroup-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ordergroup-co/conformance/ordergroup-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ordergroup-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ordergroup-co/llms/ordergroup-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ordergroup-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/ordergroup-co/well-known/ordergroup-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ordergroup-co-security.txt
- group: agent
  href: https://artifacts.apis.io/ordergroup-co/well-known/ordergroup-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ordergroup-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/ordergroup-co/hosts/ordergroup-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ordergroup-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/ordergroup-co/vendors/ordergroup-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ordergroup-co-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ordergroup.co/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordergroup.co/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://ordergroup.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ordergroup
- group: auth
  href: https://artifacts.apis.io/ordergroup-co/security/ordergroup-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ordergroup-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ordergroup-co/security/ordergroup-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordergroup-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ordergroup.co/
created: '2026-11-20'
description: Order Group sp. z o.o. is a Warsaw‑based software development partner building regulated, hardware and financial products since 2013. They deliver custom software, IoT, AI, mobile and web applications for energy, fintech and industrial companies, focusing on hard‑problem domains and offering end‑to‑end solutions.
image: https://ordergroup.co/media/images/custom_software_development_EE5O6zS.cover-1200x630.format-jpeg.jpg
layout: provider
modified: '2026-11-20'
name: Order Group
nav: Providers
network: true
overview: 'Order Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Energy, Fintech, Artificial Intelligence, and IoT.


  The Order Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Order Group''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Order Group API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: ordergroup-co-rules
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 13.2
      score: 21.6
      weight: 0.15
    base: 15.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 17.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Order Group Domain Security
  slug: ordergroup-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Order Group Vulnerability Disclosure
  slug: ordergroup-co-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: submit-project
  slug: ordergroup-co-submit-project
  url: https://artifacts.apis.io/ordergroup-co/skills/ordergroup-co-submit-project.md
slug: ordergroup-co
tags:
- Software
- Energy
- Fintech
- Artificial Intelligence
- IoT
- Warsaw
website: https://ordergroup.co/
---
