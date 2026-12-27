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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Browser‑based 3D generation tools API (no public machine‑readable contract found)
  name: Extrabold Tools API
  slug: extrabold-tools-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/extrabold-tools/security/extrabold-tools-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/extrabold-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/extrabold-tools/well-known/extrabold-tools-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/extrabold-tools-www-security.txt
- group: auth
  href: https://artifacts.apis.io/extrabold-tools/well-known/extrabold-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/extrabold-tools-security.txt
- group: auth
  href: https://artifacts.apis.io/extrabold-tools/well-known/extrabold-tools-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/extrabold-tools-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/extrabold-tools/well-known/extrabold-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extrabold-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/extrabold-tools/hosts/extrabold-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extrabold-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/extrabold-tools/vendors/extrabold-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/extrabold-tools-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/derekspelledcorrectly/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.extrabold.tools/
- group: auth
  href: https://artifacts.apis.io/extrabold-tools/security/extrabold-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/extrabold-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/extrabold-tools/security/extrabold-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extrabold-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extrabold.tools/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://extrabold.tools/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dev.extrabold.tools/.well-known/agent-skills/index.json
created: '2026-11-07'
description: Extrabold Tools provides browser‑based 3D generation tools for makers and 3D printing enthusiasts. Users can create custom Gridfinity baseplates, storage solutions, and parametric models directly in the web browser, then export STL or 3MF files for printing. Founded in 2024, the platform offers free tools with a focus on ease of use, real‑time preview, and customizable parameters, supporting any modern web browser.
image: https://extrabold.tools/previews/gridfinity-baseplate-preview.png
layout: provider
modified: '2026-11-07'
name: Extrabold Tools
nav: Providers
network: true
overview: 'Extrabold Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Browser Tools, Maker, and Gridfinity.


  Extrabold Tools'' developer surface includes documentation and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 11.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Extrabold Tools Domain Security
  slug: extrabold-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Extrabold Tools Vulnerability Disclosure
  slug: extrabold-tools-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: extrabold-tools
tags:
- Company
- 3D Printing
- Browser Tools
- Maker
- Gridfinity
website: https://extrabold.tools/
---
